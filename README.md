# Portfolio — Abdelrhman Ali

Bilingual (English / Arabic) portfolio for Abdelrhman Ali, full stack developer.

**Live:** https://abdelrhmanali.vercel.app — English at `/en/`, Arabic at `/ar/`
**CV:** `/cv/` (English) and `/cv/ar/` (Arabic)

## What is in it

- **Selected work** — six projects with real screenshots, engineering notes and live links where the project is online (Together, HR Management System, Chess E-Commerce Store, Support Tickets, Crowdfunding, Cafatria).
- **Experience** — work and education timeline.
- **From students** — feedback from an instructor review form, kept as the students wrote it (English page carries a translation note).
- **Skills** and **contact** — email plus the Egyptian and Saudi numbers.

## How it is built

No framework and no bundler. Both language pages are generated from one content file so the two versions cannot drift apart:

| File | Role |
| --- | --- |
| `build.py` | Single source of content for both languages; writes `en/index.html` and `ar/index.html` |
| `mk_cv.py` | Generates the two CV pages, `cv/index.html` and `cv/ar/index.html` |
| `styles.css` | Dark-first design tokens, light theme, RTL rules, responsive layout |
| `app.js` | Theme toggle, screenshot galleries with a keyboard-accessible lightbox, reveal-on-scroll |
| `assets/shots/` | Project screenshots and portrait (WebP) |

```bash
python3 build.py   # rebuilds en/ and ar/
python3 mk_cv.py   # rebuilds cv/ and cv/ar/
```

Screenshots are inlined into the pages as data URIs, so a page is a single self-contained file.

## Details worth knowing

- Dark by default with a light theme toggle; the choice is remembered.
- Arabic pages are fully RTL, with the Arabic font stack and Arabic section labels.
- Accessibility: skip link, keyboard lightbox with a focus trap, visible focus rings, `prefers-reduced-motion` support, and colour pairs checked for contrast.
- `sitemap.xml` and `robots.txt` are at the root; `assets/og.png` is the 1200×630 social card.

## Contact

- GitHub: [@Abdelrhmannali](https://github.com/Abdelrhmannali)
- LinkedIn: [abdelrhmanaliali](https://www.linkedin.com/in/abdelrhmanaliali)
- Email: abdelrhmanali981@gmail.com
- Egypt +20 114 637 0855 · Saudi Arabia +966 55 635 4954
