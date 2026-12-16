import { chromium } from 'playwright';
import { mkdir } from 'fs/promises';

const BASE = 'https://otvagency.github.io/cmcma-staging-preview-next/';
const OUT = 'docs/screenshots';

const pages = [
  ['home', ''],
  ['about', 'about.html'],
  ['media-hub', 'media-hub.html'],
  ['events', 'events.html'],
  ['contact', 'contact.html'],
];

const prefix = process.argv[2];
if (!prefix || !['polish-before', 'polish-after', 'hero-slideshow'].includes(prefix)) {
  console.error('Usage: node polish-screenshots.mjs polish-before|polish-after|hero-slideshow');
  process.exit(1);
}

const browser = await chromium.launch();
const page = await browser.newPage();
await mkdir(OUT, { recursive: true });

if (prefix === 'hero-slideshow') {
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.locator('.hero-slideshow-viewport').scrollIntoViewIfNeeded();
  await page.screenshot({ path: `${OUT}/hero-slideshow-1280.png` });
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.screenshot({ path: `${OUT}/hero-slideshow-390.png` });
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.locator('[data-slideshow-dot]').nth(1).click();
  await page.waitForTimeout(1200);
  await page.screenshot({ path: `${OUT}/hero-slideshow-1280-slide2.png` });
} else {
  for (const [name, path] of pages) {
    await page.setViewportSize({ width: 1280, height: 900 });
    await page.goto(`${BASE}${path}`, { waitUntil: 'networkidle' });
    await page.screenshot({ path: `${OUT}/${prefix}-${name}-1280.png`, fullPage: false });
  }
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.screenshot({ path: `${OUT}/${prefix}-home-390.png` });
}

await browser.close();
console.log(`Saved ${prefix} screenshots`);