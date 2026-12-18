#!/usr/bin/env python3
"""Compose the report from independently reviewable section fragments."""
from pathlib import Path
from html.parser import HTMLParser
from hashlib import sha256
from urllib.parse import urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = [
    ("01-introduction", "introduction", "Introduction"),
    ("02-design", "design", "Design"),
    ("03-implementation", "implementation", "Implementation"),
    ("04-results", "results", "Results"),
    ("05-conclusion", "conclusion", "Conclusion"),
    ("06-team", "team", "Team"),
    ("07-materials", "materials", "Additional materials"),
]
nav = "\n".join(f'<a href="#{anchor}">{label}</a>' for _, anchor, label in SECTIONS)
fragments = []
for filename, anchor, _ in SECTIONS:
    fragment = (ROOT / "sections" / f"{filename}.html").read_text()
    if f'id="{anchor}"' not in fragment:
        raise ValueError(f"Missing section anchor: {filename}")
    fragments.append(fragment.strip())
report = "\n".join(fragments)
def versioned(asset):
    return f"{asset}?v={sha256((ROOT / asset).read_bytes()).hexdigest()[:12]}"
html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="SceneVLA: scene-graph-grounded language navigation for drones. UC Berkeley EECS 206A final project report.">
  <meta name="theme-color" content="#122e39">
  <title>SceneVLA | EECS 206A</title>
  <link rel="stylesheet" href="{versioned('assets/site.css')}">
  <script src="{versioned('assets/site.js')}" defer></script>
</head>
<body>
  <a class="skip-link" href="#introduction">Skip to report</a>
  <header class="hero">
    <div class="masthead"><a class="brand" href="#top">SceneVLA<span> / EECS 206A</span></a><a class="repo-link" href="https://github.com/timothyypark/scenevla-206a">GitHub ↗</a></div>
    <div class="hero-content" id="top">
      <div class="hero-copy">
        <p class="hero-kicker">UC Berkeley · Fall 2026 · Group 42</p>
        <h1>SceneVLA</h1>
        <p class="hero-subtitle">Scene-Graph-Grounded Language Navigation for Drones</p>
        <p class="hero-description">A reconstructed warehouse, dynamics-aware simulation and language-guided flight.</p>
        <p class="authors">Timothy Park &amp; Surya Suresh</p>
        <div class="hero-actions"><a class="button-link primary" href="#implementation">Explore implementation</a><a class="button-link ghost" href="#results">View results</a></div>
      </div>
      <figure class="hero-visual hero-image">
        <img src="assets/media/onboard-view.jpg" alt="Simulated onboard view toward the right gate opening and dinosaur landmark" width="640" height="360" fetchpriority="high">
        <figcaption>Simulated camera view · Scene 2</figcaption>
      </figure>
    </div>
  </header>
  <div class="layout">
    <aside class="sidebar"><nav aria-label="Report sections"><p class="nav-title">Project report</p>{nav}</nav><div class="sidebar-foot">Simulation and hardware results are reported separately.<a href="https://github.com/timothyypark/scenevla-206a/blob/main/docs/owner-checklist.md">Open verification items ↗</a></div></aside>
    <main id="report">
      <div class="report-status"><span class="status pending-status">Working report</span><span>Documented evidence is separated from details that still need confirmation.</span></div>
      {report}
    </main>
  </div>
  <footer><div><strong>SceneVLA</strong><span>EECS 206A · UC Berkeley · Fall 2026</span></div><a href="#top">Back to top ↑</a></footer>
</body>
</html>
"""
class Validate(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.anchors = []
        self.assets = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            assert attrs["id"] not in self.ids, f"Duplicate id {attrs['id']}"
            self.ids.add(attrs["id"])
        if tag == "a":
            href = attrs.get("href", "")
            if href.startswith("#"):
                self.anchors.append(href[1:])
            elif not re.match(r"^[a-z]+:", href) and href:
                self.assets.append(href)
        if tag in {"img", "script", "video", "source"}:
            if "src" in attrs:
                self.assets.append(attrs["src"])
            if tag == "video" and "poster" in attrs:
                self.assets.append(attrs["poster"])
            if tag == "video":
                assert "controls" in attrs, "Video requires user controls"
                assert "autoplay" not in attrs, "Video must not autoplay"
            if tag == "img":
                assert attrs.get("alt"), "Image missing alternative text"
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.assets.append(attrs["href"])
v = Validate()
v.feed(html)
assert not (missing := set(v.anchors) - v.ids), f"Missing anchors: {missing}"
assert not (missing := [a for a in v.assets if not (ROOT / urlsplit(a).path).is_file()]), f"Missing files: {missing}"
(ROOT / "index.html").write_text(html)
print(f"Built index.html ({len(fragments)} sections, {len(v.ids)} anchor IDs), all local links and assets verified.")
