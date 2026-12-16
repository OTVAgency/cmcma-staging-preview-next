#!/usr/bin/env python3
"""One-off batch updates for Grok build review branch. Not for production merge automation."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD_FOOTER_TAX = "A 501(c)(3) application is pending."
NEW_FOOTER_TAX = "This website does not currently accept donations."

REPLACEMENTS = [
    (OLD_FOOTER_TAX, NEW_FOOTER_TAX),
    (
        '<p class="notice">A 501(c)(3) application is pending. Publish governance materials only when ready and approved.</p>',
        '<p class="notice">Draft summaries below are for review. Adopted documents and downloads will be published when approved.</p>',
    ),
    (
        'meta content="Legal name, mission, and tax status of Comfort Measures Consulting Media &amp; Advocacy, Inc. (CMCMA), which has a 501(c)(3) application pending."',
        'meta content="Legal name, mission, and public information for Comfort Measures Consulting Media &amp; Advocacy, Inc. (CMCMA) staging preview."',
    ),
]


def main() -> None:
    for path in sorted(ROOT.glob("*.html")):
        text = path.read_text(encoding="utf-8")
        original = text
        for old, new in REPLACEMENTS:
            text = text.replace(old, new)
        if text != original:
            path.write_text(text, encoding="utf-8")
            print("updated", path.name)


if __name__ == "__main__":
    main()