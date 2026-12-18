# Hybrid Jobs in Chennai · productwithsasi

December 2026 / Part 01. **Approved source release.** Deployment is managed separately.

A static, accessible, mobile-first company directory using the visual system from your primary and latest directories. Includes all seven requested companies in their supplied order, local official brand marks, role-specific hybrid evidence, case-insensitive company-name search, location filters, direct employer application links, LinkedIn recruiter search and Google Maps queries.

## Local preview

Open the self-contained **Hybrid-Jobs-in-Chennai-preview.html** provided separately, or extract this project and run:

```sh
python3 -m http.server 8765
```

Open http://localhost:8765 in your browser. The generated index is fully static and has all content even without JavaScript; filters require JavaScript. No runtime packages, tracking scripts or external images/fonts.

## Editing content

Edit `companies.json`. Only add active roles validated through the employer's current ATS and set `hybrid: true` only when the employer explicitly confirms that role's hybrid eligibility. The site derives statuses and filter counts from listed vacancies. Do not advance the verification date without repeating the research.

```sh
SITE_URL=https://sasisampath.github.io/ChennaiHybridpartone python3 build.py
```

The build reuses the previous template's Python/static approach and produces `index.html`. Set SITE_URL to the intended production HTTPS origin (no trailing slash needed) to update Open Graph and Twitter image URLs. GitHub Pages can serve this root directly; Vercel can serve it as a static project with no framework or build command. The `.nojekyll` file comes from the reference.

## QA

```sh
# playwright + a locally installed Chromium / compatible Chromium headless-shell required only for QA
python3 tests/test_directory.py
python3 tests/check_links.py
```

The browser regression script expects the server above and defaults to `/usr/bin/chromium`; override CHROMIUM_PATH as appropriate. External checks use GET only; they do not submit applications.

See VERIFICATION-REPORT.md, QA-REPORT.md, TEST-REPORT.json, EXTERNAL-LINK-REPORT.json, REFERENCE-COMPARISON.json, link-checks.json, and screenshots/. All sources and the scope of verification are documented. Results are snapshots on 18 December 2026, not ongoing guarantees.

## Files

- `index.html`: generated static site
- `template.html`, `styles.css`, `filters.js`: HTML, reference CSS + targeted additions, vanilla filtering
- `companies.json`: central directory data, sources, job-specific work models and application URLs
- `build.py`, `make_preview.py`: standard-library static generator and portable HTML preview helper
- `assets/`: original avatar, favicon, LinkedIn icon and official employer marks, hosted locally
- `cover.png`: dedicated 1200×630 social preview
- `tests/`: regression and link-check scripts
- `README.md`, `VERIFICATION-REPORT.md`, `QA-REPORT.md`, `REFERENCE-COMPARISON.json`, `TEST-REPORT.json`, `EXTERNAL-LINK-REPORT.json`, `link-checks.json`: maintenance, research and QA
- `screenshots/`: visual QA captures

Creator photo/favicon and base layout reused from the reference repos. Logos are the respective organizations' own marks, used for identification, not endorsement.
