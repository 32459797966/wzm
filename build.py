#!/usr/bin/env python3
"""Rebuild index.html from the editable sources in src/.

Everything the reader needs is inlined, so GitHub Pages only has to serve
one file: styles, scripts, the 48-second music track and all vector art.
Usage:  python3 build.py
"""
from base64 import b64encode
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
OUT = HERE / "index.html"


def read(name: str) -> str:
    path = SRC / name
    if not path.exists():
        sys.exit(f"Missing source file: {path}")
    return path.read_text(encoding="utf-8")


def main() -> None:
    page = read("page.html")
    # Figures are generated, not hand-copied, so the art stays editable code.
    sys.path.insert(0, str(SRC))
    from figures import art  # noqa: E402
    from bs4 import BeautifulSoup  # noqa: E402

    def figure(scene: str) -> str:
        # Same serialisation the page template uses, so output stays diff-stable.
        raw = f'<figure class="story-illustration">{art(scene)}</figure>'
        return str(BeautifulSoup(raw, "html.parser").figure)

    for token, scene in (
        ("{{ART_INTRO}}", "夜里的暖窗"),
        ("{{ART_COMMUTE}}", "下班去上课"),
        ("{{ART_KITCHEN}}", "小小的料理课堂"),
        ("{{ART_MUSIC}}", "窗边的一小段旋律"),
    ):
        page = page.replace(token, figure(scene), 1)
    audio = SRC / "music.wav"
    if not audio.exists():
        sys.exit(f"Missing audio: {audio}")

    # Inline as a data URI: no network request, works from file:// and Pages.
    audio_uri = "data:audio/wav;base64," + b64encode(audio.read_bytes()).decode("ascii")

    for token, value in (("{{CSS}}", read("page.css")), ("{{JS}}", read("page.js")), ("{{AUDIO}}", audio_uri)):
        if token not in page:
            sys.exit(f"Placeholder {token} not found in src/page.html")
        page = page.replace(token, value, 1)

    OUT.write_text(page, encoding="utf-8")
    print(f"Built {OUT.name}: {OUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
