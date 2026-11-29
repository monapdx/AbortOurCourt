"""Add newly listed Abort the Supreme Court blog posts to the RSS feed."""

import json
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import format_datetime
from html import unescape
from pathlib import Path
from urllib.parse import urljoin, urlsplit

SITE = "https://abortsupremecourt.com"
ROOT = Path(__file__).resolve().parents[1]
FEED = ROOT / "feed.xml"
SEEN = ROOT / "scripts/rss-seen-posts.json"
ATOM = "http://www.w3.org/2005/Atom"
ET.register_namespace("atom", ATOM)


def listed_posts():
    html = (ROOT / "posts.html").read_text(encoding="utf-8")
    for article in re.findall(r"<article\b[^>]*>(.*?)</article\s*>", html, re.I | re.S):
        heading = re.search(r"<h3\b[^>]*>(.*?)</h3\s*>", article, re.I | re.S)
        if not heading:
            continue
        title = " ".join(unescape(re.sub(r"<[^>]*>", "", heading[1])).split())
        for href in re.findall(r"""<a\s[^>]*?\bhref\s*=\s*["']([^"']+)["']""", article, re.I):
            link = urlsplit(urljoin(SITE, unescape(href)))
            if (link.netloc == urlsplit(SITE).netloc
                    and re.fullmatch(r"/posts/[^/]+\.html", link.path)
                    and (ROOT / link.path.lstrip("/")).is_file()):
                yield title, link.path
                break


def main():
    seen = set(json.loads(SEEN.read_text(encoding="utf-8")))
    tree = ET.parse(FEED)
    channel = tree.getroot().find("channel")
    published = format_datetime(datetime.now(timezone.utc), usegmt=True)
    items = []
    for title, path in listed_posts():
        if path in seen:
            continue
        seen.add(path)
        url = urljoin(SITE, path)
        item = ET.Element("item")
        ET.SubElement(item, "title").text = title
        ET.SubElement(item, "link").text = url
        ET.SubElement(item, "guid", isPermaLink="true").text = url
        ET.SubElement(item, "pubDate").text = published
        items.append(item)

    if items:
        first_item = next((i for i, node in enumerate(channel) if node.tag == "item"), len(channel))
        channel[first_item:first_item] = items
        ET.indent(tree, space="  ")
        FEED.write_bytes(ET.tostring(tree.getroot(), encoding="utf-8", xml_declaration=True) + b"\n")
        SEEN.write_text(json.dumps(sorted(seen), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
