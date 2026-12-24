#!/usr/bin/env node
/**
 * cx-jury / pack.mjs — builds one hashed evidence pack for a blind critic.
 *
 *   node pack.mjs <url> --out <dir> [--crawl] [--nav] [--journey journey.json] [--max 10] [--hovers 8]
 *   node pack.mjs --manifest <dir>            # (re)hash an existing pack only
 *
 * Runs, in order: shoot.mjs (desktop, throttled phone, reduced motion, focus, hover pairs, axe),
 * audit.mjs (SEO, metadata, weight, placeholder copy) into audit.txt, and, in cx mode, the
 * cx-audit journey-walk.mjs into journeys/. Then writes manifest.json: url, date, tool versions,
 * and every file with its size and sha256, plus a sanity block that says whether the evidence is
 * scoreable (hero frame present and not blank, no bot wall). The critic gets the pack folder and
 * nothing else; scorecard.mjs refuses citations that are not in the pack.
 */
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync, mkdirSync, readdirSync, statSync, existsSync } from 'node:fs';
import { dirname, join, resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));

export function walk(dir, base = dir) {
  const out = [];
  for (const name of readdirSync(dir).sort()) {
    const p = join(dir, name);
    const st = statSync(p);
    if (st.isDirectory()) out.push(...walk(p, base));
    else if (name !== 'manifest.json') out.push({ path: relative(base, p).split('\\').join('/'), bytes: st.size, sha256: createHash('sha256').update(readFileSync(p)).digest('hex') });
  }
  return out;
}

const BOT_WALL = /(just a moment|verify you are human|access denied|attention required|captcha|robot olmadığınızı)/i;

export function sanity(dir) {
  const files = walk(dir);
  const heroes = files.filter(f => /(^|\/)d-01-hero\.png$/.test(f.path));
  const reports = files.filter(f => /(^|\/)report\.json$/.test(f.path));
  const issues = [];
  if (!heroes.length) issues.push('no d-01-hero.png: shoot.mjs did not capture a first screen');
  for (const h of heroes) if (h.bytes < 8000) issues.push(`${h.path} is ${h.bytes} bytes: probably a blank frame`);
  for (const r of reports) {
    try {
      const j = JSON.parse(readFileSync(join(dir, r.path), 'utf-8'));
      const title = j.desktop?.title || j.title || '';
      if (BOT_WALL.test(title)) issues.push(`${r.path}: page title "${title}" looks like a bot or login wall`);
    } catch { issues.push(`${r.path}: not valid JSON`); }
  }
  return { scoreable: issues.length === 0, issues, heroes: heroes.length, reports: reports.length };
}

export function manifest(dir, meta = {}) {
  const m = { ...meta, packedAt: new Date().toISOString(), node: process.version, files: walk(dir), sanity: sanity(dir) };
  writeFileSync(join(dir, 'manifest.json'), JSON.stringify(m, null, 2));
  return m;
}

const run = (script, args, opts = {}) => {
  const r = spawnSync(process.execPath, [script, ...args], { encoding: 'utf-8', maxBuffer: 64 * 1024 * 1024, ...opts });
  return { code: r.status, stdout: r.stdout || '', stderr: r.stderr || '' };
};

if (isMain(import.meta.url)) {
  const argv = process.argv.slice(2);
  const opt = (k, d) => { const i = argv.indexOf(`--${k}`); return i > -1 ? argv[i + 1] : d; };
  if (argv.includes('--manifest')) {
    const m = manifest(resolve(opt('manifest')));
    console.log(`${m.files.length} files hashed; scoreable: ${m.sanity.scoreable}`);
    process.exit(m.sanity.scoreable ? 0 : 2);
  }
  const url = argv.find((a, i) => !a.startsWith('--') && !['--out', '--journey', '--max', '--hovers'].includes(argv[i - 1]));
  if (!url || !opt('out')) { console.error('usage: pack.mjs <url> --out <dir> [--crawl] [--nav] [--journey j.json] [--max n] [--hovers n]'); process.exit(1); }
  const out = resolve(opt('out'));
  mkdirSync(out, { recursive: true });
  const log = [];
  const shootArgs = [url, '--out', join(out, 'shots'), '--hovers', opt('hovers', '8')];
  if (argv.includes('--crawl')) shootArgs.push('--crawl');
  if (argv.includes('--nav')) shootArgs.push('--nav');
  const s = run(join(here, 'shoot.mjs'), shootArgs);
  writeFileSync(join(out, 'shoot.log'), s.stdout.slice(-20000) + s.stderr.slice(-20000));
  log.push(['shoot.mjs', s.code]);
  const a = run(join(here, 'audit.mjs'), [url, '--max', opt('max', argv.includes('--crawl') ? '40' : '10')]);
  writeFileSync(join(out, 'audit.txt'), a.stdout + (a.stderr ? `\n--- stderr ---\n${a.stderr}` : ''));
  log.push(['audit.mjs', a.code]); // exit 1 = the audit found a FAIL; that is evidence, not a broken run
  if (opt('journey')) {
    const j = run(join(here, '../../cx-audit/scripts/journey-walk.mjs'), [resolve(opt('journey')), join(out, 'journeys')]);
    log.push(['journey-walk.mjs', j.code]);
  }
  const m = manifest(out, { url, host: new URL(url).host, steps: log.map(([tool, code]) => ({ tool, code })) });
  for (const [t, c] of log) console.log(`${t.padEnd(18)} exit ${c}`);
  console.log(`${m.files.length} files hashed into ${relative(process.cwd(), join(out, 'manifest.json'))}`);
  if (!m.sanity.scoreable) { console.error('NOT SCOREABLE:\n- ' + m.sanity.issues.join('\n- ')); process.exit(2); }
  if (s.code !== 0) { console.error('shoot.mjs failed; see shoot.log'); process.exit(1); }
}
