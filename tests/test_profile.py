"""Offline checks for the profile's navigation, local links and responsive images."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


class ProfileHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "a":
            self.links.append(values["href"])
        if tag == "img":
            self.images.append(values)
            self.links.append(values["src"])
        if tag == "source":
            self.links.extend(item.split()[0] for item in values["srcset"].split(","))


class ProfileTests(unittest.TestCase):
    def test_local_references(self):
        for page in ROOT.glob("*.md"):
            content = page.read_text(encoding="utf-8")
            html = ProfileHTML()
            html.feed(content)
            for ref in html.links + re.findall(r"\]\(([^)\s]+)\)", content):
                target = urlsplit(ref)
                if target.scheme or target.netloc or not target.path:
                    continue
                with self.subTest(page=page.name, link=ref):
                    self.assertTrue((page.parent / target.path).is_file())

    def test_profile_navigation(self):
        content = (ROOT / "README.md").read_text(encoding="utf-8")
        html = ProfileHTML()
        html.feed(content)
        # GitHub prefixes rendered profile headings and strips punctuation.
        headings = {
            "#user-content-" + re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            for title in re.findall(r"^## (.+)$", content, re.MULTILINE)
        }
        navigation = [link for link in html.links if link.startswith("#")]
        self.assertTrue(navigation)
        for link in navigation:
            self.assertIn(link, headings)

    def test_accessible_profile_images(self):
        html = ProfileHTML()
        html.feed((ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertTrue(html.images)
        for image in html.images:
            self.assertTrue(image.get("alt", "").strip(), image["src"])
        for ref in html.links:
            if ref.startswith("assets/") and ref.endswith(".svg"):
                with self.subTest(image=ref):
                    svg = ElementTree.parse(ROOT / ref).getroot()
                    self.assertIn("viewBox", svg.attrib)
                    for tag in ("title", "desc"):
                        self.assertTrue(svg.findtext("{http://www.w3.org/2000/svg}" + tag))


if __name__ == "__main__":
    unittest.main()
