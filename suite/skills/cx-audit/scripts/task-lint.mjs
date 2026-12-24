#!/usr/bin/env node
// task-lint.mjs: R9 leading-task check for participant test plans (references/task-writing.md).
//
//   node task-lint.mjs <project>                       every plan: 04b-frame/ia.json, 03-audit/tests/*/tasks.json,
//                                                      05-concepts/<route>/tests/*/tasks.json
//   node task-lint.mjs <tasks.json|ia.json> [--extract <01-extract>] [--html <prototype/index.html>]
//   flags: --json  --strict (exit 1 on warnings)
//
// Labels come from 01-extract/<site>/*-dom.json (menus, buttons) and, for a route's plan, from that route's
// prototype (buttons, links, tabs). It never rewrites a task: it names the echo, the step and the count.
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { readFileSync, existsSync, statSync } from 'node:fs';
import { join, resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { extractLabels, htmlLabels, lintPlan, findPlans } from './lib/task-lint.mjs';

export function lintProject(proj) {
  const base = extractLabels(join(proj, '01-extract'));
  return findPlans(proj).map(p => {
    let plan; try { plan = JSON.parse(readFileSync(p.file, 'utf-8')); } catch (e) { return { ...p, errors: [`invalid JSON: ${e.message}`], warnings: [] }; }
    const route = p.stage === 'concepts' ? relative(join(proj, '05-concepts'), p.file).split(/[\\/]/)[0] : null;
    const html = route ? join(proj, '05-concepts', route, 'prototype', 'index.html') : null;
    const labels = [...base, ...(html && existsSync(html) ? htmlLabels(readFileSync(html, 'utf-8'), route) : [])];
    return { ...p, route, ...lintPlan(plan, { labels }) };
  });
}

function main(argv) {
  const target = argv.find(a => !a.startsWith('--'));
  if (!target) { console.error('usage: task-lint.mjs <project|tasks.json> [--extract dir] [--html file] [--json] [--strict]'); return 2; }
  const opt = (k) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : null; };
  const abs = resolve(target);
  let res;
  if (statSync(abs).isDirectory()) res = lintProject(abs);
  else {
    const labels = [...extractLabels(opt('--extract') && resolve(opt('--extract'))), ...(opt('--html') ? htmlLabels(readFileSync(resolve(opt('--html')), 'utf-8')) : [])];
    res = [{ file: abs, ...lintPlan(JSON.parse(readFileSync(abs, 'utf-8')), { labels }) }];
  }
  const errs = res.reduce((n, r) => n + r.errors.length, 0), warns = res.reduce((n, r) => n + r.warnings.length, 0);
  if (argv.includes('--json')) console.log(JSON.stringify({ plans: res.map(r => ({ ...r, file: relative(process.cwd(), r.file) })), errors: errs, warnings: warns }, null, 2));
  else {
    if (!res.length) console.log('no task plans found');
    for (const r of res) {
      console.log(`${relative(process.cwd(), r.file)}: ${r.errors.length} error(s), ${r.warnings.length} warning(s)`);
      r.errors.forEach(m => console.log(`  ERROR ${m}`)); r.warnings.forEach(m => console.log(`  WARN  ${m}`));
    }
  }
  return errs ? 2 : warns && argv.includes('--strict') ? 1 : 0;
}

if (isMain(import.meta.url)) process.exitCode = main(process.argv.slice(2));
