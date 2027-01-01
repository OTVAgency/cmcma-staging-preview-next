#!/usr/bin/env python3
"""Apply launch placeholder answers to staging HTML (no external spec file in repo)."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CONFIRM = re.compile(r'<span class="confirm-marker">.*?</span>', re.DOTALL)
NEEDS_INFO = re.compile(
    r'<(?:div|aside) class="needs-info[^"]*"[^>]*>.*?</(?:div|aside)>',
    re.DOTALL,
)
PREVIEW_MARK = re.compile(r'<p class="preview-mark"[^>]*>.*?</p>\s*', re.DOTALL)


def global_cleanup(text: str) -> str:
    text = text.replace(
        '<p class="small">Organization LinkedIn: pending.</p>',
        '',
    )
    text = text.replace(
        'We received your newsletter request and will follow up when signups are active.',
        "Thanks for signing up. We'll be in touch with CMCMA updates.",
    )
    text = text.replace(
        '<h3>Thank you.</h3><p>We received your message and will respond when we can.</p>',
        '<h3>Thank you.</h3><p>Thanks for reaching out to CMCMA. We have received your inquiry and will reply using the email you provided.</p>',
    )
    text = text.replace(
        '<h3>Thanks for connecting.</h3><p>We received your interest and will follow up when we can.</p>',
        '<h3>Thanks for connecting.</h3><p>Thanks for your interest in CMCMA. We have received your information and will follow up using the email you provided.</p>',
    )
    text = CONFIRM.sub('', text)
    text = NEEDS_INFO.sub('', text)
    text = PREVIEW_MARK.sub('', text)
    return text


def patch_accessibility(text: str) -> str:
    old = re.compile(
        r'<div class="policy"><div class="needs-info"[^>]*id="info-policy"[^>]*>.*?</div></div>',
        re.DOTALL,
    )
    statement = """<div class="policy">
