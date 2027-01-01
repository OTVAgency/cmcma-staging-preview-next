#!/usr/bin/env python3
"""One-time bulk updates for launch-ready staging site."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NAV_DONATE = '<a href="donate.html">Giving (coming soon)</a>'
FOOTER_DONATE = '<a href="donate.html">Giving (coming soon)</a>'
FOOTER_DONATIONS_LINE = '<p class="small" style="margin-top:20px">This website does not currently accept donations.</p>'

FOOTER_NEWSLETTER_FORM = '''<form action="inquiry.php" aria-label="Newsletter signup" class="form-panel" data-cmcma-form="" data-confirmation="footer-newsletter-thanks" method="post">
<input name="form_name" type="hidden" value="Newsletter"/>
<input name="form_kind" type="hidden" value="newsletter"/>
<input name="return_url" type="hidden" value=""/>
<p class="form-preview-note" hidden="">Preview only: this form sends once the site is live. You can email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p>
<div aria-hidden="true" class="field field-honeypot"><label for="footer-newsletter-website">Website</label><input autocomplete="off" id="footer-newsletter-website" name="website" tabindex="-1" type="text"/></div>
<div class="field"><label for="footer-newsletter-name">Name</label><input autocomplete="name" id="footer-newsletter-name" maxlength="100" name="name" required="" type="text"/></div>
<div class="field"><label for="footer-newsletter-email">Email</label><input autocomplete="email" id="footer-newsletter-email" maxlength="254" name="email" required="" type="email"/></div>
<label class="checkbox" for="footer-newsletter-consent"><input id="footer-newsletter-consent" name="consent" required="" type="checkbox" value="yes"/> I agree to receive email updates from CMCMA and understand I can unsubscribe at any time.</label>
<button class="btn" type="submit">Join the newsletter</button>
<p class="form-note">Please do not enter private health information.</p>
<noscript><p>Enable JavaScript to submit this form, or email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p></noscript>
</form>
<div class="confirmation" hidden="" id="footer-newsletter-thanks" role="status" tabindex="-1"><p class="eyebrow">Thank you</p><h3>Thanks for connecting.</h3><p>We received your newsletter request and will follow up when signups are active.</p></div>'''

CONTACT_FORM = '''<form action="inquiry.php" aria-label="Contact inquiry" class="form-panel" data-cmcma-form="" data-confirmation="contact-thanks" method="post">
<input name="form_name" type="hidden" value="Contact"/>
<input name="form_kind" type="hidden" value="contact"/>
<input name="return_url" type="hidden" value="contact.html"/>
<p class="form-preview-note" hidden="">Preview only: this form sends once the site is live. You can email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p>
<div aria-hidden="true" class="field field-honeypot"><label for="contact-website">Website</label><input autocomplete="off" id="contact-website" name="website" tabindex="-1" type="text"/></div>
<div class="field"><label for="contact-name">Name</label><input autocomplete="name" id="contact-name" maxlength="100" name="name" required="" type="text"/></div>
<div class="field"><label for="contact-email">Email</label><input autocomplete="email" id="contact-email" maxlength="254" name="email" required="" type="email"/></div>
<div class="field"><label for="contact-type">Inquiry type</label><select id="contact-type" name="inquiry_type"><option>Guest / Media</option><option>Partner</option><option>Event</option><option>Volunteer</option><option selected="">Other</option></select></div>
<div class="field"><label for="contact-message">Message</label><textarea id="contact-message" maxlength="3000" name="message" required=""></textarea></div>
<button class="btn" type="submit">Send message</button>
<p class="form-note">Please do not enter private health information.</p>
<noscript><p>Enable JavaScript to submit this form, or email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p></noscript>
</form>
<div class="confirmation" hidden="" id="contact-thanks" role="status" tabindex="-1"><h3>Thank you.</h3><p>We received your message and will respond when we can.</p></div>'''

INVOLVED_FORM = '''<form action="inquiry.php" aria-label="Volunteer or partner interest" class="form-panel" data-cmcma-form="" data-confirmation="signup-thanks" id="signup-form" method="post">
<input name="form_name" type="hidden" value="Get Involved"/>
<input name="form_kind" type="hidden" value="involved"/>
<input name="return_url" type="hidden" value="get-involved.html"/>
<p class="form-preview-note" hidden="">Preview only: this form sends once the site is live. You can email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p>
<div aria-hidden="true" class="field field-honeypot"><label for="signup-website">Website</label><input autocomplete="off" id="signup-website" name="website" tabindex="-1" type="text"/></div>
<div class="field"><label for="signup-name">Name</label><input autocomplete="name" id="signup-name" maxlength="100" name="name" required="" type="text"/></div>
<div class="field"><label for="signup-email">Email</label><input autocomplete="email" id="signup-email" maxlength="254" name="email" required="" type="email"/></div>
<div class="field"><label for="signup-phone">Phone <span class="muted">(optional)</span></label><input autocomplete="tel" id="signup-phone" maxlength="30" name="phone" type="tel"/></div>
<div class="field"><label for="signup-interest">Interest</label><select id="signup-interest" name="interest" required=""><option value="volunteer">Volunteer</option><option value="partner">Partner</option><option value="other">Other</option></select></div>
<div class="field"><label for="signup-message">Message</label><textarea id="signup-message" maxlength="3000" name="message" required=""></textarea></div>
<button class="btn" type="submit">Send sign-up</button>
<p class="form-note">Please do not enter private health information.</p>
<noscript><p>Enable JavaScript to submit this form, or email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p></noscript>
</form>
<div class="confirmation" hidden="" id="signup-thanks" role="status" tabindex="-1"><p class="eyebrow">Thank you</p><h3>Thanks for connecting.</h3><p>We received your interest and will follow up when we can.</p></div>'''

HOME_NEWSLETTER_FORM = '''<form action="inquiry.php" aria-label="Newsletter signup" class="form-panel" data-cmcma-form="" data-confirmation="home-newsletter-thanks" method="post">
<input name="form_name" type="hidden" value="Newsletter"/>
<input name="form_kind" type="hidden" value="newsletter"/>
<input name="return_url" type="hidden" value="index.html"/>
<p class="form-preview-note" hidden="">Preview only: this form sends once the site is live. You can email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p>
<div aria-hidden="true" class="field field-honeypot"><label for="home-newsletter-website">Website</label><input autocomplete="off" id="home-newsletter-website" name="website" tabindex="-1" type="text"/></div>
<div class="field"><label for="home-newsletter-name">Name</label><input autocomplete="name" id="home-newsletter-name" maxlength="100" name="name" required="" type="text"/></div>
<div class="field"><label for="home-newsletter-email">Email</label><input autocomplete="email" id="home-newsletter-email" maxlength="254" name="email" required="" type="email"/></div>
<label class="checkbox" for="home-newsletter-consent"><input id="home-newsletter-consent" name="consent" required="" type="checkbox" value="yes"/> I agree to receive email updates from CMCMA and understand I can unsubscribe at any time.</label>
<button class="btn" type="submit">Join the newsletter</button>
<p class="form-note">Please do not enter private health information.</p>
<noscript><p>Enable JavaScript to submit this form, or email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p></noscript>
</form>
<div class="confirmation" hidden="" id="home-newsletter-thanks" role="status" tabindex="-1"><p class="eyebrow">Thank you</p><h3>Thanks for connecting.</h3><p>We received your newsletter request and will follow up when signups are active.</p></div>'''

PAGE_NEWSLETTER_FORM = '''<form action="inquiry.php" aria-label="Newsletter signup" class="form-panel" data-cmcma-form="" data-confirmation="newsletter-thanks" method="post">
<input name="form_name" type="hidden" value="Newsletter"/>
<input name="form_kind" type="hidden" value="newsletter"/>
<input name="return_url" type="hidden" value="newsletter.html"/>
<p class="form-preview-note" hidden="">Preview only: this form sends once the site is live. You can email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p>
<div aria-hidden="true" class="field field-honeypot"><label for="page-newsletter-website">Website</label><input autocomplete="off" id="page-newsletter-website" name="website" tabindex="-1" type="text"/></div>
<div class="field"><label for="page-newsletter-name">Name</label><input autocomplete="name" id="page-newsletter-name" maxlength="100" name="name" required="" type="text"/></div>
<div class="field"><label for="page-newsletter-email">Email</label><input autocomplete="email" id="page-newsletter-email" maxlength="254" name="email" required="" type="email"/></div>
<label class="checkbox" for="page-newsletter-consent"><input id="page-newsletter-consent" name="consent" required="" type="checkbox" value="yes"/> I agree to receive email updates from CMCMA and understand I can unsubscribe at any time.</label>
<button class="btn" type="submit">Join the newsletter</button>
<p class="form-note">Please do not enter private health information.</p>
<noscript><p>Enable JavaScript to submit this form, or email <a href="mailto:info@cmcma.org">info@cmcma.org</a>.</p></noscript>
</form>
<div class="confirmation" hidden="" id="newsletter-thanks" role="status" tabindex="-1"><p class="eyebrow">Thank you</p><h3>Thanks for connecting.</h3><p>We received your newsletter request and will follow up when signups are active.</p></div>'''

FOOTER_FORM_RE = re.compile(
    r'<form aria-label="Newsletter signup preview" class="form-panel" data-confirmation="footer-newsletter-thanks" data-preview-form="newsletter">.*?</form>\s*'
    r'<div class="confirmation" hidden="" id="footer-newsletter-thanks".*?</div>',
    re.DOTALL,
)

CONTACT_FORM_RE = re.compile(
    r'<form aria-label="Other inquiry preview" class="form-panel" data-confirmation="contact-thanks" data-preview-form="inquiry">.*?</form>\s*'
    r'<div class="confirmation" hidden="" id="contact-thanks".*?</div>',
    re.DOTALL,
)

INVOLVED_FORM_RE = re.compile(
    r'<form aria-label="Volunteer or partner interest preview" class="form-panel" data-confirmation="signup-thanks" data-preview-form="inquiry" id="signup-form">.*?</form>\s*'
    r'<div class="confirmation" hidden="" id="signup-thanks".*?</div>',
    re.DOTALL,
)

HOME_NEWSLETTER_RE = re.compile(
    r'<form aria-label="Newsletter signup preview" class="form-panel" data-confirmation="home-newsletter-thanks" data-preview-form="newsletter">.*?</form>\s*'
    r'<div class="confirmation" hidden="" id="home-newsletter-thanks".*?</div>',
    re.DOTALL,
)

PAGE_NEWSLETTER_RE = re.compile(
    r'<form aria-label="Newsletter signup preview" class="form-panel" data-confirmation="newsletter-thanks" data-preview-form="newsletter">.*?</form>\s*'
    r'<div class="confirmation" hidden="" id="newsletter-thanks".*?</div>',
    re.DOTALL,
)

WHY_GIVE_INDEX = re.compile(
    r'<section class="section paper" id="why-give">.*?</section>',
    re.DOTALL,
)

WHY_GIVE_INVOLVED = re.compile(
    r'<section class="section paper" id="why-give-involved">.*?</section>\s*',
    re.DOTALL,
)


def patch_file(path: Path) -> None:
    text = path.read_text(encoding='utf-8')
    orig = text

    text = text.replace(NAV_DONATE, '')
    text = text.replace(FOOTER_DONATE, '')
    text = text.replace(FOOTER_DONATIONS_LINE, '')

    text = FOOTER_FORM_RE.sub(FOOTER_NEWSLETTER_FORM, text)
    text = CONTACT_FORM_RE.sub(CONTACT_FORM, text)
    text = INVOLVED_FORM_RE.sub(INVOLVED_FORM, text)
    text = HOME_NEWSLETTER_RE.sub(HOME_NEWSLETTER_FORM, text)
    text = PAGE_NEWSLETTER_RE.sub(PAGE_NEWSLETTER_FORM, text)

    if path.name == 'index.html':
        text = WHY_GIVE_INDEX.sub('', text)
    if path.name == 'get-involved.html':
        text = WHY_GIVE_INVOLVED.sub('', text)

    if path.name == 'nonprofit-disclosure.html':
        text = text.replace(
            '<h2 class="legal-heading">Gifts and tax status</h2>\n'
            '<p>This website does not currently accept donations. CMCMA makes no statement about federal tax-exempt status or how gifts may be treated for tax purposes until official records are confirmed and published.</p>',
            '<h2 class="legal-heading">Gifts on this website</h2>\n<p>This website does not currently accept payments or gifts online.</p>',
        )

    # Set footer newsletter return_url to current page filename
    if 'data-confirmation="footer-newsletter-thanks"' in text:
        text = re.sub(
            r'(<input name="return_url" type="hidden" value=")([^"]*)(".*?footer-newsletter-thanks)',
            rf'\1{path.name}\3',
            text,
            count=1,
        )

    if text != orig:
        path.write_text(text, encoding='utf-8')
        print(f'updated {path.name}')


def main() -> None:
    for html in sorted(ROOT.glob('*.html')):
        if html.name == 'donate.html':
            continue
        patch_file(html)

    donate = ROOT / 'donate.html'
    if donate.exists():
        dest = ROOT / '_docs-internal' / 'donate.html'
        dest.parent.mkdir(parents=True, exist_ok=True)
        donate.replace(dest)
        print('moved donate.html to _docs-internal/')


if __name__ == '__main__':
    main()