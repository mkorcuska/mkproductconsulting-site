# mkproductconsulting.com

Static website for Michael Korcuska's product consulting practice in Paris.
Plain HTML and CSS — no framework, no build step, no JavaScript.

## Structure

- `index.html` — English homepage
- `expertise-services/index.html` — English services (URL kept from the previous Squarespace site for SEO continuity)
- `experience/index.html` — English experience
- `contact/index.html` — English contact and coaching application
- `fr/index.html` — French homepage
- `fr/services/index.html` — French services
- `fr/experience/index.html` — French experience
- `fr/contact/index.html` — French contact
- `assets/style.css` — shared stylesheet
- `form-handler/app.py` — contact-form endpoint that sends mail through Resend
- `render.yaml` — Render Blueprint for the static site and the form handler

English is the source language. The French pages are translations of the same
offering and must be kept in sync with any English change — never let the two
versions diverge in content.

## Local preview

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

The contact form posts to the Render form handler. Locally, you can still use
the email and LinkedIn links on the contact page.

## Deploying on Render

1. Push this repository to GitHub.
2. In Render, apply the included `render.yaml` Blueprint, or create:
   - a **Static Site** for the HTML (build command `true`, publish directory `.`)
   - a **Web Service** for `form-handler/app.py`
3. Set `RESEND_API_KEY` on the form handler. The key must live in the
   handler's environment, never in this repo. Verify `mkproductconsulting.com`
   in Resend before sending from `noreply@mkproductconsulting.com`.
4. The site is served at a `*.onrender.com` URL for review.
5. When ready to go live, add `mkproductconsulting.com` and
   `www.mkproductconsulting.com` as custom domains in Render, then update DNS
   at Squarespace (the domain stays registered there) following Render's
   instructions. Preserve any existing email DNS records.
6. Only after the switch is verified: cancel the Squarespace website plan
   (not the domain).
