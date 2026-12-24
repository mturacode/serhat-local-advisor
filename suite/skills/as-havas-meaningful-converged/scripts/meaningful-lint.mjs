#!/usr/bin/env node
/**
 * Havas Meaningful Brands™ & Village One-P&L structured brief linter.
 *
 * Reads an account JSON (pillars, claims[] with evidence_ids[], disciplines[],
 * converged_pillars{}, separate_pnl_targets). Automatically caps Collective
 * at 5.0 when green/purpose claims lack >=2 verified evidence IDs.
 *
 * from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
 */
import fs from "node:fs";

function fold(s = "") {
  return String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/ı/g, "i").replace(/ğ/g, "g").replace(/ş/g, "s").replace(/ç/g, "c");
}

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  if (argvEq(process.argv[i], "--brief")) args.brief = process.argv[++i];
}
function argvEq(a, b) { return a === b; }

if (!args.brief || !fs.existsSync(args.brief)) {
  console.error(JSON.stringify({ status: "ERROR", message: "Provide --brief <path/to/account.json>" }));
  process.exit(1);
}

const data = JSON.parse(fs.readFileSync(args.brief, "utf8"));
const p = data.pillars || {};
const functional = Math.max(0, Math.min(10, Number(p.functional ?? 0)));
const personal = Math.max(0, Math.min(10, Number(p.personal ?? 0)));
const collectiveRaw = Math.max(0, Math.min(10, Number(p.collective ?? 0)));
const adaptability = Math.max(0, Math.min(10, Number(p.adaptability ?? 0)));

const gwTerms = ["eco-friendly", "100% green", "carbon neutral", "saving the planet", "net zero", "planet positive", "zero impact", "doga dostu", "karbon notr", "surdurulebilir gelecek"];
const evidenceSet = new Set((data.evidence || []).map((e) => e.id));
const unbackedPurposeClaims = [];

for (const cl of data.claims || []) {
  const txt = fold(cl.text || "");
  const isGreen = gwTerms.some((t) => txt.includes(t));
  const validRefs = (cl.evidence_ids || []).filter((id) => evidenceSet.has(id));
  if (isGreen && validRefs.length < 2) {
    unbackedPurposeClaims.push({ id: cl.id || "claim", text: cl.text, valid_evidence_count: validRefs.length });
  }
}

const purposeWashingRisk = unbackedPurposeClaims.length > 0;
const collectiveEff = purposeWashingRisk ? Math.min(collectiveRaw, 5.0) : collectiveRaw;
const score = Number(((functional * 0.30 + personal * 0.25 + collectiveEff * 0.25 + adaptability * 0.20) * 10).toFixed(1));

const requiredCv = ["Intelligence", "Design", "Activate", "Measurement"];
const activeCv = Object.entries(data.converged_pillars || {}).filter(([, v]) => Boolean(v && String(v).trim())).map(([k]) => k);
const missingCv = requiredCv.filter((k) => !activeCv.includes(k));
const disciplines = [...new Set((data.disciplines || []).map((d) => String(d).trim()).filter(Boolean))];
const siloConflict = Boolean(data.separate_pnl_targets);

const errors = [];
if (purposeWashingRisk) errors.push(`PURPOSE-WASHING CAP: ${unbackedPurposeClaims.length} environmental/purpose claim(s) lack >=2 valid evidence IDs; Collective capped ${collectiveRaw} -> ${collectiveEff}.`);
if (score < 65) errors.push(`Meaningful Score ${score}/100 is below 65 threshold (78% apathy risk).`);
if (disciplines.length < 3) errors.push(`Only ${disciplines.length} Village discipline(s) active; target >=3.`);
if (missingCv.length) errors.push(`Missing Converged.AI pillar(s): ${missingCv.join(", ")}.`);
if (siloConflict) errors.push("Separate discipline P&L targets create silo conflict.");

const passed = !purposeWashingRisk && score >= 65 && disciplines.length >= 3 && !missingCv.length && !siloConflict;
const report = {
  status: passed ? "PASS" : "FAIL",
  gate: passed ? "VILLAGE_MEANINGFUL_READY" : "REWORK_REQUIRED",
  brand: data.brand || "unnamed",
  meaningful_score: score,
  pillars: { functional, personal, collective_raw: collectiveRaw, collective_effective: collectiveEff, adaptability },
  purpose_washing_risk: purposeWashingRisk,
  unbacked_purpose_claims: unbackedPurposeClaims,
  disciplines_active: disciplines,
  converged_missing: missingCv,
  separate_pnl_targets: siloConflict,
  errors,
};

console.log(JSON.stringify(report, null, 2));
process.exit(passed ? 0 : 2);
