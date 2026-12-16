# Shared HTML fragments for CMCMA staging site (used by apply scripts).

BRAND_HEADER = (
    '<a class="brand brand--site" href="index.html">'
    '<img alt="" height="64" src="assets/cmcma-logo.webp" width="64"/>'
    '<span class="brand-text"><strong>Comfort Measures Consulting Media &amp; Advocacy</strong></span></a>'
)

SOCIAL_ICONS = '''<div class="sourced-content social-icons" data-source="S01 S05" id="info-social-links">
<a href="https://www.youtube.com/@ComfortMeasuresMedia" rel="noopener noreferrer" target="_blank" aria-label="Comfort Measures Media on YouTube"><svg class="icon-social" aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="currentColor"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.5V8.5L15.8 12l-6.2 3.5z"/></svg></a>
<a href="https://www.facebook.com/ComfortMeasuresMedia/" rel="noopener noreferrer" target="_blank" aria-label="Comfort Measures Media on Facebook"><svg class="icon-social" aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="currentColor"><path d="M24 12.1c0-6.6-5.4-12-12-12S0 5.5 0 12.1c0 6 4.4 11 10.1 11.9v-8.4H7.1v-3.5h3V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.2 2.7.2v3h-1.5c-1.5 0-2 .9-2 1.9v2.3h3.4l-.5 3.5h-2.9v8.4C19.6 23.1 24 18.1 24 12.1z"/></svg></a>
<a href="https://www.instagram.com/comfortmeasuresmedia/" rel="noopener noreferrer" target="_blank" aria-label="Comfort Measures Media on Instagram"><svg class="icon-social" aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="currentColor"><path d="M12 2.2c3.2 0 3.6 0 4.9.1 1.2.1 1.9.2 2.3.4.6.2 1 .5 1.5 1 .5.5.8.9 1 1.5.2.4.3 1.1.4 2.3.1 1.3.1 1.7.1 4.9s0 3.6-.1 4.9c-.1 1.2-.2 1.9-.4 2.3-.2.6-.5 1-1 1.5-.5.5-.9.8-1.5 1-.4.2-1.1.3-2.3.4-1.3.1-1.7.1-4.9.1s-3.6 0-4.9-.1c-1.2-.1-1.9-.2-2.3-.4-.6-.2-1-.5-1.5-1-.5-.5-.8-.9-1-1.5-.2-.4-.3-1.1-.4-2.3C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.9c.1-1.2.2-1.9.4-2.3.2-.6.5-1 1-1.5.5-.5.9-.8 1.5-1 .4-.2 1.1-.3 2.3-.4C8.4 2.2 8.8 2.2 12 2.2zm0 1.8c-3.1 0-3.5 0-4.7.1-1 .1-1.6.2-2 .3-.5.2-.8.4-1.1.7-.3.3-.5.6-.7 1.1-.1.4-.2 1-.3 2-.1 1.2-.1 1.6-.1 4.7s0 3.5.1 4.7c.1 1 .2 1.6.3 2 .2.5.4.8.7 1.1.3.3.6.5 1.1.7.4.1 1 .2 2 .3 1.2.1 1.6.1 4.7.1s3.5 0 4.7-.1c1-.1 1.6-.2 2-.3.5-.2.8-.4 1.1-.7.3-.3.5-.6.7-1.1.1-.4.2-1 .3-2 .1-1.2.1-1.6.1-4.7s0-3.5-.1-4.7c-.1-1-.2-1.6-.3-2-.2-.5-.4-.8-.7-1.1-.3-.3-.6-.5-1.1-.7-.4-.1-1-.2-2-.3-1.2-.1-1.6-.1-4.7-.1zm0 3.4a5.6 5.6 0 1 1 0 11.2 5.6 5.6 0 0 1 0-11.2zm0 1.8a3.8 3.8 0 1 0 0 7.6 3.8 3.8 0 0 0 0-7.6zm5.9-3.7a1.3 1.3 0 1 1-2.6 0 1.3 1.3 0 0 1 2.6 0z"/></svg></a>
</div>'''

NAV_LINKS = [
    ('index.html', 'Home'),
    ('about.html', 'About'),
    ('programs.html', 'Programs'),
    ('media-hub.html', 'Media Hub'),
    ('edutainment.html', 'Edutainment Center', 'nav-cta'),
    ('events.html', 'Events'),
    ('get-involved.html', 'Get Involved'),
    ('contact.html', 'Contact'),
    ('donate.html', 'Giving (coming soon)'),
]


def build_nav(current: str) -> str:
    parts = ['<nav aria-label="Primary navigation" class="primary-nav" id="primary-navigation">']
    for item in NAV_LINKS:
        if len(item) == 3:
            href, label, extra_class = item
        else:
            href, label = item
            extra_class = None
        cls = f' class="{extra_class}"' if extra_class else ''
        if href == current:
            if extra_class:
                parts.append(f'<a aria-current="page" class="{extra_class}" href="{href}">{label}</a>')
            else:
                parts.append(f'<a aria-current="page"{cls} href="{href}">{label}</a>')
        elif href == 'events.html' and current in (
            'past-events.html',
            'comfy-connections.html',
            'regenerative-medicine-summit.html',
        ):
            parts.append(f'<a aria-current="page"{cls} href="{href}">{label}</a>')
        elif href == 'media-hub.html' and current == 'shows.html':
            parts.append(f'<a aria-current="page"{cls} href="{href}">{label}</a>')
        else:
            parts.append(f'<a{cls} href="{href}">{label}</a>')
    parts.append('</nav>')
    return ''.join(parts)