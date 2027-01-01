import { chromium } from 'playwright';
import { mkdir } from 'fs/promises';
import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import path from 'path';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, 'docs/screenshots');
const LAUNCH_PORT = 8787;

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

const browser = await chromium.launch({
  args: ['--host-resolver-rules=MAP otvagency.github.io 127.0.0.1'],
});
await mkdir(OUT, { recursive: true });

try {
  const launchContext = await browser.newContext();
  const launchPage = await launchContext.newPage();
  await launchPage.goto(`http://127.0.0.1:${LAUNCH_PORT}/contact.html`, { waitUntil: 'networkidle' });
  await shot(launchPage, 'launch-verify-contact-1440.png', 1440);
  await shot(launchPage, 'launch-verify-contact-390.png', 390);

  await launchPage.goto(`http://127.0.0.1:${LAUNCH_PORT}/newsletter.html`, { waitUntil: 'networkidle' });
  await shot(launchPage, 'launch-verify-newsletter-390.png', 390);

  await launchContext.close();
} finally {
  launchServer.kill('SIGTERM');
  await browser.close();
}

console.log('Screenshots saved under docs/screenshots/launch-verify-* and staging-verify-*');