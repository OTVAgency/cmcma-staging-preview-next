import { chromium } from 'playwright';
import { mkdir } from 'fs/promises';
import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import path from 'path';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, 'docs/screenshots');
const LAUNCH_PORT = 8787;

const PAGES = [
  { file: 'index.html', slug: 'home' },
  { file: 'about.html', slug: 'about' },
  { file: 'regenerative-medicine-summit.html', slug: 'summit' },
  { file: 'past-events.html', slug: 'past-events' },
  { file: 'privacy.html', slug: 'privacy' },
  { file: 'contact.html', slug: 'contact' },
];

function startPhpServer(docroot, port) {
  return spawn(
    'php',
    ['-d', `sendmail_path=php ${path.join(ROOT, 'scripts/fake-sendmail.php')}`, '-S', `127.0.0.1:${port}`, '-t', docroot],
    { stdio: 'ignore', cwd: ROOT }
  );
}

async function shot(page, name, width) {
  await page.setViewportSize({ width, height: width === 390 ? 844 : 900 });
  await page.screenshot({ path: path.join(OUT, name), fullPage: true });
}

const launchServer = startPhpServer(path.join(ROOT, '_launch-dist'), LAUNCH_PORT);
await new Promise((r) => setTimeout(r, 600));

const browser = await chromium.launch();
await mkdir(OUT, { recursive: true });

try {
  const ctx = await browser.newContext();
  const page = await ctx.newPage();
  for (const { file, slug } of PAGES) {
    await page.goto(`http://127.0.0.1:${LAUNCH_PORT}/${file}`, { waitUntil: 'networkidle' });
    await shot(page, `launch-${slug}-1440.png`, 1440);
    await shot(page, `launch-${slug}-390.png`, 390);
  }
  await ctx.close();
} finally {
  launchServer.kill('SIGTERM');
  await browser.close();
}

console.log(`Screenshots saved under ${OUT}/launch-*.png`);