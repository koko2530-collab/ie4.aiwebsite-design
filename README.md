# ie4.ai labs website

Static site: index.html, about.html, services.html, careers.html, contact.html
+ css/style.css, js/main.js, assets/.

## Deploy to Vercel
1. Push this folder to a GitHub repo (or run `npx vercel` inside it).
2. In Vercel choose **Framework preset: Other**. No build command, output directory = root.

## Editing
Header, footer, icons and all page content are in `build.py`.
Change text there, then run `python3 build.py` to regenerate the HTML.

## To wire up later
- Footer email + contact form only show a confirmation right now (see js/main.js).
  Point them at Formspree, Resend, or a Vercel function.
- Replace assets/*.jpg with full-resolution photos and partner logos.
- Social links point to the networks' home pages. Swap in your profile URLs.
