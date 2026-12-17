# Pixcross — Creative Web Design Agency

Official website and agency portfolio for **Pixcross** ([pixcross.com](https://www.pixcross.com/)), a Bangalore-based creative web design agency focused on modern digital experiences, brand identity, logo design, and UI/UX design (*"Every Pixel With Purpose"*).

---

## Features

- **4-Column Wipe Preloader & Page Transitions** — Custom animated lime-green (`#ccff00`) wipe preloader and fullscreen navigation menu transitions (`js/script.js`).
- **Interactive Infinite Portfolio Gallery (`/work`)** — Draggable, momentum-based 3×3 infinite canvas gallery (`js/gallery.js`) showcasing agency design and branding work.
- **Dedicated Service Landing Pages** — Tailored pages for Website Design (`/webdesign`), Logo Design (`/logos`), and UI/UX Design (`/uiux`), with clean URL routing and permanent redirects from legacy slugs (`/web-design`, `/logo-design`, `/ui-ux-design`).
- **Editorial & Inquiry Pages** — Agency overview (`/about`), design insights (`/blog`), interactive Q&A (`/ask`), and project contact page (`/contact`) with `canvas-confetti` feedback.
- **SEO & AI Search Optimization (AEO)** — Structured JSON-LD `WebSite` and `Organization` schemas, canonical tags, `sitemap.xml`, `robots.txt`, plus `llms.txt` and `llms-full.txt` for AI-readable brand indexing.
- **Analytics** — Integrated with Google Analytics (`gtag.js`) and Microsoft Clarity.

---

## Pages & Routes

| Route | File | Description |
| --- | --- | --- |
| `/` | `index.html` | Agency homepage with hero video, service showcase, and client logo carousel |
| `/work` | `work.html` | Infinite draggable portfolio gallery |
| `/about` | `about.html` | About Pixcross, philosophy, and leadership |
| `/webdesign` | `webdesign.html` | Website Design services |
| `/logos` | `logos.html` | Logo Design & Brand Identity services |
| `/uiux` | `uiux.html` | UI/UX Design services |
| `/blog` | `blog.html` | Design Blog & Insights |
| `/ask` | `ask.html` | Ask a Question / FAQ |
| `/contact` | `contact.html` | Contact details & project inquiry |
| `/privacy` | `privacy.html` | Privacy Policy |
| `/terms` | `terms.html` | Terms of Service |
| `/404` | `404.html` | Custom 404 Not Found page |

---

## Tech Stack

- **Frontend:** Semantic HTML5, CSS3 (`css/style.css`), Vanilla JavaScript (`js/script.js`, `js/gallery.js`), `canvas-confetti`
- **Typography:** Google Fonts (*Anton*, *Montserrat*, *Pinyon Script*)
- **Hosting & Routing:** Vercel (`vercel.json` with `cleanUrls: true` and `trailingSlash: false`) + Apache fallback (`.htaccess`)
- **Maintenance Tooling:** Python utility scripts for SEO metadata, schema injection, canonical links, and video/codec verification

---

## Project Structure

```text
Pixcross/
├── assets/                 # Videos, hero backgrounds, client logos, work gallery images, OG images
├── css/
│   └── style.css           # Main stylesheet
├── js/
│   ├── gallery.js          # Infinite 3x3 draggable momentum gallery logic
│   └── script.js           # Preloader, menu wipe transitions, scroll interactions
├── sec_images/             # Secondary UI & hero imagery
├── index.html              # Homepage
├── work.html               # Portfolio gallery page
├── about.html              # About page
├── webdesign.html          # Web design service page
├── logos.html              # Logo design service page
├── uiux.html               # UI/UX design service page
├── blog.html               # Design blog page
├── ask.html                # Ask a question page
├── contact.html            # Contact page
├── privacy.html            # Privacy policy
├── terms.html              # Terms of service
├── 404.html                # Custom 404 page
├── llms.txt                # Concise AI crawler brand guide
├── llms-full.txt           # Extended AI crawler knowledge file
├── robots.txt
├── sitemap.xml
├── site.webmanifest
├── vercel.json             # Clean URLs & 301 redirect rules
└── .htaccess               # Custom 404 error document rule
```

---

## Local Development

Because this is a static site with zero build dependencies, you can preview it locally using any static HTTP server:

```bash
# Using Node.js
npx serve .

# Or using Python
python -m http.server 8000
```

Then open `http://localhost:3000` (with `serve`) or `http://localhost:8000` (with Python) in your browser.

---

## Contact

- **Website:** [https://www.pixcross.com](https://www.pixcross.com/)
- **Email:** `PIXCROSSSTUDIO@GMAIL.COM`
- **Socials:** [X (@Pixcrossstudio)](https://x.com/Pixcrossstudio) · [Instagram (@pix.cross)](https://www.instagram.com/pix.cross) · [LinkedIn](https://www.linkedin.com/in/govardhan-yasani) · [Dribbble](https://dribbble.com/pixcross)
