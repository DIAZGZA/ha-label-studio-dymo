"""Every text of the page has its Spanish version."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ADDON = Path(__file__).parents[1] / "label_studio"
sys.path.insert(0, str(ADDON))
import app

SPANISH = (ADDON / "templates" / "i18n.html").read_text(encoding="utf-8")
KEYS = {re.sub(r'\\"', '"', key) for key in re.findall(r'^  "((?:[^"\\]|\\.)*)": "', SPANISH, re.M)}
# Names and examples that are the same in every language.
SAME = {"Label Studio", "Label Studio for Home Assistant", "CUPS", "DYMO", "/dev/usb/lp0", "192.168.1.50", "9100", "+", "−"}


class Texts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found, self.skip = set(), 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "style", "code", "title") or attrs.get("id") in ("font", "language", "date_format"):
            self.skip += 1
        self.found |= {attrs[name] for name in ("placeholder", "title", "aria-label", "alt") if attrs.get(name)}

    def handle_endtag(self, tag):
        if tag in ("script", "style", "code", "title") or (tag == "select" and self.skip):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip and re.search(r"[A-Za-z+−]", data):
            self.found.add(data.strip())


def test_everything_on_the_page_is_translated():
    page = app.app.test_client().get("/").text
    texts = Texts()
    texts.feed(page)
    assert len(texts.found) > 60
    assert not texts.found - KEYS - SAME
    source = (ADDON / "templates" / "index.html").read_text(encoding="utf-8")
    used = set(re.findall(r"\bt\('([^']+)'", source))
    assert len(used) > 12 and not used - KEYS


def test_words_are_split_in_spanish():
    import label_renderer

    assert label_renderer._hyphenator("es").inserted("mantequilla") == "man-te-qui-lla"


def test_icon_and_logo_are_served():
    client = app.app.test_client()
    for name in ("icon.png", "logo.png"):
        assert client.get(f"/image/{name}").data.startswith(b"\x89PNG")
    assert client.get("/image/app.py").status_code == 404
