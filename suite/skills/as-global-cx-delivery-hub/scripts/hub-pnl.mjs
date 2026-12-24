#!/usr/bin/env node
/**
 * HAVAS CX Global Delivery Hub — multi-role near-shore P&L & FX stress simulator.
 *
 * Reads a structured pod roster JSON (individual roles, FTEs, bill rates,
 * loaded costs, utilization & onshore benchmarks) and outputs exact blended
 * rate, role-level margins, break-even utilization, annual client savings vs
 * onshore, and +0/+15/+25/+40% TRY inflation/FX shocks.
 *
 * from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
 */
import fs from "node:fs";

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  if (process.argv[i] === "--pod") args.pod = process.argv[++i];
}
if (!args.pod || !fs.existsSync(args.pod)) {
  console.error(JSON.stringify({ status: "ERROR", message: "Provide --pod <path/to/pod.json>" }));
  process.exit(1);
}

const pod = JSON.parse(fs.readFileSync(args.pod, "utf8"));
const roles = pod.roles || [];
if (!roles.length) {
  console.error(JSON.stringify({ status: "ERROR", message: "Pod JSON must include non-empty 'roles' array." }));
  process.exit(1);
}

const defaultOnshore = { EU: 145, UK: 155, US: 165, GLOBAL: 150 };
const region = String(pod.region || "EU").toUpperCase();
const hoursPerFte = Number(pod.annual_billable_hours_per_fte || 1600);
const utilPct = Number(pod.utilization_pct ?? 76);
const overlapHours = Number(pod.overlap_hours ?? 5);

let totalFte = 0, weightedBill = 0, weightedCost = 0, weightedOnshore = 0;
const roleBreakdown = roles.map((r) => {
  const fte = Number(r.fte || 0);
  const bill = Number(r.bill_rate_eur || 0);
  const cost = Number(r.cost_eur || 0);
  const onshore = Number(r.onshore_rate_eur || defaultOnshore[region] || 145);
  const marginPct = bill > 0 ? Number((((bill - cost) / bill) * 100).toFixed(1)) : 0;
  totalFte += fte;
  weightedBill += fte * bill;
  weightedCost += fte * cost;
  weightedOnshore += fte * onshore;
  return { role: r.role, fte, bill_rate_eur: bill, cost_eur: cost, onshore_rate_eur: onshore, gross_margin_pct: marginPct };
});

const blendedBill = totalFte ? Number((weightedBill / totalFte).toFixed(2)) : 0;
const blendedCost = totalFte ? Number((weightedCost / totalFte).toFixed(2)) : 0;
const blendedOnshore = totalFte ? Number((weightedOnshore / totalFte).toFixed(2)) : 0;
const grossMarginPct = blendedBill > 0 ? Number((((blendedBill - blendedCost) / blendedBill) * 100).toFixed(1)) : 0;
const annualRevenue = Math.round(weightedBill * hoursPerFte * (utilPct / 100));
const annualCost = Math.round(weightedCost * hoursPerFte);
const annualGp = annualRevenue - annualCost;
const clientSavings = Math.round((weightedOnshore - weightedBill) * hoursPerFte * (utilPct / 100));
const breakEvenUtil = blendedBill > 0 ? Number(((blendedCost / blendedBill) * 100).toFixed(1)) : 100;

const fxStress = [0, 15, 25, 40].map((shock) => {
  const sc = blendedCost * (1 + shock / 100);
  const sm = blendedBill > 0 ? Number((((blendedBill - sc) / blendedBill) * 100).toFixed(1)) : 0;
  return { cost_shock_pct: `+${shock}%`, stressed_cost_eur: Number(sc.toFixed(2)), gross_margin_pct: sm, healthy: sm >= 35 };
});

const flags = [];
if (grossMarginPct < 35) flags.push(`Blended gross margin ${grossMarginPct}% is below 35% global delivery floor.`);
if (overlapHours < 3) flags.push(`Live timezone overlap (${overlapHours}h) is below 3h minimum.`);
if (utilPct < 70) flags.push(`Utilization (${utilPct}%) trails 75% benchmark.`);
if (utilPct > 88) flags.push(`Utilization (${utilPct}%) signals burnout/attrition risk.`);
if (fxStress[2].gross_margin_pct < 35) flags.push("At +25% local wage/FX shock, margin drops below 35% — require quarterly FX indexation.");
roleBreakdown.filter((r) => r.gross_margin_pct < 25).forEach((r) => {
  flags.push(`Role '${r.role}' gross margin (${r.gross_margin_pct}%) is critically low (<25%).`);
});

const report = {
  status: flags.length ? "WARN" : "PASS",
  gate: flags.length ? "HUB_REVIEW_REQUIRED" : "HUB_MARGIN_HEALTHY",
  client: pod.client || "unnamed",
  region,
  total_fte: totalFte,
  blended_bill_rate_eur: blendedBill,
  blended_cost_eur: blendedCost,
  blended_onshore_eur: blendedOnshore,
  gross_margin_pct: grossMarginPct,
  break_even_utilization_pct: breakEvenUtil,
  annual_revenue_eur: annualRevenue,
  annual_cost_eur: annualCost,
  annual_gross_profit_eur: annualGp,
  client_annual_savings_vs_onshore_eur: clientSavings,
  roles: roleBreakdown,
  fx_wage_stress_test: fxStress,
  flags,
};

console.log(JSON.stringify(report, null, 2));
process.exit(grossMarginPct < 35 ? 2 : 0);
