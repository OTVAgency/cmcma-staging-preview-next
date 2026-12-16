#!/usr/bin/env python3
"""Batch HTML updates for Dec 7 staging revision."""
import re
from pathlib import Path

from site_fragments import BRAND_HEADER, SOCIAL_ICONS, build_nav

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'coming-soon.html', 'leadership.html'}

OLD_BRAND_RE = re.compile(
    r'<a class="brand" href="index\.html"><img alt="" height="64" src="assets/cmcma-logo\.webp" width="64"/><span><strong>CMCMA</strong></span></a>'
)
OLD_NAV_RE = re.compile(
    r'<nav aria-label="Primary navigation" class="primary-nav" id="primary-navigation">.*?</nav>',
    re.DOTALL,
)
OLD_SOCIAL_RE = re.compile(
    r'<div class="sourced-content" data-source="S01 S05" id="info-social-links">.*?</div>',
    re.DOTALL,
)

REPLACEMENTS = [
    ('leadership.html', 'about.html'),
    ('href="content.html"', 'href="media-hub.html"'),
    ('Content Hub', 'Media Hub'),
    ('Regenerative Medicine Education Summit (annual)', 'Regenerative Medicine Summit'),
    ('Regenerative Medicine Education Summit', 'Regenerative Medicine Summit'),
    ('Norman Harris, personal LinkedIn</a></p><p><a href="https://www.facebook.com/ComfortMeasuresMedia/">Comfort Measures Media on Facebook</a></p><p><a href="https://www.instagram.com/comfortmeasuresmedia/">Comfort Measures Media on Instagram</a></p>', ''),
    ('personal LinkedIn', ''),
]

SUMMIT_FUNDING_RE = re.compile(
    r'<aside class="needs-info" data-info="Summit funding sources" id="info-summit-funding">.*?</aside>',
    re.DOTALL,
)


def patch_file(path: Path) -> bool:
    if path.name in SKIP:
        return False
    text = path.read_text(encoding='utf-8')
    orig = text
    current = path.name

    text = OLD_BRAND_RE.sub(BRAND_HEADER, text)
    text = OLD_NAV_RE.sub(build_nav(current), text, count=1)
    if 'id="info-social-links"' in text:
        text = OLD_SOCIAL_RE.sub(SOCIAL_ICONS, text, count=1)

    for old, new in REPLACEMENTS:
        text = text.replace(old, new)

    text = SUMMIT_FUNDING_RE.sub(
        '<p class="small"><strong>The January 21, 2027 Summit is free.</strong></p>',
        text,
    )

  # contact page social block in aside
    contact_social_old = re.compile(
        r'<div class="sourced-content" data-source="S01 S05" id="info-contact-social"><p>.*?</div><div class="sourced-content"><p><a href="https://www\.facebook\.com/ComfortMeasuresMedia/">.*?</div>',
        re.DOTALL,
    )
    contact_social_new = (
        '<div class="sourced-content social-icons" data-source="S01 S05" id="info-contact-social">'
        + SOCIAL_ICONS.split('id="info-social-links">', 1)[1]
    )
    if path.name == 'contact.html':
        text = contact_social_old.sub(contact_social_new, text)

    if text != orig:
        path.write_text(text, encoding='utf-8')
        return True
    return False


def main():
    changed = []
    for path in sorted(ROOT.glob('*.html')):
        if patch_file(path):
            changed.append(path.name)
    print('Updated', len(changed), 'files')
    for name in changed:
        print(' -', name)


if __name__ == '__main__':
    main()