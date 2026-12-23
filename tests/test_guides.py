from pathlib import Path
import re

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def test_five_linked_guides():
    guides = {ROOT / "README.md"} | {
        ROOT / "docs/i18n" / f"README.{locale}.md"
        for locale in ("zh-CN", "zh-TW", "ja", "ko")
    }
    for guide in guides:
        body = guide.read_text(encoding="utf-8")
        links = {
            (guide.parent / url).resolve()
            for url in re.findall(r"\]\(([^)]+)\)", body)
            if not url.startswith("https://")
        }
        assert guides - {guide} <= links
        for path in links:
            assert path.is_file(), path
            if path.suffix in (".png", ".jpg"):
                with Image.open(path) as image:
                    image.verify()
        for example in ("$wechat-sticker-album", "24", "晚安", "ZIP", "preview.jpg",
                        "install.ps1 -Scope Global", "install.sh --scope global"):
            assert example in body, (guide, example)
