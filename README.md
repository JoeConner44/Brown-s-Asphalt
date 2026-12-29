# BAM Striping — Brown's Asphalt Maintenance, Inc.

A complete, SEO-optimized static website for Brown's Asphalt Maintenance (BAM Striping),
a family-run parking lot striping, sealcoating and asphalt maintenance company serving
Athens and North Georgia.

## Pages

| File | Purpose | Primary keyword focus |
| --- | --- | --- |
| `index.html` | Home | Parking lot striping & sealcoating North Georgia |
| `services.html` | Services overview + thermoplastic & signage | Pavement services |
| `parking-lot-striping.html` | Service landing page | Parking lot striping Athens GA |
| `sealcoating.html` | Service landing page | Asphalt sealcoating North Georgia |
| `asphalt-repair.html` | Service landing page | Asphalt repair |
| `thermoplastic-markings.html` | Service landing page | Thermoplastic pavement markings |
| `about.html` | Company story & values | About BAM / Ken Brown |
| `contact.html` | Contact + quote form + map | Free estimate / contact |
| `404.html` | Custom not-found page | — |
| `about-us.html`, `asphalt-paving.html` | Redirect stubs for old URLs (forward to `/about` and `/asphalt-repair`) | — |

## SEO features

- Unique `<title>` + meta description per page (keyword-targeted, local intent)
- Canonical URLs, Open Graph + Twitter Card tags
- JSON-LD structured data: `LocalBusiness`/`GeneralContractor`, `Service`,
  `BreadcrumbList`, `FAQPage`, `WebSite`, `ContactPage`, `AboutPage`
- `robots.txt` + XML `sitemap.xml`
- Semantic HTML5, single `<h1>` per page, logical heading hierarchy
- Descriptive internal linking and breadcrumbs
- Fast, lightweight (system-driven CSS/JS, no heavy frameworks), mobile-first responsive
- Accessible: skip link, ARIA labels, focus states, reduced-motion support

## Business details and structured data

The business JSON-LD block (name, address, hours, service-area towns, Google rating) is the
same on every page. It lives in one file, `tools/business-schema.json`. After editing that
file, for example to update `aggregateRating` when new Google reviews come in, run:

```bash
python3 tools/sync_schema.py
```

That rewrites the block between the `business-schema` markers in every page and keeps each
service page's `Service` markup in step with it. New pages need the marker comments (copy
them from an existing page) before the script will pick them up.

## Design

- Custom design system in `css/styles.css` — asphalt-charcoal + safety-stripe-yellow palette
- Premium touches: sticky glass header, animated stat counters, scroll reveals,
  hover-lift cards, striping-inspired textures, mobile floating call button
- Vanilla JS (`js/main.js`), no build step required

## Contact form

`contact.html` posts to **Formspree** (emails each request) and also logs every request
to a **Google Sheet** through a small Google Apps Script web app. Both URLs are set at the
top of the contact-form section in `js/main.js` (`FORMSPREE_URL`, `SHEET_URL`). The Apps
Script code is in `docs/google-sheet-script.gs`. Until `FORMSPREE_URL` is set, the form
shows a "please call us" message instead of pretending to send.

## Deploying

This is a plain static site — host it anywhere (GitHub Pages, Netlify, Vercel, or any web
host). For a custom domain on GitHub Pages, add a `CNAME` file with `bamstriping.com`.

> Replace the placeholder `images/og-cover.jpg` referenced in the meta tags with a real
> branded social-share image (1200×630) for best link previews.
