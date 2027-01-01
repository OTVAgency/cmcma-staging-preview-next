#!/usr/bin/env python3
"""Remove leftover [CONFIRM]/[PLACEHOLDER] fragments from HTML."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CONFIRM = re.compile(r'\s*\[CONFIRM:[^\]]*\](?:</span>)?', re.DOTALL)
PLACEHOLDER = re.compile(r'\[PLACEHOLDER:[^\]]*\]', re.DOTALL)
ORPHAN_SPAN = re.compile(r'</span>(?=\s*[^<])')
EMPTY_P = re.compile(r'<p>\s*</p>\s*')
DOUBLE_P = re.compile(r'<p><p>')
DOUBLE_P_END = re.compile(r'</p></div>')


def clean(text: str) -> str:
    text = CONFIRM.sub('', text)
    text = PLACEHOLDER.sub('', text)
    text = text.replace('Florida</span>', 'Florida')
    text = text.replace('based in Florida.', 'based in Florida.')
    text = re.sub(r'\s+</span>', '', text)
    text = re.sub(r'<span class="confirm-marker"><span class="info-label">[^<]*</span>\s*', '', text)
    text = EMPTY_P.sub('', text)
    text = DOUBLE_P.sub('<p>', text)
    text = re.sub(
        r'Wednesday, May 27, 2026, 4:30 to 6:00 PM, 4:30 to 6:00 PM',
        'Wednesday, May 27, 2026, 4:30 to 6:00 PM',
        text,
    )
    text = text.replace(
        'These events were produced before the nonprofit was formed, under Comfort Measures Consulting. Norman said he wants them shown as a track record.',
        'These events took place before CMCMA was formed. They were produced by Comfort Measures Consulting and Comfort Measures Media.',
    )
    text = text.replace(
        'We will do our best to keep the site current. </li>',
        'We will do our best to keep the site current. If an event is canceled or moved, we will update the event page and, where we can, the registration listing.</li>',
    )
    text = text.replace(
        'Photos and video may be used to share the event. </li>',
        'Photos and video may be used to share the event. If you do not want to be photographed or recorded, tell the event host or email info@cmcma.org.</li>',
    )
    text = re.sub(
        r'CMCMA selects and reviews educational sessions\.\s*</p>',
        'CMCMA selects and reviews educational sessions. See our <a href="sponsor-disclosure.html">Sponsor Disclosure</a> page.</p>',
        text,
        count=1,
    )
    text = re.sub(r'<p>\s*</p>', '', text)
    return text


def main() -> None:
    for html in ROOT.glob('*.html'):
        t = html.read_text(encoding='utf-8')
        t2 = clean(t)
        if t2 != t:
            html.write_text(t2, encoding='utf-8')
            print(html.name)


if __name__ == '__main__':
    main()