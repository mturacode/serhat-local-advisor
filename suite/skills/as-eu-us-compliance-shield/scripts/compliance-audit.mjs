#!/usr/bin/env node
/**
 * Cross-border advertising compliance auditor (EU AI Act Art. 50, US FTC/BIPA,
 * UK ASA CAP/BCAP, GDPR/CCPA & TR 6502).
 *
 * Reads a structured campaign JSON file (per-asset flags, markets, turnover,
 * consent records, copy text) and emits severity-graded findings (S1-S4).
 * Exits 2 when any S4/BLOCKER finding exists.
 *
 * from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
 */
import fs from "node:fs";

function fold(s = "") {
  return String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/ı/g, "i").replace(/ğ/g, "g").replace(/ş/g, "s").replace(/ç/g, "c");
}

function parseArgs(argv) {
  const out = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === "--campaign") out.campaign = argv[++i];
    else if (argv[i] === "--write") out.write = argv[++i];
  }
  return out;
}

const args = parseArgs(process.argv);
if (!args.campaign || !fs.existsSync(args.campaign)) {
  console.error(JSON.stringify({ status: "ERROR", message: "Provide --campaign <path/to/campaign.json>" }));
  process.exit(1);
}

const data = JSON.parse(fs.readFileSync(args.campaign, "utf8"));
const markets = (data.markets || []).map((m) => String(m).toUpperCase());
const turnover = Number(data.annual_turnover_eur || 0);
const euMax = markets.includes("EU") ? Math.max(15_000_000, Math.round(turnover * 0.03)) : 0;
const gdprMax = (markets.includes("EU") || markets.includes("UK")) ? Math.max(20_000_000, Math.round(turnover * 0.04)) : 0;

const superlatives = ["#1", "number one", "best in europe", "guaranteed", "100% safe", "avrupanin 1 numarali", "en iyi", "en ucuz", "kesin sonuc"];
const greenClaims = ["carbon neutral", "100% green", "eco-friendly", "zero emissions", "net zero", "karbon notr", "doga dostu"];

const findings = [];
let idx = 1;
const add = (severity, jurisdiction, assetId, issue, exposure, fix) => {
  findings.push({ id: `COMP-${String(idx++).padStart(2, "0")}`, severity, jurisdiction, asset_id: assetId, issue, exposure, fix });
};

for (const asset of data.assets || []) {
  const id = asset.id || "unnamed-asset";
  const copy = fold(asset.copy_text || "");
  const evidenceCount = Array.isArray(asset.evidence_ids) ? asset.evidence_ids.length : 0;

  if (asset.uses_ai && markets.includes("EU") && (!asset.ai_disclosed || !asset.c2pa_watermark)) {
    add(4, "EU AI Act Art. 50", id,
      "AI-generated/altered media targeting EU missing visible disclosure or C2PA machine-readable watermark.",
      `Up to EUR ${euMax.toLocaleString("en-US")} (EUR 15M or 3% global turnover).`,
      "Embed C2PA provenance metadata and display clear first-exposure AI disclosure.");
  }
  if (asset.uses_ai && markets.includes("US") && !asset.ai_disclosed) {
    add(4, "US FTC Section 5 / Endorsement Guides", id,
      "Synthetic avatar, voice-over, or AI endorsement lacks clear and conspicuous disclosure.",
      "FTC injunction, civil penalties & restitution.",
      "Place plain-language AI disclosure adjacent to the endorsement.");
  }
  if (asset.uses_voice_or_face_clone && markets.includes("US") && !asset.biometric_release_signed) {
    add(4, "US Biometric Privacy (IL BIPA)", id,
      "Voice or likeness clone without signed written biometric release & retention schedule.",
      "Statutory damages per violation + class-action risk.",
      "Archive signed talent biometric release with territory, term & deletion deadline.");
  }
  if (asset.uses_client_data_for_training && !asset.training_consent_verified) {
    add(4, "GDPR / CCPA", id,
      "Client or personal data used for AI model training without verified consent / zero-retention opt-out.",
      `Up to EUR ${gdprMax.toLocaleString("en-US")} (GDPR 4% global turnover).`,
      "Switch to zero-training enterprise endpoint or obtain explicit documented opt-in.");
  }
  if (asset.uses_ai && markets.includes("UK") && !asset.human_reviewed) {
    add(3, "UK ASA CAP/BCAP", id,
      "Synthetic product visual lacks documented human misleadingness review.",
      "ASA ad ban & public ruling.",
      "Record named human sign-off verifying visual accuracy against real product.");
  }
  const supHits = superlatives.filter((s) => copy.includes(s));
  if (supHits.length && evidenceCount === 0) {
    add(3, "Substantiation (EU/UK/US/TR)", id,
      `Unsubstantiated superlative claim(s): ${supHits.join(", ")}.`,
      "Competitor challenge, FTC demand, ASA ban, or TR 6502 fine.",
      "Link dated independent proof in evidence_ids or rewrite as defensible phrasing.");
  }
  const gwHits = greenClaims.filter((g) => copy.includes(g));
  if (gwHits.length && (markets.includes("EU") || markets.includes("UK")) && evidenceCount < 2) {
    add(3, "EU Empowering Consumers / UK Green Claims", id,
      `Generic green claim(s) (${gwHits.join(", ")}) backed by fewer than 2 proofs.`,
      "Mandatory ad withdrawal & greenwashing enforcement.",
      "State lifecycle scope, baseline year, reduction % and third-party verifier.");
  }
}

const blockers = findings.filter((f) => f.severity === 4);
const report = {
  status: blockers.length ? "FAIL" : "PASS",
  gate: blockers.length ? "COMPLIANCE_BLOCKED" : "CROSS_BORDER_CLEARED",
  campaign: data.name || "unnamed",
  markets,
  assets_checked: (data.assets || []).length,
  blocker_count: blockers.length,
  warning_count: findings.length - blockers.length,
  max_eu_ai_act_exposure_eur: euMax,
  max_gdpr_exposure_eur: gdprMax,
  findings,
};

if (args.write) fs.writeFileSync(args.write, JSON.stringify(report, null, 2) + "\n", "utf8");
console.log(JSON.stringify(report, null, 2));
process.exit(blockers.length ? 2 : 0);
