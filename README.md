# mkproductconsulting.com

Static website for Michael Korcuska's product consulting practice in Paris.
Plain HTML and CSS — no framework, no build step, no JavaScript.

## Structure

- `index.html` — English homepage
- `expertise-services/index.html` — English services (URL kept from the previous Squarespace site for SEO continuity)
- `experience/index.html` — English experience
- `contact/index.html` — English contact, with a Google Calendar booking link
- `fr/index.html` — French homepage
- `fr/services/index.html` — French services
- `fr/experience/index.html` — French experience
- `fr/contact/index.html` — French contact
- `assets/style.css` — shared stylesheet
- `render.yaml` — Render Blueprint for the static site

English is the source language. The French pages are translations of the same
offering and must be kept in sync with any English change — never let the two
versions diverge in content.

## Local preview

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

The contact pages link to a Google Calendar appointment page, email and
LinkedIn.

## Deploying on Render

1. Push this repository to GitHub.
2. In Render, apply the included `render.yaml` Blueprint, or create a
   **Static Site** for the HTML (build command `true`, publish directory `.`).
3. The site is served at a `*.onrender.com` URL for review.
4. When ready to go live, add `mkproductconsulting.com` and
   `www.mkproductconsulting.com` as custom domains in Render, then update DNS
   at Squarespace (the domain stays registered there) following Render's
   instructions. Preserve any existing email DNS records.
5. Only after the switch is verified: cancel the Squarespace website plan
   (not the domain).
