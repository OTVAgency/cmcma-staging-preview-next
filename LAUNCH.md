# CMCMA launch checklist (SiteGround)

Staging stays on GitHub Pages (`main`) with staging banners, `noindex`, and form preview notes. Production uploads come from the launch build folder, not from the staging tree as-is.

## 1. Build the launch copy

From the repo root:

```bash
./scripts/build-launch.sh
```

Use `./scripts/build-launch.sh --allow-placeholders` only for a partial preview. Production cutover must pass without that flag.

Output: `_launch-dist/` (gitignored; not published to GitHub Pages).

The script:

- Copies root-level HTML, assets, `inquiry.php`, and `config/` (not `_docs-internal/`)
- Runs `scripts/launch-postprocess.py` to strip staging-only copy (banner, draft banners, footer "Phase 1 staging preview" lines, Mailchimp review footer, LinkedIn pending, newsletter pending note, form preview notes)
- Applies launch meta descriptions from `scripts/launch-meta-descriptions.json`
- Sets legal "upon publication" dates to the build date
- Drops `transparency.html` and removes its footer link from the dist
- Removes `noindex` meta tags and replaces `robots.txt` with `Allow: /`
- Sets `copyrightYear` to 2027 in the dist copy of `site-config.js`
- Fails the build if `[CONFIRM]`, `[PLACEHOLDER]`, or yellow review boxes remain in dist HTML

Upload the contents of `_launch-dist/` to the SiteGround document root for `cmcma.org`.

## 2. Mail recipient

Edit `config/mail.php` on the server (or in the repo before building):

- **Staging default in repo:** `devtest@otv.agency`
- **At launch:** set `CMCMA_RECIPIENT` to `info@cmcma.org`

`inquiry.php` sends from `no-reply@cmcma.org` with `Reply-To` set to the submitter.

## 3. PHP on SiteGround

Ensure `inquiry.php` and `config/mail.php` are deployed and that PHP `mail()` is enabled for the domain. Test Contact, Get Involved, and newsletter forms after DNS cutover.

## 4. Giving / donate

Donate content is in `_docs-internal/donate.html` only. Do not publish a giving page until Florida charity registration is confirmed.

## 5. What stays on staging only

Do not remove from the GitHub Pages branch:

- Yellow staging banner (`data-staging-banner`)
- Draft review banners (`draft-banner`)
- `noindex` robots meta and `robots.txt` `Disallow: /`
- Form preview notes on `*.github.io`