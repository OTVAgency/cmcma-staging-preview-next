import { chromium } from 'playwright';
import { mkdir } from 'fs/promises';

const BASE = 'https://otvagency.github.io/cmcma-staging-preview-next/';
const OUT = 'docs/screenshots';

const browser = await chromium.launch();
const page = await browser.newPage();
await mkdir(OUT, { recursive: true });

await page.setViewportSize({ width: 1280, height: 900 });
await page.goto(BASE, { waitUntil: 'networkidle' });

const dots = page.locator('[data-slideshow-dot]');
const count = await dots.count();

for (let i = 0; i < count; i += 1) {
  await dots.nth(i).click();
  await page.waitForTimeout(1000);
  await page.locator('.hero-slideshow-viewport').scrollIntoViewIfNeeded();
  await page.screenshot({ path: `${OUT}/hero-slide-${i + 1}-1280.png` });
}

await page.setViewportSize({ width: 390, height: 844 });
await page.goto(BASE, { waitUntil: 'networkidle' });
await page.screenshot({ path: `${OUT}/hero-slide-1-390.png` });

await browser.close();
console.log(`Captured ${count} hero slides at 1280 and slide 1 at 390`);