# Makonkrak — Site Build

A static, no-build-step website for the Makonkrak brand: home, store, the
flagship product page (The Krak System), about/manifesto, and the community
page. Pure HTML/CSS/JS — open `index.html` in a browser, or serve the
folder with any static host (Netlify, Vercel, GitHub Pages, Cloudflare
Pages all work with zero config).

```
/
├── index.html          Home
├── store.html           Product listing
├── krak-system.html      Flagship product detail + pricing + FAQ
├── about.html            Manifesto / name origin / voice
├── community.html        The Krak, status tiers, social bios
├── css/styles.css        Full design system (one file, documented)
├── js/main.js             Nav, scroll reveal, FAQ accordion, forms
└── assets/favicon.svg      Placeholder small-size mark (see below)
```

## What this build gets you

- The full brand voice and copy from the build brief, reused verbatim
  where it was already written (mission line, bios, Discord welcome
  message, sample caption stats) so nothing drifts from what's already
  live on social.
- The locked color system: blue `#1E5FD6` primary, red `#E8342A` used
  **only** inside the one "Wake-Up" callout module on the homepage and
  reusable anywhere else a harsh-truth hook belongs — never as a general
  accent. Black bookends hook/CTA moments, cream carries the
  "notebook" teaching sections, exactly per the brief.
- A flat, hand-annotated notebook aesthetic (grid backgrounds, marker
  underline accents, torn-note cards) matching the established Instagram
  carousel style — not 3D, not literal animation. See "3D-animated,
  reconciled" below for why.
- A fully priced, fully specced product page for The Krak System (free
  lead magnet + $19–27 paid tier, founding-buyer angle, launch
  sequencing) — the only product that's actually spec'd in the brief.
- Working nav, mobile menu, scroll-reveal, and an FAQ accordion — all
  vanilla JS, no dependencies, no build tooling to maintain.

## Placeholders — do not mistake these for finished decisions

The brief is explicit that several business-critical items are **not
decided**. Rather than invent them, this build makes the gap visible
instead of quietly guessing:

1. **Checkout / payment.** No payment platform is chosen. Every "Buy" /
   "Get it" button on the store and product page currently opens an
   email-capture form (`.capture-form` in `js/main.js`), stored only in
   the visitor's own browser via `localStorage` — **it does not send
   email anywhere.** The moment a platform is picked (Stripe, Gumroad,
   Lemon Squeezy, Payhip, etc.), swap those forms for real checkout
   buttons/links. This is flagged on-page too (see the "founder-note"
   boxes on `store.html` and `krak-system.html`).
2. **Email capture backend.** Same story — no ESP is named in the brief.
   Wire `js/main.js`'s form handler to Mailchimp/ConvertKit/Beehiv/etc.
   (or a serverless function) before this collects anything real.
3. **Logo art.** The founder's actual hand-drawn "MAK ON KRAK" marker
   logo lives in Canva, not as an exported image file, so it isn't in
   this repo. The nav/footer currently render a text-based stand-in
   (`.wordmark-badge`, styled with a marker webfont) that evokes the
   colorway (blue on black) without claiming to *be* the real artwork.
   **Export the real PNG/SVG from Canva and drop it in `assets/`**, then
   swap the `.wordmark-badge` span for an `<img>` tag in each page's nav
   and footer.
4. **Small/simplified logo mark.** The brief flags that the hand-drawn
   logo turns to "visual mush" at tiny sizes and that a simplified
   version was recommended but never made. `assets/favicon.svg` is a
   proposed simplified mark (a jagged "crack" motif in brand blue on
   black) for tiny placements only — favicon, PFP-sized crops. It is a
   proposal, not an approved asset. Get founder sign-off before treating
   it as final, or replace it outright.
5. **Social links.** `community.html` reuses the exact bios already
   written, but the actual profile URLs aren't wired in (handles like
   `@makonkrak` / `@itsmakonkrak` were suggested, not confirmed as
   claimed). Update the `<a href>` values under `#social` once handles
   are locked.
6. **Legal.** No terms of service, refund policy, or legal business name
   exist anywhere in the brief. This build does not fabricate any —
   there's intentionally no `/terms` or `/refunds` page. Add them once
   there's an actual entity name and policy to publish; don't ship
   placeholder legal text, since that's worse than none.

## "3D-animated store," reconciled

The founder's instruction for this build mentioned a 3D-animated
direction. The brief itself flags that this was never reconciled with
the brand's established look: every approved content asset (the Canva
carousels, the notebook-style Instagram posts) is **flat and static**,
and earlier attempts at true animation/3D for social content were
dropped in favor of that flat identity for tooling reasons.

Given that conflict, this build resolves it as: **keep the flat,
hand-drawn notebook identity as the visual language** (consistent with
every asset already approved), and add **tasteful, purely CSS-driven
motion** — scroll reveals, hover lifts, a marquee ticker, subtle
gradient glow in the hero — to give the site energy without
contradicting the established aesthetic or requiring a 3D pipeline this
brand has never used. If the founder specifically wants literal
3D/WebGL scenes, that's a deliberate escalation in tooling and
maintenance cost and should be confirmed explicitly before building it,
per the brief's own instruction to flag rather than assume.

## Open decisions still owed by the founder

Carried straight from the brief's ranked list — nothing here should be
guessed by whoever picks this build up next:

1. Payment/checkout platform for the store.
2. Additional site pages/sections beyond what's built here, if any.
3. Confirm (or override) the flat-notebook resolution above for "3D."
4. Currency and confirmed pricing display (all copy assumes USD).
5. File delivery method after purchase.
6. Legal business name, contact email, refund/license terms.
7. Additional product catalog beyond The Krak System.
8. Final site font (Poppins was this build's default, not a confirmed
   brand choice).
9. Sign-off on the simplified small-size logo proposed in
   `assets/favicon.svg`.
10. Confirmed, secured social handles.

## Editing this site

There's no framework and no build step on purpose — every page is a
full standalone HTML file that includes the same nav/footer markup
directly (no templating engine in play). To change nav or footer copy,
update it in all five HTML files. If this grows past a handful of
pages, that's the point to introduce a static-site generator (Eleventy,
Astro, etc.) — not before.
