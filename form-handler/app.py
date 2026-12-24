#!/usr/bin/env python3
"""Contact and coaching-application handler. Secrets come from the environment."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "10000"))
RESEND_API_KEY = os.environ.get("RESEND_API_KEY", "")
CONTACT_TO = os.environ.get("CONTACT_TO", "mkorcuska@gmail.com")
CONTACT_FROM = os.environ.get(
    "CONTACT_FROM", "MK Product Consulting <noreply@mkproductconsulting.com>"
)
ALLOWED_ORIGINS = {
    origin.strip()
    for origin in os.environ.get(
        "ALLOWED_ORIGINS",
        "https://www.mkproductconsulting.com,https://mkproductconsulting.com",
    ).split(",")
    if origin.strip()
}

INTERESTS = {
    "leadership": "Fractional or interim product leadership",
    "strategy": "Product strategy, AI roadmap or US expansion",
    "coaching": "Coaching",
    "coaching-offer": "Coaching introductory offer",
    "presentation": "Presentation preparation",
    "other": "Other",
}


def allowed_origin(origin: str) -> bool:
    if not origin:
        return False
    if origin in ALLOWED_ORIGINS:
        return True
    return origin.endswith(".onrender.com")


def redirect_for(lang: str, ok: bool) -> str:
    if lang == "fr":
        return "/fr/contact/merci/" if ok else "/fr/contact/?erreur=1"
    return "/contact/thanks/" if ok else "/contact/?error=1"


def send_email(fields: dict[str, str]) -> None:
    if not RESEND_API_KEY:
        raise RuntimeError("RESEND_API_KEY is not configured")

    interest = INTERESTS.get(fields["interest"], fields["interest"] or "Not specified")
    body = "\n".join(
        [
            f"Name: {fields['name']}",
            f"Email: {fields['email']}",
            f"Company: {fields['company'] or '—'}",
            f"Interest: {interest}",
            f"Language: {fields['lang']}",
            "",
            fields["message"],
        ]
    )
    payload = {
        "from": CONTACT_FROM,
        "to": [CONTACT_TO],
        "reply_to": fields["email"],
        "subject": f"Website enquiry from {fields['name']}",
        "text": body,
    }
    request = urllib.request.Request(
        "https://api.resend.com/emails",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {RESEND_API_KEY}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        if response.status >= 300:
            raise RuntimeError(f"Resend returned {response.status}")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return

    def _cors(self) -> None:
        origin = self.headers.get("Origin", "")
        if allowed_origin(origin):
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")

    def do_GET(self) -> None:  # noqa: N802
        if self.path in ("/", "/health"):
            body = b"ok"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_error(404)

    def do_POST(self) -> None:  # noqa: N802
        if self.path not in ("/contact", "/"):
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", "0") or 0)
        raw = self.rfile.read(length).decode("utf-8", "replace")
        parsed = urllib.parse.parse_qs(raw, keep_blank_values=True)
        fields = {
            key: (parsed.get(key, [""])[0] or "").strip()
            for key in (
                "name",
                "email",
                "company",
                "interest",
                "message",
                "lang",
                "website",
            )
        }
        lang = "fr" if fields["lang"] == "fr" else "en"
        origin = self.headers.get("Origin", "")
        referer = self.headers.get("Referer", "")
        site = "https://www.mkproductconsulting.com"
        if origin.endswith(".onrender.com"):
            site = origin.rstrip("/")
        elif referer.startswith("https://") and ".onrender.com" in referer:
            site = referer.split("/", 3)
            site = "/".join(site[:3])

        if fields["website"]:
            self._redirect(site + redirect_for(lang, True))
            return

        if not fields["name"] or "@" not in fields["email"] or not fields["message"]:
            self._redirect(site + redirect_for(lang, False))
            return

        try:
            send_email(fields)
        except (RuntimeError, urllib.error.URLError, TimeoutError):
            self._redirect(site + redirect_for(lang, False))
            return

        self._redirect(site + redirect_for(lang, True))

    def _redirect(self, location: str) -> None:
        self.send_response(303)
        self._cors()
        self.send_header("Location", location)
        self.end_headers()


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
