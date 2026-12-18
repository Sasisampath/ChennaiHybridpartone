# Quality assurance — 18 December 2026

## Browser regression

Chromium 158.0.8127.0, real rendered HTML over local HTTP.

| Viewport | Columns | Result |
|---|---:|---|
| 375 × 812 | 1 | PASS |
| 390 × 844 | 1 | PASS |
| 430 × 932 | 1 | PASS |
| 768 × 1024 | 2 | PASS |
| 1024 × 768 | 2 | PASS |
| 1440 × 1000 | 2 | PASS |

At all six widths: seven company cards in exact order; no horizontal overflow; all company and creator images decode; zero browser console errors or failed resource requests; sticky header remains top-aligned while scrolling; all filter combinations and reset work; Verified Hybrid returns exactly Citi, PDI Technologies and Five9; Taramani narrows that to Citi and Five9; case-insensitive company search and empty state work; Currently Hiring returns all seven; PDI additional role details expand and collapse; application CTA counts align with data; all seven LinkedIn and Maps query parameters verified. Standalone self-contained HTML preview tested separately at 390px with all images, 7 cards, correct hybrid filter and no errors.

## Link verification

All 54 unique external URLs of the final rendered page returned HTTP 200 during final GET checks. Every employer careers portal and every verified job posting/application destination returned 200. HTTP codes establish reachability, not successful application submission. Official ATS/job-page evidence is documented separately. All seven LinkedIn searches use the reference Chennai geography code and company-specific talent acquisition, HR and recruiter keywords; results may be gated by sign-in. All seven Maps URLs use Google's Maps search syntax and the documented office query; not an assertion that Google returns an exact pin. No application was submitted and no recruiter/contact information was invented.

Two historical government PDF links returned 404; replaced as public card links by accessible corroborating sources (their historical URLs and limitations remain in research report). Two company homepages initially intermittently returned 403, so used accessible official about pages for those links; final check 54/54 reached.

## Visual comparison

Cloned and rendered the primary and latest reference at 390 and 1440px. Matched computed font family, 1000px max main width, 18px hero radius, 14px card radius, blue primary CTA (#1859dc), sticky header, 38px creator header photo, one-column mobile and two-column desktop (same 358px and 469px computed widths). Reused exact reference stylesheet and added targeted responsive rules, official logos, role status/details, location and name filters. Inspected full page and first viewport screenshots and adjusted mobile filter layout to place search and location side by side.

**Limitations:** Tested responsive Chrome via local headless browser, not a physical iPhone/Android or the Instagram in-app webview itself. Static vanilla HTML/CSS/JS, standard links, safe-area viewport and 44px action targets improve compatibility, but test in the actual in-app browser before production launch. Live job status, recruiter search results and Maps results remain time-sensitive.

See TEST-REPORT.json, EXTERNAL-LINK-REPORT.json, REFERENCE-COMPARISON.json and screenshots/.
