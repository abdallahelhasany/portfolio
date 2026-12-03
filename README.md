# Laravel work showcase

One static page presenting 30 Laravel projects, grouped by the business problem each solves. Screenshots are captured from the live deployments.

- `site/` the deployable static site (no build step)
- `projects.json` the 30 entries (copy, stack, URL, demo login)
- `build.py` converts `shots-raw/*.jpg` to `site/shots/*.webp` and writes `site/index.html`
- `tools/cap.js` captures screenshots from the live demos; `tools/page.js` screenshots the finished page
- `check.sh` checks that each demo is up and serves its stylesheet
