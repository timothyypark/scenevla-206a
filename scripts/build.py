#!/usr/bin/env python3
"""Validate the published pages in place. No generation step is required."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "demos.html")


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
        if tag in {"img", "script", "video", "source", "track"}:
            if "src" in attrs:
                self.assets.append(attrs["src"])
            if tag == "video" and "poster" in attrs:
                self.assets.append(attrs["poster"])
            if tag == "video":
                assert "controls" in attrs, "Video requires user controls"
                assert "autoplay" not in attrs, "Video must not autoplay"
                if attrs.get("id") != "project-video":
                    assert "muted" in attrs, "Demo must start muted"
            if tag == "img":
                assert attrs.get("alt"), "Image missing alternative text"
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.assets.append(attrs["href"])


def main():
    pages = {}
    for filename in PAGES:
        validator = Validate()
        validator.feed((ROOT / filename).read_text(encoding="utf-8"))
        validator.close()
        pages[filename] = validator
    for filename, validator in pages.items():
        missing = set(validator.anchors) - validator.ids
        assert not missing, f"{filename} missing anchors {missing}"
        for url in validator.assets:
            parts = urlsplit(url)
            path = parts.path if parts.path not in ("", "./") else "index.html"
            assert (ROOT / path).is_file(), f"{filename} missing file {path}"
            if path in pages and parts.fragment:
                assert parts.fragment in pages[path].ids, f"Missing anchor in {url}"
        print(f"Checked {filename} and {len(validator.assets)} local references")


if __name__ == "__main__":
    main()
