// Adapted from juliobsz/skills (MIT, (c) 2026 Julio) — https://github.com/juliobsz/skills — for cx-studio.
// Changes: Playwright/axe-core also resolve from the cx-studio plugin root (scripts/setup.sh installs them).
// Resolve a Chromium for Playwright without forcing a download: bundled → any cached build →
// system Chrome/Edge. Requires `playwright` (or `playwright-core`) resolvable from the project.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { createRequire } from 'node:module';

import { fileURLToPath } from 'node:url';
// Resolution order: the current project, then the cx-studio plugin root (where scripts/setup.sh installs Playwright).
const PLUGIN_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..');
const reqs = [createRequire(path.join(process.cwd(), 'noop.js')), createRequire(path.join(PLUGIN_ROOT, 'noop.js'))];
export const resolveFrom = (name) => { for (const r of reqs) { try { return r.resolve(name); } catch {} } return null; };
async function loadPlaywright() {
  for (const name of ['playwright', 'playwright-core']) {
    const p = resolveFrom(name);
    if (p) { try { return await import(p.replace(/\\/g, '/').replace(/^([A-Za-z]):/, 'file:///$1:')); } catch {} }
    try { return await import(name); } catch {}
  }
  console.error('Playwright not found. Run in the project: npm i -D playwright');
  process.exit(1);
}

function cachedChromes() {
  const roots = [
    process.env.PLAYWRIGHT_BROWSERS_PATH,
    process.env.LOCALAPPDATA && path.join(process.env.LOCALAPPDATA, 'ms-playwright'),
    path.join(os.homedir(), '.cache', 'ms-playwright'),
    path.join(os.homedir(), 'Library', 'Caches', 'ms-playwright'),
  ].filter(Boolean);
  const found = [];
  for (const root of roots) {
    if (!fs.existsSync(root)) continue;
    for (const dir of fs.readdirSync(root).filter((d) => /^chromium-\d+/.test(d)).sort().reverse()) {
      for (const rel of ['chrome-win64/chrome.exe', 'chrome-win/chrome.exe', 'chrome-linux64/chrome', 'chrome-linux/chrome',
        'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing',
        'chrome-mac/Chromium.app/Contents/MacOS/Chromium']) {
        const p = path.join(root, dir, rel);
        if (fs.existsSync(p)) found.push(p);
      }
    }
  }
  return found;
}

export async function launch() {
  const pw = await loadPlaywright();
  const chromium = pw.chromium || pw.default?.chromium;
  const args = ['--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
  try { return await chromium.launch({ args }); } catch {}
  for (const executablePath of cachedChromes()) {
    try { return await chromium.launch({ executablePath, args }); } catch {}
  }
  for (const channel of ['chrome', 'msedge']) {
    try { return await chromium.launch({ channel, args }); } catch {}
  }
  console.error('No Chromium found. Run: npx playwright install chromium');
  process.exit(1);
}
