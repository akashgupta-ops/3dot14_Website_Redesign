# 3dot14 website

Five self-contained pages. Open `index.html` in any modern browser; no build step.
- `index.html`: home page
- `advertisers.html`: Programmatic > Advertisers
- `ctv.html`: Solutions > CTV
- `case-gojek.html`: Gojek case study
- `retargeting.html`: Solutions > Retargeting

The pages link to each other through the header menu. Fonts load from Google Fonts;
everything else (globe data, icons, scripts) is inline.

## Before going live
- **Lead form:** set `LEAD_ENDPOINT` (search for it in each file) to your form/CRM URL (POST, JSON).
  Until then, submitting opens the visitor's email app addressed to info@3dot14.co.
- **Links:** other menu items, Read More, case studies and footer links still point to `#`.
- **Assets:** client logos are text, testimonials use initials, the logo is redrawn. Swap in real files.
- **Numbers:** all charts and simulations are simulated or illustrative and labelled on the page.
  Replace with real Radian figures where you have them.
