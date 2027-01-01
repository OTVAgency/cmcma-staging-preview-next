#!/usr/bin/env python3
"""Transform copied staging HTML into launch-ready output."""

from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META_PATH = ROOT / "scripts" / "launch-meta-descriptions.json"

_day = date.today().day
LAUNCH_DATE = date.today().strftime(f"%B {_day}, %Y")
LAUNCH_DATE_ISO = date.today().isoformat()


def load_meta() -> dict[str, str]:
    return json.loads(META_PATH.read_text(encoding="utf-8"))


def strip_staging_ui(text: str) -> str:
    patterns = [
        re.compile(r'<div class="staging-banner"[^>]*>.*?</div>\s*', re.DOTALL),
        re.compile(r'<p class="draft-banner"[^>]*>.*?</p>\s*', re.DOTALL),
        re.compile(r'<p class="preview-mark"[^>]*>.*?</p>\s*', re.DOTALL),
        re.compile(r'<p class="form-preview-note"[^>]*>.*?</p>\s*', re.DOTALL),
        re.compile(r'<meta content="noindex,nofollow,noarchive" name="robots"/>\s*', re.I),
        re.compile(
            r'<div class="footer-bottom"><p>CMCMA · Phase 1 staging preview</p>'
            r'<p>Educational content · no live signups or payments</p></div>',
        ),
        re.compile(
            r'<div class="sourced-content"[^>]*id="info-newsletter-provider"[^>]*>'
            r'<p>Existing newsletter provider: Mailchimp\.</p></div>\s*',
        ),
        re.compile(
            r'<p class="small">Newsletter copy is prepared for review\. '
            r'Mailchimp audience, sender and consent approval remain pending\.</p>\s*',
        ),
        re.compile(r'<p class="small">Organization LinkedIn: pending\.</p>\s*'),
    ]
    for pat in patterns:
        text = pat.sub("", text)
    # Neutral newsletter blurb when footer newsletter column remains
    text = text.replace(
        '<p class="eyebrow">Stay connected</p><h2>The conversation continues.</h2>',
        '<p class="eyebrow">Stay connected</p><h2>The conversation continues.</h2>'
        '<p class="small">Get CMCMA updates by email.</p>',
        1,
    )
    return text


def apply_meta_descriptions(text: str, fname: str, meta: dict[str, str]) -> str:
    if fname not in meta:
        return text
    desc = meta[fname].replace("&", "&amp;").replace('"', "&quot;")
    return re.sub(
        r'<meta content="[^"]*" name="description"/>',
        f'<meta content="{desc}" name="description"/>',
        text,
        count=1,
    )


def replace_launch_dates(text: str) -> str:
    text = text.replace("upon publication", LAUNCH_DATE)
    text = re.sub(
        r'<span data-launch-date="">[^<]*</span>',
        LAUNCH_DATE,
        text,
    )
    return text


def replace_newsletter_thanks(text: str) -> str:
    old = "We received your newsletter request and will follow up when signups are active."
    new = "Thanks for signing up. We'll be in touch with CMCMA updates."
    text = text.replace(old, new)
    text = re.sub(
        r'<p>Thanks for connecting\.</p><p>We received your newsletter request[^<]*</p>',
        f"<p>{new}</p>",
        text,
    )
    return text


def hide_for_launch(text: str, fname: str) -> str:
    if fname == "transparency.html":
        return ""  # drop page from dist
    text = re.sub(
        r'<a href="transparency\.html">Governance &amp; Transparency</a>',
        "",
        text,
    )
    # Hide presenting sponsor block if still present
    text = re.compile(
        r'<section[^>]*id="presenting-sponsor"[^>]*>.*?</section>\s*',
        re.DOTALL,
    ).sub("", text)
    text = re.compile(
        r'<div[^>]*data-launch-hide="[^"]*"[^>]*>.*?</div>\s*',
        re.DOTALL,
    ).sub("", text)
    return text


def scan_placeholders(text: str, fname: str) -> list[str]:
    issues: list[str] = []
    if "[CONFIRM:" in text or "[PLACEHOLDER:" in text:
        issues.append(f"{fname}: bracket marker remains")
    if "class=\"needs-info\"" in text or "class='needs-info'" in text:
        issues.append(f"{fname}: needs-info block remains")
    if "info-label" in text:
        issues.append(f"{fname}: info-label remains")
    if "INFO NEEDED" in text.upper() or "SETUP PENDING" in text.upper():
        issues.append(f"{fname}: review label text remains")
    return issues


def process_out(out: Path, *, allow_placeholders: bool) -> None:
    meta = load_meta()
    all_issues: list[str] = []

    for html in sorted(out.glob("*.html")):
        text = html.read_text(encoding="utf-8")
        text = strip_staging_ui(text)
        text = apply_meta_descriptions(text, html.name, meta)
        text = replace_launch_dates(text)
        text = replace_newsletter_thanks(text)
        text = hide_for_launch(text, html.name)
        if not text.strip():
            html.unlink(missing_ok=True)
            continue
        html.write_text(text, encoding="utf-8")
        all_issues.extend(scan_placeholders(text, html.name))

    # copyright in site-config.js copy
    cfg = out / "site-config.js"
    if cfg.exists():
        cfg.write_text(
            cfg.read_text(encoding="utf-8").replace("copyrightYear: 2026", "copyrightYear: 2027"),
            encoding="utf-8",
        )

    (out / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")

    if all_issues and not allow_placeholders:
        print("Launch build FAILED: unresolved staging markers or review boxes:", file=sys.stderr)
        for item in all_issues:
            print(f"  - {item}", file=sys.stderr)
        sys.exit(1)
    if all_issues:
        print(f"Warning: {len(all_issues)} placeholder issue(s) allowed for preview.")


def main() -> None:
    allow = "--allow-placeholders" in sys.argv
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / "_launch-dist"
    process_out(out, allow_placeholders=allow)


if __name__ == "__main__":
    main()