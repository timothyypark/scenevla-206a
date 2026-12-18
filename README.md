# SceneVLA | EECS 206A

Technical report for UC Berkeley EECS 206A, Group 42, Fall 2026.

Project website: https://timothyypark.github.io/scenevla-206a/

## Repository structure

- `sections/`: seven independent, reviewable report sections
- `assets/site.css` and `assets/site.js`: responsive site layout and navigation
- `assets/figures/`: project-derived figures (not illustrative photographs)
- `assets/media/`: curated original simulation clips and stills
- `docs/media-sources.json`: source revision, paths and checksums for the selected media
- `scripts/build.py`: dependency-free generator with anchor and local asset checks
- `index.html`: built report served by GitHub Pages
- `docs/owner-checklist.md`: outstanding evidence / confirmation
- `docs/evidence-review.md`: section review summary

## Build and preview

```sh
python3 scripts/build.py
python3 -m http.server 8000
```

Open http://localhost:8000. Edit the source fragments, not the generated index. Commit the generated index after editing. Supplemental analysis lives in native <details> blocks within the relevant sections; keep the default narrative concise. GitHub Pages serves the root of the main branch; enable Pages under repository Settings → Pages → Deploy from a branch → main / (root).

The report separates calibrated simulated dynamics, closed-loop experiments and the physical demonstration. Claims requiring further evidence are labeled directly in the report. Only selected simulation media are included; the complete source media archive and private implementation remain separate.
