# SceneVLA | EECS 206A

UC Berkeley · Group 42 · Fall 2026

[Project report](https://timothyypark.github.io/scenevla-206a/) · [Flight demos](https://timothyypark.github.io/scenevla-206a/demos.html)

## Update the site

Edit `index.html` and `demos.html` directly. The pages share `assets/course.css` and `assets/course.js`. GitHub Pages serves the repository root on `main`. The old `sections/` fragments are archived and no longer feed the site.

Run these commands from the repository root with Python 3 to check links, media and controls, then preview the site.

```sh
python3 scripts/build.py
python3 -m http.server 8000
```

Open [the report](http://localhost:8000/) and [the gallery](http://localhost:8000/demos.html). The project overview retains its Zoom narration and English captions. Other local videos start muted.
