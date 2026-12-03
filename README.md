# Abdallah Elhasany | عبدالله الحسني, portfolio

Multi-page static site (home, work, systems, about, contact). GSAP + ScrollTrigger, no build step for the site itself.

- `site/` deployable site
- `build.py` generates the HTML pages and converts `shots/*.jpg` (live-demo screenshots of the 30 systems) to webp
- `projects.json` the 30 systems (copy, stack, URL, demo login)
- `tools/cap.js` captures the 30 screenshots from the live demos, `tools/flag.js` the four flagship products
- `check.sh` checks every demo is up and serves its stylesheet; `check.js` screenshots every page at desktop and 390 wide
Content facts come from the CV; do not add metrics or clients that are not on it.
