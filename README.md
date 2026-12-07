# 3dot14 website

Self-contained static pages. Open `index.html` in any modern browser; no build step.
To browse locally with every link working, run `python3 -m http.server 8000` in this folder and open http://localhost:8000.
- `index.html`: home page
- `advertisers.html`: Programmatic > Advertisers
- `ctv.html`: Solutions > CTV
- `case-gojek.html`: Gojek case study
- `retargeting.html`: Solutions > Retargeting

Twenty more pages (publishers, user-acquisition, branding, self-serve-dsp, gaming, contextual-targeting,
machine-learning, creative-technology, about, our-approach, careers, contact, investors, offers, studio, blog,
glossary, case-studies, privacy, terms) are generated from the advertisers.html shell by `tools/site-build/`.
Their copy is DRAFT placeholder text: review and replace it before launch (legal pages need counsel review).

The pages link to each other through the header menu and footer. Fonts load from Google Fonts;
everything else (globe data, icons, scripts) is inline.

## Before going live
- **Lead form:** set `LEAD_ENDPOINT` (search for it in each file) to your form/CRM URL (POST, JSON).
  Until then, submitting opens the visitor's email app addressed to info@3dot14.co.
- **Links:** every menu, footer and card link now points to a page. Only Facebook and LinkedIn still point to `#` (add the real profile URLs).
- **Draft copy:** the 20 generated pages carry placeholder text, example job roles and example offers. Replace with approved content.
- **Assets:** client logos are text, testimonials use initials, the logo is redrawn. Swap in real files.
- **Numbers:** all charts and simulations are simulated or illustrative and labelled on the page.
  Replace with real Radian figures where you have them.
