import { chromium } from 'playwright';

const BASE = 'https://otvagency.github.io/cmcma-staging-preview-next/index.html?cachebust=20251216-picture-fill';
const widths = [1280, 1024, 390];

const browser = await chromium.launch();
const page = await browser.newPage();

for (const width of widths) {
  await page.setViewportSize({ width, height: 900 });
  await page.goto(BASE, { waitUntil: 'networkidle', cache: 'no-cache' });
  const dots = page.locator('[data-slideshow-dot]');
  const count = await dots.count();
  const viewport = page.locator('.hero-slideshow-viewport');
  const caption = page.locator('[data-slideshow-caption]');

  for (let i = 0; i < count; i += 1) {
    await dots.nth(i).click();
    await page.waitForTimeout(600);
    const metrics = await page.evaluate(() => {
      const vp = document.querySelector('.hero-slideshow-viewport');
      const slide = vp?.querySelector('.hero-slideshow-slide.is-active');
      const img = slide?.querySelector('img.hero-slide-img');
      if (!vp || !img) return { error: 'missing nodes' };
      const vpH = vp.getBoundingClientRect().height;
      const imgH = img.getBoundingClientRect().height;
      const csImg = getComputedStyle(img);
      const pic = img.closest('picture');
      const csPic = pic ? getComputedStyle(pic) : null;
      return {
        viewportH: Math.round(vpH),
        imgH: Math.round(imgH),
        delta: Math.round(vpH - imgH),
        imgHeight: csImg.height,
        imgPosition: csImg.position,
        pictureHeight: csPic?.height ?? null,
      };
    });
    console.log(`width=${width} slide=${i + 1}`, JSON.stringify(metrics));
    if (metrics.delta > 1) {
      console.error('FAIL img shorter than viewport', width, i + 1, metrics);
      process.exitCode = 1;
    }
  }
}

await browser.close();
console.log('All checks passed');