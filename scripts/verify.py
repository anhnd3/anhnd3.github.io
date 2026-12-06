"""Validate the root site before publishing."""
from pathlib import Path
from xml.etree import ElementTree as ET
import json, re

SITE = Path(__file__).resolve().parents[1]
ROOT = "https://anhnd3.github.io/"

html = (SITE / "index.html").read_text(encoding="utf-8")
assert f'<link href="{ROOT}" rel="canonical"/>' in html, "Root canonical missing"
assert "index,follow" in html, "Root page must be indexable"
assert "Head of Consumer" not in html, "Use Senior Manager as current role"
assert "research-portfolio/about" not in html, "Stale About URL left in root page"
graph = json.loads(re.search(r'<script type="application/ld\+json">([\s\S]*?)</script>', html).group(1))["@graph"]
person = next(n for n in graph if n["@type"] == "Person")
assert person["@id"] == ROOT + "#person" and person["url"] == ROOT, "Person identity not at root"
assert '"@type":"Event"' not in html, "Past talks must not be Event items (Google requires location for Event rich results)"

robots = (SITE / "robots.txt").read_text(encoding="utf-8")
for sm in (ROOT + "sitemap.xml", ROOT + "research-portfolio/sitemap.xml"):
    assert f"Sitemap: {sm}" in robots, f"robots.txt missing {sm}"
assert "Disallow: /\n" not in robots, "robots.txt blocks the host"

ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
locs = [e.text for e in ET.parse(SITE / "sitemap.xml").getroot().iter(ns + "loc")]
assert ROOT in locs, "Root URL missing from sitemap"
assert "Recommender systems" in person["knowsAbout"]
assert "https://anhnd3.github.io/research-portfolio/articles/cross-service-signal/" in html and "https://anhnd3.github.io/research-portfolio/articles/cross-service-signal/" in (SITE/"llms.txt").read_text(encoding="utf-8")
assert (SITE / "googlef3637ee6fdc70f85.html").is_file(), "GSC verification file missing"
print(f"Root site verified: {len(locs)} sitemap URL(s)")
