# Dr. Shubham Kumar Singh: portfolio website

Single-file static site (`index.html`: HTML, CSS and JS inline; `about.html` is the About me page, opened from the front-page About me card and the About and Skills links; it holds About, Academic Positions, Education, Technical Skills and Grants & Fellowships, which are no longer on the front page), published with GitHub Pages from the `main` branch, root folder.
Live: https://drshubham007.github.io/DrSingh/
Pushing to `main` republishes the site in about a minute. Browsers cache the old page, so check with a hard refresh (Ctrl+Shift+R) or an Incognito window.

## Owner facts (do not invent or guess new ones; ask the owner)
- Postdoctoral Researcher, Yonsei University (QS #42), Seoul, under BK21, Dept. of Industrial Engineering, Prof. Biswajit Sarkar.
- Ph.D. Mathematics, Graphic Era Deemed to be University, Dehradun, India. Write the university name exactly like that.
- DST-INSPIRE Fellowship/Scholarship by Govt. of India.
- Hero stats: 15+ peer-reviewed publications, h-index 9 (Scopus), #42 Yonsei QS ranking, DST-INSPIRE.
- Bio paragraph says "over 17 peer-reviewed" publications. The hero says "15+". Keep both until the owner changes them.

## Design
- Light theme. Colours are CSS variables in `:root`: gold (`--gold`, `--gold-light`) for the name, stat numbers and award/education titles; blue (`--cyan`) for section labels, headings and links on hover; pale blue-white backgrounds.
- Fonts: EB Garamond (body and name), DM Mono (labels).
- First name "Shubham Kumar" and last name "Singh" are separate spans (`.firstname`, `.lastname`) in gold.
- The hero figure is an animated inline SVG: Supply Chain (top), Sustainability (bottom left), Mathematical Optimization (bottom right). The icons are vector shapes, not emoji.
- Sections are fade-in on scroll. Content is visible by default and only hidden once JS adds `body.js-loaded`. Keep it that way so the page never renders blank.
- Nav links use JS smooth scroll with an offset for the fixed bar, and `scroll-margin-top` on sections.

## Publications section (`#publications`)
- Entries are `.pub-item` cards numbered 01, 02, … in order, showing number, badge, title and journal line (no flip; the owner removed it). Below each card: "Read paper (DOI)", "Cite" (copies an APA citation fetched from doi.org, with a title/journal fallback) and, when the paper has one, a "Paper details →" link to `paper.html?doi=<DOI>`.
- `paper.html` is the per-paper page with five sections: Graphical Abstract, Problem, Mathematics, Findings, Conclusions. Its content lives in the `PAPERS` object in that file, keyed by DOI (`ga` is an image path, e.g. `papers/ga-06.png`, or empty for a placeholder). Add the card's "Paper details" link only once that paper has an entry. All content must come from the paper itself, never invented. Numbers must stay consecutive: renumber when adding, removing or reordering.
- Show the title (linked to its DOI at https://doi.org/…), then journal (publisher), year, volume/article number, and `· I.F. x.x`. Do not show author names.
- Badge classes: `q1` for SCIE/SSCI Q1, `q2` for ESCI. The badge text is the index plus the quartile, e.g. "SCIE Q1", "SSCI Q1", "ESCI Q1".
- Business Strategy and the Environment and Sustainable Production and Consumption are SSCI, not SCIE.
- Newest or most important papers go near the top (the owner decides the order).
- Current impact factors the owner supplied: Journal of Industrial Information Integration 11.2; Journal of Cleaner Production 10.7; Applied Energy 12.2; Sustainable Production and Consumption 9.2; Mathematics 2.3; Results in Engineering 9.4; Cleaner Engineering and Technology 7.3; Sustainable Futures 6.7; Journal of Energy Storage 10.7; Business Strategy and the Environment 13.3.
- Excluded by the owner: book chapters, Discover Sustainability (SpringerNature), Process Integration and Optimization for Sustainability (SpringerNature).

## Scopus numbers
The Citations and h-index on the About me card are updated every Monday by `.github/workflows/scopus-stats.yml`, which runs `scripts/update_scopus_stats.py` (Scopus author ID 57208179791) and commits to `main` if they changed. It needs the repository secret `SCOPUS_API_KEY` (an Elsevier API key). Don't edit those two numbers by hand; run the workflow from the Actions tab instead.

## Contact
Email addresses are written into the page by JavaScript (a small script near the end of the file) so Cloudflare's email protection doesn't replace them with "[email protected]". Do not turn them back into plain `mailto:` links in the HTML.

## Working rules
- Make only the change the owner asked for. Keep the rest of the file as it is.
- Check the page in a browser after visual changes (desktop and phone width).
- Commit messages: short and plain, e.g. "Add publication 02". Push to `main` only when the owner asks, or when they've asked for the site to be updated.
