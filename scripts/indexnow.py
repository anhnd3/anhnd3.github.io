"""Notify IndexNow about the root sitemap's URLs. Runs after deploy; never blocks publishing."""
from pathlib import Path
from xml.etree import ElementTree as ET
import json, urllib.request

SITE = Path(__file__).resolve().parents[1] / "site"
ROOT = "https://anhnd3.github.io/"
keys = [p for p in SITE.glob("*.txt") if len(p.stem) == 32 and p.stem == p.read_text(encoding="utf-8").strip()]
assert len(keys) == 1, "Expected exactly one IndexNow key file"
key = keys[0].stem
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
urls = [l.text for l in ET.parse(SITE / "sitemap.xml").getroot().findall("s:url/s:loc", ns)]
body = json.dumps({"host": "anhnd3.github.io", "key": key, "keyLocation": f"{ROOT}{key}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(f"IndexNow: HTTP {r.status} for {len(urls)} URLs")
