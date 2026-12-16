# CMCMA staging preview — build notes

## Brand and compliance copy rules

- Use **CMCMA**, never CMM.
- Say **501(c)(3) application pending** where tax status is mentioned. Never say tax-deductible. Never state that 501(c)(3) status is granted or approved.
- Keep **Donate / Giving** inactive until counsel and the client approve.
- Do **not** list board members on the site (no board section).
- Do **not** publish a street, home, or mailing address.
- Avoid em-dashes in site copy.
- Keep **noindex** on all preview pages (`robots.txt` + meta robots).

## Single source for draft governing fields

Governing documents are still drafts. The public **legal name**, **mission statement**, and **contact email** live in `site-config.js` only:

- `legalName`
- `missionStatement`
- `contactEmail`
- `copyrightYear` (footer copyright line)

`app.js` applies these values to `[data-site-legal-name]`, `[data-site-mission]`, `[data-site-contact-email]`, `#info-legal-name`, `#info-mission`, footer contact mailto links, and the footer copyright line. When final bylaws or filings are approved, update `site-config.js` once and redeploy.

## Verification

After legal or org copy changes, load key pages in a browser, capture footer / mission / contact / nonprofit disclosure screenshots, and grep the tree for old contact emails, tax-deductible language, and published addresses.