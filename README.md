# mkproductconsulting.com

Static website for Michael Korcuska's product consulting practice in Paris.
Plain HTML and CSS — no framework, no build step, no JavaScript.

## Structure

- `index.html` — English homepage
- `expertise-services/index.html` — English services (URL kept from the previous Squarespace site for SEO continuity)
- `fr/index.html` — French homepage
- `fr/services/index.html` — French services
- `assets/style.css` — shared stylesheet
- `render.yaml` — Render Blueprint for a static site

English is the source language. The French pages are translations of the same
offering and must be kept in sync with any English change — never let the two
versions diverge in content.

## Local preview

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deploying on Render

1. Push this repository to GitHub.
2. In Render: **New → Static Site**, connect the repo.
   - Build command: *(leave empty)*
   - Publish directory: `.`
   Alternatively, use the included `render.yaml` Blueprint.
3. The site is served at a `*.onrender.com` URL for review.
4. When ready to go live, add `mkproductconsulting.com` and
   `www.mkproductconsulting.com` as custom domains in Render, then update DNS
   at Squarespace (the domain stays registered there) following Render's
   instructions. Preserve any existing email DNS records.
5. Only after the switch is verified: cancel the Squarespace website plan
   (not the domain).

## Still to do before launch

- Experience and Contact pages (currently About/Contact sections on the homepage)
- Booking link
- Contact / coaching-application form. The site is static, so the form needs a
  small endpoint. Michael already uses **Resend** for email on seesome.art, so
  the natural design is a tiny form handler (e.g. a serverless function) that
  sends the lead notification — and optionally an acknowledgement to the
  sender — via Resend, from a verified mkproductconsulting.com address.
  The Resend API key must live in the handler's environment, never in this repo.
- Headshot, favicon refinement, Open Graph image
- Analytics, if desired