<h2 class="legal-heading">Our commitment</h2>
<p>CMCMA wants everyone to be able to use this website. We aim to follow the Web Content Accessibility Guidelines (WCAG) 2.1 Level AA.</p>
<h2 class="legal-heading">What we have done</h2>
<p>Pages use clear headings, a skip link, visible keyboard focus, text alternatives for images, readable contrast, and layouts that work on phones and computers.</p>
<h2 class="legal-heading">Known limits</h2>
<p>Some videos link out to YouTube or podcast platforms, and those services control their own players and captions.</p>
<h2 class="legal-heading">Need help?</h2>
<p>If you have trouble using any part of this site, or need an accommodation for one of our events, email <a href="mailto:info@cmcma.org">info@cmcma.org</a> or call <a href="tel:8508792182">850-879-2182</a> and tell us the page or event and the problem. We will work with you to find a solution.</p>
</div>"""
    text = old.sub(statement, text)
    text = text.replace(
        '<p class="preview-mark">Draft for review · not an adopted policy</p>',
        '',
    )
    return text


def main() -> None:
    edited: list[str] = []

    # comfy-connections
    p = ROOT / 'comfy-connections.html'
    t = p.read_text(encoding='utf-8')
    t = re.sub(
        r'<h2>At a glance</h2>\s*<ul>.*?</ul>',
        '<h2>At a glance</h2>\n<p>Comfy Connections meets monthly in the Tampa Bay area. Email <a href="mailto:info@cmcma.org">info@cmcma.org</a> to hear about the next gathering.</p>',
        t,
        flags=re.DOTALL,
    )
    t = t.replace(
        '<p><strong>Speakers:</strong> Past guests are not confirmed future speakers. </p>',
        '<p><strong>Speakers:</strong> Past guests are not confirmed future speakers.</p>',
    )
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # contact
    p = ROOT / 'contact.html'
    t = p.read_text(encoding='utf-8')
    t = re.sub(
        r'<h2>Contact form</h2>.*?<div><form',
        '<h2>Contact form</h2><div><form',
        t,
        count=1,
        flags=re.DOTALL,
    )
    t = t.replace(
        '<button class="btn" type="submit">Send message</button>',
        '<label class="checkbox" for="contact-consent"><input id="contact-consent" name="consent" required="" type="checkbox" value="yes"/> You may contact me about this inquiry. This does not subscribe me to a newsletter.</label>\n<button class="btn" type="submit">Send message</button>',
    )
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # events + index next gathering
    for name in ('events.html', 'index.html'):
        p = ROOT / name
        t = p.read_text(encoding='utf-8')
        t = re.sub(
            r'Next gathering:.*?(</span></p>|<span class="confirm-marker">.*?</span></p>)',
            'Meets monthly in the Tampa Bay area.</p>',
            t,
            count=1,
            flags=re.DOTALL,
        )
        p.write_text(global_cleanup(t), encoding='utf-8')
        edited.append(name)

    # get-involved
    p = ROOT / 'get-involved.html'
    t = p.read_text(encoding='utf-8')
    t = re.sub(
        r'<p>The staging forms are demo only\..*?</p>',
        '',
        t,
        flags=re.DOTALL,
    )
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # index newsletter
    p = ROOT / 'index.html'
    t = p.read_text(encoding='utf-8')
    t = re.sub(
        r'<div class="needs-info" data-info="Homepage newsletter provider.*?id="info-newsletter-setup">.*?</div>',
        '',
        t,
        flags=re.DOTALL,
    )
    t = t.replace(
        'I agree to receive email updates from CMCMA and understand I can unsubscribe at any time.',
        'I would like to receive CMCMA community news, educational content and event updates by email. I can unsubscribe at any time.',
    )
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # nonprofit-disclosure
    p = ROOT / 'nonprofit-disclosure.html'
    t = p.read_text(encoding='utf-8')
    t = t.replace(
        '<p><strong>Last updated:</strong> </p>',
        '<p><strong>Last updated:</strong> <span data-launch-date="">upon publication</span></p>',
    )
    t = re.sub(
        r'<strong>Last updated:</strong>.*?</p>',
        '<p><strong>Last updated:</strong> <span data-launch-date="">upon publication</span></p>',
        t,
        count=1,
    )
    t = t.replace('<strong>Mailing address:</strong> <br/>', '')
    t = re.sub(r'<strong>Mailing address:</strong>.*?(?=<br/>)', '', t)
    t = t.replace(
        'A nonprofit corporation organized in ',
        'A nonprofit corporation organized in Florida<br/>',
    )
    t = re.sub(
        r'A nonprofit corporation organized in (?:Florida)?<span.*?</span>',
        'A nonprofit corporation organized in Florida',
        t,
    )
    t = re.sub(
        r'<h2 class="legal-heading">Charitable solicitation in Florida</h2>\s*<p>.*?</p>',
        '<h2 class="legal-heading">Charitable solicitation in Florida</h2>\n'
        '<p>CMCMA does not currently solicit or accept donations through this website.</p>\n'
        '<p>This website does not currently take payments or gifts.</p>',
        t,
        flags=re.DOTALL,
    )
    t = re.sub(r'<h2 class="legal-heading">Related businesses</h2>\s*<p>.*?</p>', '', t, flags=re.DOTALL)
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # past-events
    p = ROOT / 'past-events.html'
    t = p.read_text(encoding='utf-8')
    t = t.replace(
        '<p>These events were produced before the nonprofit was formed, under Comfort Measures Consulting. Norman said he wants them shown as a track record. </p>',
        '<p>These events took place before CMCMA was formed. They were produced by Comfort Measures Consulting and Comfort Measures Media.</p>',
    )
    t = re.sub(
        r'<p><strong>Date:</strong> November 11, 2026 .*?<br/>',
        '<p><strong>Date:</strong> November 11, 2026, 4:30 to 6:30 PM<br/><strong>Place:</strong> Compass Rose of Brandon, 320 S Lakewood Dr, Brandon, Florida<br/>',
        t,
        count=1,
    )
    t = re.sub(
        r'<strong>Date:</strong> Wednesday, May 27[^<]*',
        '<strong>Date:</strong> Wednesday, May 27, 2026, 4:30 to 6:00 PM',
        t,
        count=1,
    )
    t = re.sub(
        r'<strong>Date:</strong> <br/>',
        '<strong>Date:</strong> July 27 to 28, 2026<br/>',
        t,
        count=1,
    )
    t = t.replace(', Orlando, FL ', ' ')
    t = re.sub(
        r'<aside class="needs-info compact">.*?</aside>',
        '',
        t,
        flags=re.DOTALL,
    )
    # Strip permission paragraphs on Aviata / Vivo
    t = re.sub(r'<br/>\s*<span class="confirm-marker">.*?</span>', '', t)
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # privacy
    p = ROOT / 'privacy.html'
    t = p.read_text(encoding='utf-8')
    t = re.sub(
        r'<p><strong>Effective date:</strong>.*?</p>',
        '<p><strong>Effective date:</strong> <span data-launch-date="">upon publication</span><br/>\n<strong>Last updated:</strong> <span data-launch-date="">upon publication</span></p>',
        t,
        count=1,
        flags=re.DOTALL,
    )
    t = t.replace(
        'a nonprofit organization based in .',
        'a nonprofit organization based in Florida.',
    )
    t = re.sub(r'based in <span.*?</span>', 'based in Florida', t)
    t = t.replace(
        '<li><strong>Contact and inquiry forms:</strong> your name, email address, the type of inquiry, and your message. </li>',
        '<li><strong>Contact and inquiry forms:</strong> your name, email address, the type of inquiry, and your message.</li>',
    )
    t = re.sub(
        r'<li><strong>Newsletter signup:</strong>.*?</li>',
        '<li><strong>Newsletter signup:</strong> your name and email address, handled through Mailchimp.</li>',
        t,
    )
    t = re.sub(
        r'<li><strong>Volunteer and partner forms:</strong>.*?</li>',
        '<li><strong>Volunteer and partner forms:</strong> your name, email address, an optional phone number, your interest, and your message.</li>',
        t,
    )
    t = re.sub(
        r'<li>Basic technical data such as.*?staging preview uses none\.\]</span></li>',
        '<li>This website is hosted by SiteGround, which keeps standard server logs. This website does not use analytics tools, advertising pixels, or embedded video players.</li>',
        t,
        flags=re.DOTALL,
    )
    t = re.sub(
        r'Registration for events such as.*?CMCMA receives and keeps\.\]</span>',
        'Registration for events such as the Regenerative Medicine Summit happens on Eventbrite. Eventbrite collects and handles that information under its own terms and privacy policy. We may receive registration details, such as names and email addresses, from Eventbrite to plan and run the event.',
        t,
        flags=re.DOTALL,
    )
    t = re.sub(
        r'We share information only with service providers.*?complete list of service providers\.\]</span>',
        'We share information only with service providers who help us run the website, email, and events, and only as needed for their services. Our service providers are SiteGround (website hosting), our email provider, Mailchimp (newsletter), and Eventbrite (event registration). We may also share information if the law requires it or to protect people\'s safety. We do not sell your personal information.',
        t,
        flags=re.DOTALL,
    )
    t = re.sub(
        r'<h2 class="legal-heading">Cookies</h2>\s*<p>.*?</p>',
        '<h2 class="legal-heading">Cookies</h2>\n<p>This website does not use analytics or advertising cookies.</p>',
        t,
        flags=re.DOTALL,
    )
    t = re.sub(
        r'<p>CMCMA<br/>\s*<span class="confirm-marker">.*?</span><br/>\s*info@cmcma.org',
        '<p>CMCMA<br/>\ninfo@cmcma.org',
        t,
        flags=re.DOTALL,
    )
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # terms
    p = ROOT / 'terms.html'
    t = p.read_text(encoding='utf-8')
    t = re.sub(
        r'<p><strong>Effective date:</strong>.*?</p>',
        '<p><strong>Effective date:</strong> <span data-launch-date="">upon publication</span><br/>\n<strong>Last updated:</strong> <span data-launch-date="">upon publication</span></p>',
        t,
        count=1,
        flags=re.DOTALL,
    )
    t = re.sub(r'based in <span.*?</span>', 'based in Florida', t)
    t = t.replace(
        'We will do our best to keep the site current. </li>',
        'We will do our best to keep the site current. If an event is canceled or moved, we will update the event page and, where we can, the registration listing.</li>',
    )
    t = t.replace(
        'Photos and video may be used to share the event. </li>',
        'Photos and video may be used to share the event. If you do not want to be photographed or recorded, tell the event host or email info@cmcma.org.</li>',
    )
    t = re.sub(
        r'CMCMA selects and reviews educational sessions\. .*?</p>',
        'CMCMA selects and reviews educational sessions. See our <a href="sponsor-disclosure.html">Sponsor Disclosure</a> page.</p>',
        t,
        count=1,
    )
    t = re.sub(
        r'<p>These terms are governed by the laws of.*?counsel to decide\.\]</span></p>',
        '<p>These terms are governed by the laws of the State of Florida.</p>',
        t,
        flags=re.DOTALL,
    )
    t = re.sub(
        r'<p>CMCMA<br/>\s*<span class="confirm-marker">.*?</span><br/>\s*info@cmcma.org',
        '<p>CMCMA<br/>\ninfo@cmcma.org',
        t,
        flags=re.DOTALL,
    )
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # summit
    p = ROOT / 'regenerative-medicine-summit.html'
    t = p.read_text(encoding='utf-8')
    t = re.sub(r'<h2>Speakers and agenda</h2>\s*<p>.*?</p>', '', t, flags=re.DOTALL)
    t = re.sub(
        r'<h2>Presenting sponsor</h2>\s*<p>.*?</p>',
        '',
        t,
        flags=re.DOTALL,
    )
    t = t.replace(
        '<li>Parking, accessibility, and arrival details: </li>',
        '',
    )
    t = re.sub(r'<li>Parking, accessibility, and arrival details:.*?</li>', '', t)
    t = t.replace('Questions: info@cmcma.org .', 'Questions: info@cmcma.org.')
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # sponsor-disclosure
    p = ROOT / 'sponsor-disclosure.html'
    t = p.read_text(encoding='utf-8')
    t = re.sub(
        r'<div class="needs-info"[^>]*id="info-policy"[^>]*>.*?</div>',
        '<p>Sponsors and exhibitors are thanked by name. We do not list sponsor pricing, and sponsor support does not decide which educational sessions are presented. Questions: <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p>',
        t,
        flags=re.DOTALL,
    )
    t = t.replace('<p class="preview-mark">Draft for review · not an adopted policy</p>', '')
    p.write_text(global_cleanup(t), encoding='utf-8')
    edited.append(p.name)

    # Remaining html files: global cleanup only
    done = set(edited)
    for html in ROOT.glob('*.html'):
        if html.name in done:
            continue
        t = html.read_text(encoding='utf-8')
        t2 = global_cleanup(t)
        if t2 != t:
            html.write_text(t2, encoding='utf-8')
            edited.append(html.name)

    # accessibility last (special)
    p = ROOT / 'accessibility.html'
    t = patch_accessibility(p.read_text(encoding='utf-8'))
    p.write_text(global_cleanup(t), encoding='utf-8')

    print('Edited:', ', '.join(sorted(set(edited))))


if __name__ == '__main__':
    main()