# 3dot14 website

The full 3dot14 marketing site:

- **37 pages**, built as a static Astro site.
- **Free lead backend:** Google Sheet + email.
- **Light and dark themes.**
- **Type:** one warm editorial serif, Newsreader.

No servers to pay for.

## Run it on your computer

You need [Node.js](https://nodejs.org) 20 or newer.

```bash
npm install
npm run dev        # http://localhost:4321, live reload
npm run build      # static site in dist/
npm run preview    # serve dist/ locally
npm run check:links  # fails on any broken internal link or href="#"
```

Copy `.env.example` to `.env` and fill in the lead endpoint and the optional GTM ID.

## Host it free

| Host | Commercial use on free plan | How |
|---|---|---|
| **Cloudflare Pages** (recommended) | Yes | Connect this GitHub repo. Build command `npm run build`, output `dist`. `_headers` and `_redirects` work as they are. |
| Netlify | Yes | Same settings; reads `_headers` and `_redirects`. |
| GitHub Pages | Yes | Works for pages, but ignores `_headers` and `_redirects`. |
| Vercel Hobby | **No.** Hobby is for non-commercial use only; a company site needs the paid Pro plan. | |

Add `PUBLIC_LEAD_ENDPOINT` (and `PUBLIC_GTM_ID` if used) in the host's environment variables.

## Where things live

```
src/data/site.ts      company facts, nav, offices, clients, testimonials, stats
src/data/pages.ts     copy for 20 solution / industry / region / platform pages
src/data/cases.ts     case-study cards
src/pages/            home, platform, case studies, blog, glossary, company, legal
src/pages/resources/blog/*.md   blog posts (add a .md file to publish one)
src/components/demos/ Globe, FraudFilter, RoasEngine (interactive, motion-safe)
src/styles/global.css design tokens: colours (light/dark), type scale, spacing
backend/              Google Apps Script lead endpoint + setup guide
public/_redirects     old 3dot14.co URLs → new pages
docs/                 content notes and the claims register
legacy/               the earlier single-file versions (v1, v2)
```

## Images and loops (day and night)

Put files in `public/images/people/`. They appear automatically; until then their slots stay hidden.

| Slot | Files | Used on |
|---|---|---|
| `jakarta` | `jakarta-day.webp`, `jakarta-night.webp` (+ optional `.mp4` loops) | Home, UA, mobility, SEA, Gojek |
| `mumbai` | `mumbai-day/-night` | Fintech, India |
| `saopaulo` | `saopaulo-day/-night` | Gaming, CTV, LATAM |
| `riyadh` | `riyadh-day/-night` | Retargeting, e-commerce, MENA |
| `marketer` | `marketer-day/-night` | Advertisers, self-serve, Platform |

- The **day** file shows in the light theme and the **night** file in the dark theme.
- A `.mp4` plays as a silent loop, with the `.webp` as its poster. Visitors with reduced motion get the still image, and every loop has a pause button.

## Before launch

1. Set up the lead backend (`backend/README.md`) and test one real submission.
2. Get sign-off on every item in `docs/claims-register.md`.
3. Have legal review and approve `/legal/privacy`, `/legal/terms` and `/legal/cookies`, then remove `noindex` and the draft notice.
4. Add the day/night images.
5. Point the domain at the host and check that `_redirects` covers the old URLs you still get traffic on.

## Built-in quality

- **Accessibility:** keyboard-operable menus, native dialogs, visible focus, real form labels and errors read aloud, AA-contrast colours.
- **Motion:** time-based animation, paused off-screen and in background tabs, pause buttons, a still frame under reduced motion.
- **Search:** meta tags, Open Graph tags, JSON-LD, `sitemap.xml`, `robots.txt` and `llms.txt` for AI agents.
- **Consent:** a Consent Mode v2 banner. Analytics and ad tags load only after "Accept all".
- **Security:** security headers and cache rules in `public/_headers`.
