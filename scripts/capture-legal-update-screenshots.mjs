import { chromium } from 'playwright';
import { createServer } from 'http';
import { readFileSync } from 'fs';
import { join, extname } from 'path';
import { fileURLToPath } from 'url';

const root = join(fileURLToPath(new URL('.', import.meta.url)), '..');
const mime = {
  '.html': 'text/html',
  '.js': 'text/javascript',
  '.css': 'text/css',
  '.webp': 'image/webp',
  '.jpg': 'image/jpeg',
  '.png': 'image/png',
  '.mp4': 'video/mp4',
  '.txt': 'text/plain',
};

const server = createServer((req, res) => {
  const path = join(root, decodeURIComponent(req.url === '/' ? '/index.html' : req.url.split('?')[0]));
  try {
    const data = readFileSync(path);
    res.writeHead(200, { 'Content-Type': mime[extname(path)] || 'application/octet-stream' });
    res.end(data);
  } catch {
    res.writeHead(404);
    res.end('Not found');
  }
});

await new Promise((resolve) => server.listen(8765, '127.0.0.1', resolve));

const browser = await chromium.launch();
const outDir = join(root, 'docs/screenshots');

const shots = [
  { name: 'footer', url: '/index.html', selector: '.site-footer' },
  { name: 'mission', url: '/about.html', selector: '#mission' },
  { name: 'contact', url: '/contact.html', selector: '#contact' },
  { name: 'nonprofit-disclosure', url: '/nonprofit-disclosure.html', selector: '#policy' },
];

for (const width of [1280, 390]) {
  for (const { name, url, selector } of shots) {
    const page = await browser.newPage({ viewport: { width, height: 900 } });
    await page.goto(`http://127.0.0.1:8765${url}`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(300);
    const el = page.locator(selector).first();
    await el.scrollIntoViewIfNeeded();
    await el.screenshot({ path: join(outDir, `legal-update-${name}-${width}.png`) });
    await page.close();
  }
}

await browser.close();
server.close();
console.log('Screenshots saved to docs/screenshots/');