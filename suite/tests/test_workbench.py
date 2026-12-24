"""Tests for workbench.py: every command family, error paths, and v2.1 contract compatibility."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import workbench  # noqa: E402


def run_wb(state_dir, *args, project_cwd=None, env=None):
    """Run the CLI in-process; return (parsed_json_or_none, exit_code)."""
    argv = ["--state-dir", str(state_dir), *args]
    old_cwd = os.getcwd()
    if project_cwd:
        os.chdir(project_cwd)
    run_env = dict(os.environ)
    if env:
        run_env.update(env)
    try:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "workbench.py"), *argv],
            capture_output=True, text=True, timeout=60, env=run_env,
        )
    finally:
        os.chdir(old_cwd)
    out = proc.stdout if proc.stdout.strip() else proc.stderr
    try:
        return json.loads(out), proc.returncode
    except json.JSONDecodeError:
        return None, proc.returncode


class WorkbenchTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.state = Path(self.tmp.name) / "st"
        self.state.mkdir(parents=True)
        self.addCleanup(self.tmp.cleanup)

    def ok(self, *args, **kw):
        data, code = run_wb(self.state, *args, **kw)
        self.assertEqual(code, 0, f"expected OK for {args}: {data}")
        return data

    def nonzero(self, *args, **kw):
        data, code = run_wb(self.state, *args, **kw)
        self.assertNotEqual(code, 0, f"expected failure for {args}: {data}")
        return data

    def err(self, *args, **kw):
        data, code = run_wb(self.state, *args, **kw)
        self.assertEqual(code, 1, f"expected structured error for {args}: {data}")
        return data


class TestVersionAndContract(WorkbenchTestCase):
    def test_version_is_current(self):
        self.assertEqual(workbench.VERSION, "5.9.0")

    def test_v21_subcommands_still_exist(self):
        """Every v2.1 subcommand must keep working with the same name (backward compatibility)."""
        v21_commands = {
            "advise-intake", "decision-score", "scope-read", "scope-scan", "debug-hypothesis",
            "research-init", "research-log-query", "research-add-source", "research-add-claim",
            "research-add-gap", "research-status", "fetch-url", "audit-report",
            "verify-delivery", "handoff-pack", "research-score", "research-gaps",
            "research-resolve", "research-pack", "wide-table", "adr-new", "adr-check",
            "debug-report", "handoff-check", "artifact-list", "artifact-new", "selfcheck",
        }
        sub = self._subparser_choices()
        missing = v21_commands - set(sub.keys())
        self.assertFalse(missing, f"v2.1 commands missing: {missing}")

    def test_v30_additions_exist(self):
        sub = self._subparser_choices()
        for cmd in ("doctor", "spec-new", "spec-criterion", "spec-task", "spec-check",
                    "review-init", "review-finding", "review-report",
                    "kb-add", "kb-search", "kb-export"):
            self.assertIn(cmd, sub, f"missing v3.0 command {cmd}")

    @staticmethod
    def _subparser_choices():
        parser = workbench.build_parser()
        sub_actions = [a for a in parser._actions if hasattr(a, "choices") and isinstance(a.choices, dict)]
        assert sub_actions, "no subparsers found"
        return sub_actions[0].choices


class TestAdviseIntake(WorkbenchTestCase):
    def test_records_intake(self):
        data = self.ok("advise-intake", "--question", "Should we split the service?",
                       "--constraint", "no budget", "--non-goal", "no rewrite", "--mode", "architecture")
        self.assertEqual(data["status"], "OK")
        self.assertEqual(data["intake"]["constraints"], ["no budget"])
        self.assertTrue((self.state / "advisory_intake.json").exists())

    def test_empty_question_rejected(self):
        self.err("advise-intake", "--question", "   ")

    def test_suggested_next_consult_for_consult_mode(self):
        data = self.ok("advise-intake", "--question", "Which CMS?", "--mode", "consult")
        skills = [f["skill"] for f in data["suggested_next"]]
        self.assertIn("as-local-advisor consult mode", skills)
        self.assertEqual(skills[-1], "advise-check")

    def test_suggested_next_consult_for_r3(self):
        data = self.ok("advise-intake", "--question", "Migrate the DB?", "--reversibility", "R3")
        skills = [f["skill"] for f in data["suggested_next"]]
        self.assertIn("as-local-advisor consult mode", skills)

    def test_suggested_next_decision_review_for_tradeoff(self):
        data = self.ok("advise-intake", "--question", "Postgres or Redis?", "--mode", "tradeoff")
        skills = [f["skill"] for f in data["suggested_next"]]
        self.assertIn("as-decision-review", skills)
        self.assertNotIn("as-local-advisor consult mode", skills)

    def test_suggested_next_plain_advice_has_only_check(self):
        data = self.ok("advise-intake", "--question", "How do I name this function?")
        skills = [f["skill"] for f in data["suggested_next"]]
        self.assertEqual(skills, ["advise-check"])


class TestAdviseCheck(WorkbenchTestCase):
    def _draft(self, name, text):
        p = Path(self.tmp.name) / name
        p.write_text(text, encoding="utf-8")
        return str(p)

    GOOD_HYPOTHESIS = """# Verdict

**Partly right** — the permission error is real, but the cause is the pm2 user, not sudo itself.

## Deciding evidence

```bash
ls -la .next | head -3
pm2 info <app> | grep 'exec cwd'
```

## Checks

- `stat -c %U .next` — root means the build ran as root.
- `pm2 logs --lines 20` — look for EACCES after deploy.

## Fix

Rebuild as the deploy user; add a CI check that fails on root-owned artifacts.

## What the theory missed

The same root-owned cache breaks `npm run build` for the next developer.

## Verified / unverified

Verified: the error text and the pm2 command output the user pasted.
Unverified: whether CI runs as root in staging.

Confidence: Medium — the mechanism is confirmed by the commands above; the CI part is assumed.
"""

    def test_good_hypothesis_draft_passes(self):
        draft = self._draft("a.md", self.GOOD_HYPOTHESIS)
        data = self.ok("advise-check", "--draft", draft, "--mode", "hypothesis")
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["blocking_count"], 0)

    def test_missing_confidence_is_blocking(self):
        draft = self._draft("a.md", self.GOOD_HYPOTHESIS.replace("Confidence: Medium — the mechanism is confirmed by the commands above; the CI part is assumed.\n", ""))
        data, code = run_wb(self.state, "advise-check", "--draft", draft, "--mode", "hypothesis")
        self.assertEqual(code, 2)
        self.assertEqual(data["status"], "FAIL")
        kinds = {i["type"] for i in data["issues"]}
        self.assertIn("MISSING_CONFIDENCE", kinds)

    def test_missing_verdict_fails_in_hypothesis_mode(self):
        draft = self._draft("a.md", "# Analysis\n\nThe error probably comes from permissions.\n\nConfidence: Low — guessing.\n")
        data, code = run_wb(self.state, "advise-check", "--draft", draft, "--mode", "hypothesis")
        self.assertEqual(code, 2)
        kinds = {i["type"] for i in data["issues"]}
        self.assertIn("MISSING_VERDICT", kinds)
        self.assertIn("NO_COMMAND_EVIDENCE", kinds)
        self.assertIn("MISSING_VERIFIED_NOTE", kinds)

    def test_mode_defaults_to_intake(self):
        self.ok("advise-intake", "--question", "Is my theory right?", "--mode", "hypothesis")
        draft = self._draft("a.md", "# Analysis\n\nThe error probably comes from permissions.\n\nConfidence: Low — guessing.\n")
        data, code = run_wb(self.state, "advise-check", "--draft", draft)
        self.assertEqual(data["mode"], "hypothesis")
        self.assertEqual(code, 2)

    def test_general_mode_needs_recommendation_and_confidence(self):
        draft = self._draft("a.md", "# Notes\n\nSome background on the problem.\n\nConfidence: High — verified.\n")
        data, code = run_wb(self.state, "advise-check", "--draft", draft, "--mode", "general")
        self.assertEqual(code, 0)  # recommendation missing is a warning, not blocking
        kinds = {i["type"] for i in data["issues"]}
        self.assertIn("MISSING_RECOMMENDATION", kinds)
        data2, code2 = run_wb(self.state, "advise-check", "--draft", draft, "--mode", "general", "--strict")
        self.assertEqual(code2, 2)

    def test_overclaim_and_generic_anchor_warn(self):
        draft = self._draft("a.md", "# Answer\n\nThis will definitely fix it — see [source](https://example.com/x).\n\nRecommendation: restart the service.\n\nConfidence: High — docs confirm.\n")
        data = self.ok("advise-check", "--draft", draft, "--mode", "general")
        kinds = {i["type"] for i in data["issues"]}
        self.assertIn("OVERCLAIM_LANGUAGE", kinds)
        self.assertIn("GENERIC_OR_RAW_ANCHOR", kinds)

    def test_question_heavy_warns(self):
        qs = "\n".join(f"- Question {i}?" for i in range(4))
        draft = self._draft("a.md", f"# Answer\n\nRecommendation: do the thing.\n\n{qs}\n\nConfidence: Medium — partial.\n")
        data = self.ok("advise-check", "--draft", draft, "--mode", "general")
        kinds = {i["type"] for i in data["issues"]}
        self.assertIn("QUESTION_HEAVY", kinds)

    def test_missing_draft_file_errors(self):
        self.err("advise-check", "--draft", "/nonexistent/draft.md")


class TestAdviseRunCheck(WorkbenchTestCase):
    def test_allowed_command_runs_and_logs(self):
        data = self.ok("advise-run-check", "--command", "uname -s")
        self.assertEqual(data["status"], "OK")
        self.assertIn("Darwin", data["stdout"] + data["stderr"])
        log = json.loads((self.state / "advisory_checks.json").read_text())
        self.assertEqual(len(log["checks"]), 1)
        self.assertEqual(log["checks"][0]["command"], "uname -s")

    def test_pipe_is_rejected(self):
        self.err("advise-run-check", "--command", "ls -la | head -3")

    def test_non_whitelisted_exe_rejected(self):
        for cmd in ("rm -rf /tmp/x", "bash -c 'id'", "curl https://example.com", "echo hi"):
            err = self.err("advise-run-check", "--command", cmd)
            self.assertEqual(err["error_code"], "CHECK_NOT_ALLOWED")

    def test_find_delete_rejected(self):
        err = self.err("advise-run-check", "--command", "find . -name '*.tmp' -delete")
        self.assertEqual(err["error_code"], "CHECK_NOT_ALLOWED")

    def test_pm2_write_subcommand_rejected(self):
        err = self.err("advise-run-check", "--command", "pm2 delete all")
        self.assertEqual(err["error_code"], "CHECK_NOT_ALLOWED")

    def test_curl_localhost_allowed_remote_rejected(self):
        err = self.err("advise-run-check", "--command", "curl http://192.168.1.1:3000/health")
        self.assertEqual(err["error_code"], "CHECK_NOT_ALLOWED")
        data = self.ok("advise-run-check", "--command", "curl -s --max-time 2 http://127.0.0.1:1/", "--timeout", "5")
        self.assertIn(data["exit_code"], (0, 1, 7, 124))  # connection refused is a valid observation

    def test_bad_cwd_errors(self):
        self.err("advise-run-check", "--command", "ls", "--cwd", "/nonexistent-dir-xyz")


class TestHypothesisRecall(WorkbenchTestCase):
    def test_intake_recalls_tagged_hypotheses(self):
        self.ok("kb-add", "--question", "Hypothesis: pm2 permission denied comes from root-owned .next",
                "--answer", "Verdict was partly right: the dir was root-owned but pm2 user was the real cause.",
                "--assumed", "--tag", "hypothesis")
        self.ok("kb-add", "--question", "What is the billing tax order?",
                "--answer", "Tax applies per line before rounding; see export spec.",
                "--source-url", "https://example.com/spec", "--tag", "billing")
        data = self.ok("advise-intake", "--question", "pm2 deploy fails with permission denied on .next again",
                       "--mode", "hypothesis")
        recalled = data["recalled_hypotheses"]
        self.assertEqual(len(recalled), 1)
        self.assertEqual(recalled[0]["id"], "K1")
        self.assertIn("pm2", recalled[0]["question"])

    def test_intake_without_kb_returns_empty_recall(self):
        data = self.ok("advise-intake", "--question", "Anything at all here?")
        self.assertEqual(data["recalled_hypotheses"], [])

    def test_hypothesis_mode_suggests_run_check(self):
        data = self.ok("advise-intake", "--question", "Is my pm2 theory right?", "--mode", "hypothesis")
        skills = [f["skill"] for f in data["suggested_next"]]
        self.assertIn("advise-run-check", skills)
        self.assertLess(skills.index("advise-run-check"), skills.index("advise-check"))


class TestDecisionScore(WorkbenchTestCase):
    def spec(self):
        p = Path(self.tmp.name) / "decision.json"
        p.write_text(json.dumps({
            "criteria": [{"id": "ops", "weight": 3, "min_score": 4}, {"id": "speed", "weight": 1}],
            "options": [
                {"name": "A", "scores": {"ops": 7, "speed": 5}},
                {"name": "B", "scores": {"ops": 3, "speed": 9}},  # disqualified by min_score
            ],
        }), encoding="utf-8")
        return p

    def test_scoring_and_disqualification(self):
        out = Path(self.tmp.name) / "res.json"
        data = self.ok("decision-score", "--spec-file", str(self.spec()), "--output", str(out))
        self.assertEqual(data["recommended_option"], "A")
        ranked = {o["name"]: o for o in data["ranked_options"]}
        self.assertTrue(ranked["B"]["disqualified"])
        self.assertIn("sensitivity", data)
        self.assertTrue(out.exists())

    def test_unknown_scores_flagged_in_sensitivity(self):
        p = Path(self.tmp.name) / "d2.json"
        p.write_text(json.dumps({
            "criteria": [{"id": "x", "weight": 1}],
            "options": [{"name": "A", "scores": {"x": 7}}, {"name": "B", "scores": {}}],
        }), encoding="utf-8")
        data = self.ok("decision-score", "--spec-file", str(p))
        self.assertTrue(any("unknown" in w.lower() for w in data["sensitivity"]["warnings"]))

    def test_invalid_spec_rejected(self):
        p = Path(self.tmp.name) / "bad.json"
        p.write_text("{}", encoding="utf-8")
        self.err("decision-score", "--spec-file", str(p))


class TestScope(WorkbenchTestCase):
    def setUp(self):
        super().setUp()
        self.proj = Path(self.tmp.name) / "proj"
        (self.proj / "pkg").mkdir(parents=True)
        (self.proj / "pkg" / "code.py").write_text("x = 1\ny = 2\n", encoding="utf-8")
        (self.proj / ".env").write_text("SECRET=1\n", encoding="utf-8")

    def test_scope_read_numbered_lines(self):
        data = self.ok("scope-read", "--project-root", str(self.proj), "--file", "pkg/code.py")
        self.assertIn("1: x = 1", data["content"])
        self.assertEqual(data["total_lines"], 2)

    def test_scope_violation_blocked(self):
        self.err("scope-read", "--project-root", str(self.proj), "--file", "../outside.txt")

    def test_secret_file_blocked(self):
        self.err("scope-read", "--project-root", str(self.proj), "--file", ".env")

    def test_scope_scan_cap(self):
        for i in range(5):
            (self.proj / "pkg" / f"f{i}.py").write_text("pass\n", encoding="utf-8")
        data = self.ok("scope-scan", "--project-root", str(self.proj), "--subpath", "pkg",
                       "--pattern", "x = 1", "--max-files", "3")
        self.assertLessEqual(data["scanned_files"], 3)


class TestDebug(WorkbenchTestCase):
    def test_case_then_two_strikes(self):
        self.ok("debug-hypothesis", "--symptom", "total mismatch",
                "--target-file", "a.py", "--repro", "pytest -q")
        self.ok("debug-hypothesis", "--id", "H1", "--status", "PENDING",
                "--statement", "rounding order wrong", "--prediction", "value is 10.05",
                "--test-command", "true")
        self.ok("debug-hypothesis", "--id", "H1", "--status", "FALSIFIED", "--evidence", "no")
        data = self.ok("debug-hypothesis", "--id", "H2", "--status", "PENDING",
                       "--statement", "tax applied late", "--prediction", "value differs",
                       "--test-command", "true")
        self.assertFalse(data["circuit_breaker_tripped"])
        self.ok("debug-hypothesis", "--id", "H2", "--status", "FALSIFIED", "--evidence", "no")
        err = self.err("debug-hypothesis", "--id", "H3", "--status", "PENDING",
                       "--statement", "third guess", "--prediction", "x", "--test-command", "true")
        self.assertEqual(err["error_code"], "CIRCUIT_BREAKER_TRIPPED")

    def test_debug_report_renders(self):
        self.ok("debug-hypothesis", "--symptom", "s", "--target-file", "a.py")
        self.ok("debug-hypothesis", "--id", "H1", "--status", "CONFIRMED",
                "--statement", "root cause", "--prediction", "p", "--test-command", "c",
                "--evidence", "e")
        data = self.ok("debug-report", "--fix", "the fix")
        self.assertTrue(data["root_cause_confirmed"])
        self.assertTrue(Path(data["report"]).exists())

    def test_new_hypothesis_requires_statement(self):
        self.ok("debug-hypothesis", "--symptom", "s", "--target-file", "a.py")
        err = self.err("debug-hypothesis", "--id", "H9", "--status", "PENDING")
        self.assertEqual(err["error_code"], "STATEMENT_REQUIRED")


class TestResearchLedger(WorkbenchTestCase):
    def register_source(self, sid="S1", text="Alpha supports one read-write process or many read-only processes."):
        page = Path(self.tmp.name) / f"{sid}.txt"
        page.write_text(text, encoding="utf-8")
        return self.ok("research-add-source", "--source-id", sid,
                       "--url", f"https://example.com/{sid}",
                       "--title", f"Doc {sid}", "--tier", "PRIMARY",
                       "--published-date", "2026", "--content-file", str(page))

    def test_init_and_budget(self):
        self.ok("research-init", "--topic", "T", "--sub-question", "Q one", "--max-queries", "2")
        self.ok("research-log-query", "--query", "first query")
        self.ok("research-log-query", "--query", "second query")
        err = self.err("research-log-query", "--query", "third query")
        self.assertEqual(err["error_code"], "QUERY_BUDGET_EXHAUSTED")

    def test_duplicate_query_rejected(self):
        self.ok("research-init", "--topic", "T", "--max-queries", "5")
        self.ok("research-log-query", "--query", "same query")
        err = self.err("research-log-query", "--query", "same   query")
        self.assertEqual(err["error_code"], "DUPLICATE_QUERY")

    def test_source_requires_content(self):
        self.err("research-add-source", "--url", "https://x.com", "--title", "t")

    def _src_args(self, sid, via, tier):
        page = Path(self.tmp.name) / f"{sid}.txt"
        page.write_text("Alpha supports one read-write process or many read-only processes.", encoding="utf-8")
        return ["research-add-source", "--source-id", sid, "--url", f"https://example.com/{sid}",
                "--title", f"Doc {sid}", "--tier", tier, "--content-file", str(page), "--via", via]

    def test_advise_intake_accepts_consult_mode(self):
        out = self.ok("advise-intake", "--question", "Which CMS hosting model?", "--mode", "consult")
        self.assertEqual(out["intake"]["mode"], "consult")

    def test_advise_intake_accepts_hypothesis_mode(self):
        out = self.ok("advise-intake", "--question", "Is my theory right?", "--mode", "hypothesis")
        self.assertEqual(out["intake"]["mode"], "hypothesis")

    def test_via_search_result_is_refused(self):
        self.ok("research-init", "--topic", "T", "--sub-question", "Q one")
        for via in ("host-search", "tinyfish-search", "firecrawl-search"):
            err = self.err(*self._src_args("S1", via, "SECONDARY"))
            self.assertEqual(err["error_code"], "SNIPPET_ONLY_VIA", via)

    def test_via_synthesis_cannot_be_primary(self):
        self.ok("research-init", "--topic", "T", "--sub-question", "Q one")
        for via in ("tinyfish-deep-research", "firecrawl-agent"):
            err = self.err(*self._src_args("S1", via, "PRIMARY"))
            self.assertEqual(err["error_code"], "SYNTHESIZED_NOT_PRIMARY", via)
        self.ok(*self._src_args("S1", "tinyfish-deep-research", "SECONDARY"))

    def test_via_is_recorded_and_defaults_to_unspecified(self):
        self.ok("research-init", "--topic", "T", "--sub-question", "Q one")
        self.ok(*self._src_args("S1", "firecrawl-scrape", "PRIMARY"))
        self.register_source("S2")
        ledger = json.loads((self.state / "research_ledger.json").read_text(encoding="utf-8"))
        self.assertEqual(ledger["sources"]["S1"]["via"], "firecrawl-scrape")
        self.assertEqual(ledger["sources"]["S2"]["via"], "unspecified")

    def test_claim_quote_verification(self):
        self.ok("research-init", "--topic", "T", "--sub-question", "sq")
        self.register_source()
        data = self.ok("research-add-claim", "--sub-question-id", "Q1",
                       "--statement", "Alpha has 1 RW process",
                       "--source-id", "S1",
                       "--quote", "one read-write process or many read-only processes")
        self.assertTrue(data["quote_verified_in_excerpt"])
        err = self.err("research-add-claim", "--sub-question-id", "Q1",
                       "--statement", "Fabricated", "--source-id", "S1",
                       "--quote", "this sentence is not in the page at all")
        self.assertEqual(err["error_code"], "QUOTE_NOT_IN_SOURCE")
        forced = self.ok("research-add-claim", "--sub-question-id", "Q1",
                         "--statement", "Provisional claim", "--source-id", "S1",
                         "--quote", "not in the page either", "--allow-unverified-quote")
        self.assertEqual(forced["claim"]["confidence"], "LOW")
        self.assertEqual(forced["claim"]["status"], "PROVISIONAL")

    def test_unknown_source_rejected(self):
        self.ok("research-init", "--topic", "T")
        err = self.err("research-add-claim", "--statement", "s", "--source-id", "S99",
                       "--quote", "0123456789")
        self.assertEqual(err["error_code"], "UNKNOWN_SOURCE_ID")

    def test_contradiction_detection_and_resolution(self):
        self.ok("research-init", "--topic", "T", "--sub-question", "sq")
        self.register_source("S1", "Alpha value is 1000 USD per month for the pro plan.")
        self.register_source("S2", "Alpha value is 1,000 usd monthly, per the 2026 price list.")
        self.register_source("S3", "Alpha value is 2000 USD per month.")
        self.ok("research-add-claim", "--entity", "Alpha", "--field", "price",
                "--statement", "1000", "--value", "1000 USD", "--source-id", "S1",
                "--quote", "value is 1000 USD per month")
        self.ok("research-add-claim", "--entity", "Alpha", "--field", "price",
                "--statement", "1000 (formatted)", "--value", "1,000 usd", "--source-id", "S2",
                "--quote", "value is 1,000 usd monthly")
        data = self.ok("research-status")
        # Normalized equal values are NOT a contradiction...
        self.assertEqual(len(data["contradictions"]), 0)
        self.ok("research-add-claim", "--entity", "Alpha", "--field", "price",
                "--statement", "2000", "--value", "2000 USD", "--source-id", "S3",
                "--quote", "value is 2000 USD per month")
        data = self.ok("research-status")
        self.assertEqual(len(data["contradictions"]), 1)
        resolved = self.ok("research-resolve", "--entity", "Alpha", "--field", "price",
                           "--winner-claim", "C1",
                           "--reason", "S1 is the current official price list")
        self.assertEqual(resolved["superseded_claims"], ["C3"])
        data = self.ok("research-status")
        self.assertEqual(len(data["contradictions"]), 0)

    def test_gaps_and_coverage(self):
        self.ok("research-init", "--topic", "T", "--sub-question", "unanswered question")
        self.ok("research-add-gap", "--sub-question-id", "Q1",
                "--description", "nothing found", "--query-tried", "q1", "--reason", "NO_PUBLIC_SOURCE")
        data = self.ok("research-gaps")
        self.assertEqual(data["coverage"][0]["coverage"], "GAP_RECORDED")

    def test_research_pack_writes_markdown(self):
        self.ok("research-init", "--topic", "Pack topic", "--sub-question", "sq")
        self.register_source()
        self.ok("research-add-claim", "--sub-question-id", "Q1", "--statement", "s",
                "--source-id", "S1", "--quote", "one read-write process or many read-only processes")
        data = self.ok("research-pack")
        text = Path(data["evidence_pack"]).read_text(encoding="utf-8")
        self.assertIn("Pack topic", text)
        self.assertIn("one read-write process", text)


class TestFetchUrl(WorkbenchTestCase):
    def test_network_requires_flag(self):
        err = self.err("fetch-url", "--url", "https://example.com")
        self.assertEqual(err["error_code"], "NETWORK_NOT_APPROVED")

    def test_https_only(self):
        err = self.err("fetch-url", "--url", "http://example.com", "--allow-network")
        self.assertEqual(err["error_code"], "HTTPS_REQUIRED")


class TestAudit(WorkbenchTestCase):
    def setUp(self):
        super().setUp()
        self.ok("research-init", "--topic", "T", "--sub-question", "sq")
        page = Path(self.tmp.name) / "p.txt"
        page.write_text("The measured latency is 42 ms under load.", encoding="utf-8")
        self.ok("research-add-source", "--source-id", "S1", "--url", "https://a.example/docs",
                "--title", "Docs", "--tier", "PRIMARY", "--published-date", "2026",
                "--content-file", str(page))

    def report(self, text):
        p = Path(self.tmp.name) / "report.md"
        p.write_text(text, encoding="utf-8")
        return p

    def test_unregistered_url_and_generic_anchor_flagged(self):
        p = self.report("Latency is 42 ms ([source](https://a.example/docs)) and see [this](https://never-opened.example/x).")
        data = self.nonzero("audit-report", "--report-file", str(p))
        types = {i["type"] for i in data["issues"]}
        self.assertIn("GENERIC_OR_RAW_ANCHOR", types)
        self.assertIn("UNREGISTERED_REPORT_URL", types)

    def test_unsupported_number_flagged(self):
        p = self.report("Latency is 99 ms ([Docs](https://a.example/docs)).")
        data = self.nonzero("audit-report", "--report-file", str(p))
        types = {i["type"] for i in data["issues"]}
        self.assertIn("UNSUPPORTED_NUMBER", types)

    def test_clean_passage_passes(self):
        p = self.report("The measured latency is 42 ms under load ([Docs](https://a.example/docs)).")
        data = self.ok("audit-report", "--report-file", str(p))
        self.assertEqual(data["status"], "PASS")

    def test_empty_ledger_still_flags_unregistered(self):
        empty = Path(self.tmp.name) / "empty-state"
        empty.mkdir()
        p = self.report("A claim with a link ([X](https://unregistered.example/y)).")
        data, code = run_wb(empty, "audit-report", "--report-file", str(p))
        self.assertEqual(data["status"], "FAIL")
        types = {i["type"] for i in data["issues"]}
        self.assertIn("UNREGISTERED_REPORT_URL", types)

    def test_unregistered_link_does_not_hide_overclaim_or_number(self):
        p = self.report("It is definitely 100% the fastest option ([Bench](https://never-opened.example/b)).")
        data = self.nonzero("audit-report", "--report-file", str(p))
        types = {i["type"] for i in data["issues"]}
        self.assertIn("UNREGISTERED_REPORT_URL", types)
        self.assertIn("OVERCLAIM_LANGUAGE", types)
        self.assertIn("UNCITED_NUMERIC_CLAIM", types)


class TestVerifyDelivery(WorkbenchTestCase):
    def setUp(self):
        super().setUp()
        self.proj = Path(self.tmp.name) / "vproj"
        self.proj.mkdir()
        (self.proj / "app.py").write_text("print('ok')\n", encoding="utf-8")

    def test_nothing_to_verify(self):
        err = self.err("verify-delivery")
        self.assertEqual(err["error_code"], "NOTHING_TO_VERIFY")

    def test_ladder_and_require(self):
        data = self.ok("verify-delivery", "--artifact", str(self.proj / "app.py"),
                       "--check", f"L2:python3 -m py_compile {self.proj}/app.py",
                       "--check", f"L3:python3 {self.proj}/app.py",
                       "--require", "L3", project_cwd=str(self.proj))
        self.assertEqual(data["achieved_level"], "L3")
        self.assertIn("L4", data["levels_not_checked"])

    def test_failing_check_fails(self):
        data = self.nonzero("verify-delivery",
                         "--check", "L3:python3 -c 'import sys; sys.exit(7)'",
                         project_cwd=str(self.proj))
        self.assertEqual(data["status"], "FAIL")

    def test_timeout_recorded(self):
        data = self.nonzero("verify-delivery", "--check", "L3:python3 -c 'import time; time.sleep(5)'",
                         "--timeout", "1", project_cwd=str(self.proj))
        cmd = data["commands"][0]
        self.assertTrue(cmd["timed_out"])
        self.assertEqual(cmd["exit_code"], 124)

    def test_invalid_check_spec(self):
        err = self.err("verify-delivery", "--check", "L9:nonsense", project_cwd=str(self.proj))
        self.assertEqual(err["error_code"], "INVALID_CHECK")


class TestHandoff(WorkbenchTestCase):
    def test_pack_then_check(self):
        self.ok("handoff-pack", "--title", "T", "--session-status", "PARTIAL",
                "--summary", "did things", "--next-step", "do more")
        data = self.ok("handoff-check")
        self.assertEqual(data["status"], "PASS")
        handoff = Path(self.tmp.name) / "st" / "HANDOFF.md"
        self.assertTrue(handoff.exists())

    def test_partial_without_steps_fails_check(self):
        self.ok("handoff-pack", "--title", "T", "--session-status", "PARTIAL", "--summary", "s")
        data = self.nonzero("handoff-check")
        self.assertTrue(any("next steps" in p for p in data["problems"]))


class TestArtifacts(WorkbenchTestCase):
    def test_list_and_new(self):
        listed = self.ok("artifact-list")
        types = {t["type"] for t in listed["templates"]}
        self.assertIn("technical-report", types)
        out = Path(self.tmp.name) / "report.md"
        data = self.ok("artifact-new", "--type", "technical-report",
                       "--title", "My report", "--output", str(out))
        self.assertTrue(out.exists())
        self.assertIn("TITLE", " ".join(data["placeholders_left"]) or [])

    def test_existing_output_requires_force(self):
        out = Path(self.tmp.name) / "r.md"
        out.write_text("existing", encoding="utf-8")
        self.err("artifact-new", "--type", "technical-report", "--title", "T", "--output", str(out))
        self.ok("artifact-new", "--type", "technical-report", "--title", "T", "--output", str(out), "--force")


class TestWideTable(WorkbenchTestCase):
    def test_matrix_states(self):
        self.ok("research-init", "--mode", "wide-matrix", "--topic", "T",
                "--entity", "A", "--entity", "B", "--field", "f1", "--field", "f2")
        page = Path(self.tmp.name) / "p.txt"
        page.write_text("A f1 value is 10 units.", encoding="utf-8")
        self.ok("research-add-source", "--source-id", "S1", "--url", "https://a.example/x",
                "--title", "X", "--tier", "PRIMARY", "--content-file", str(page))
        self.ok("research-add-claim", "--entity", "A", "--field", "f1",
                "--statement", "A f1 is 10", "--value", "10", "--source-id", "S1",
                "--quote", "A f1 value is 10 units")
        self.ok("research-add-gap", "--entity", "B", "--field", "f2",
                "--description", "not found", "--reason", "NO_PUBLIC_SOURCE")
        data = self.ok("wide-table")
        self.assertGreater(data["counts"]["missing"], 0)  # A/f2 and B/f1
        self.assertGreaterEqual(data["counts"]["verified"], 1)
        self.assertGreaterEqual(data["counts"]["na"], 1)
        strict = self.nonzero("wide-table", "--strict")
        self.assertEqual(strict["status"], "FAIL")


class TestSpecBuilder(WorkbenchTestCase):
    def test_full_spec_passes_check(self):
        self.ok("spec-new", "--goal", "Ship a verified CSV export for accountants",
                "--story", "As an accountant I export invoices",
                "--non-goal", "no PDF")
        self.ok("spec-criterion", "--story-id", "US1",
                "--given", "3 unpaid invoices", "--when", "export runs",
                "--then", "CSV has 3 rows")
        self.ok("spec-task", "--task", "Implement the export", "--verifies", "AC1")
        data = self.ok("spec-check")
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["coverage"]["criteria"], 1)
        self.assertEqual(data["coverage"]["criteria_without_tasks"], [])

    def test_goal_too_short(self):
        err = self.err("spec-new", "--goal", "short")
        self.assertEqual(err["error_code"], "GOAL_TOO_SHORT")

    def test_spec_exists_needs_force(self):
        self.ok("spec-new", "--goal", "First goal that is long enough")
        err = self.err("spec-new", "--goal", "Second goal that is long enough")
        self.assertEqual(err["error_code"], "SPEC_EXISTS")
        self.ok("spec-new", "--goal", "Second goal that is long enough", "--force")

    def test_unknown_story(self):
        self.ok("spec-new", "--goal", "A goal that is definitely long enough")
        err = self.err("spec-criterion", "--story-id", "US9",
                       "--given", "g", "--when", "w", "--then", "t")
        self.assertEqual(err["error_code"], "UNKNOWN_STORY")

    def test_incomplete_criterion_rejected(self):
        self.ok("spec-new", "--goal", "A goal that is definitely long enough", "--story", "s1")
        err = self.err("spec-criterion", "--story-id", "US1",
                       "--given", "valid given", "--when", "x", "--then", "valid then")
        self.assertEqual(err["error_code"], "INVALID_WHEN")

    def test_task_must_verify(self):
        self.ok("spec-new", "--goal", "A goal that is definitely long enough", "--story", "s1")
        self.ok("spec-criterion", "--story-id", "US1",
                "--given", "a valid given clause", "--when", "a valid when clause", "--then", "a valid then clause")
        err = self.err("spec-task", "--task", "Unverifiable work item")
        self.assertEqual(err["error_code"], "TASK_NOT_VERIFIABLE")
        err = self.err("spec-task", "--task", "Wrong reference", "--verifies", "AC99")
        self.assertEqual(err["error_code"], "UNKNOWN_CRITERION")

    def test_dependency_validation_and_cycles(self):
        self.ok("spec-new", "--goal", "A goal that is definitely long enough", "--story", "s1")
        self.ok("spec-criterion", "--story-id", "US1",
                "--given", "a valid given clause", "--when", "a valid when clause", "--then", "a valid then clause")
        err = self.err("spec-task", "--task", "Depends on the future", "--verifies", "AC1",
                       "--depends-on", "T5")
        self.assertEqual(err["error_code"], "UNKNOWN_TASK")
        # Build a 2-task acyclic chain: PASS; a self-referencing ledger is constructed manually.
        self.ok("spec-task", "--task", "First task", "--verifies", "AC1")
        self.ok("spec-task", "--task", "Second task", "--verifies", "AC1", "--depends-on", "T1")
        data = self.ok("spec-check")
        self.assertEqual(data["status"], "PASS")
        ledger_path = self.state / "spec_ledger.json"
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        ledger["tasks"][0]["depends_on"] = ["T2"]  # create T1 <-> T2 cycle
        ledger_path.write_text(json.dumps(ledger), encoding="utf-8")
        data = self.nonzero("spec-check")
        self.assertTrue(any("cycle" in p for p in data["problems"]))

    def test_check_fails_on_missing_criteria(self):
        self.ok("spec-new", "--goal", "A goal that is definitely long enough", "--story", "empty story")
        data = self.nonzero("spec-check")
        self.assertTrue(any("no acceptance criteria" in p for p in data["problems"]))


class TestCodeReview(WorkbenchTestCase):
    def test_findings_and_fail_verdict(self):
        self.ok("review-init", "--title", "PR review", "--target", "src/x.py")
        self.ok("review-finding", "--file", "src/x.py", "--line", "10",
                "--severity", "BLOCKING", "--category", "correctness",
                "--description", "Wrong totals on multi-line invoices")
        self.ok("review-finding", "--file", "src/x.py",
                "--severity", "MINOR", "--category", "style",
                "--description", "Inconsistent naming in helpers")
        dup = self.err("review-finding", "--file", "src/x.py", "--line", "10",
                       "--severity", "BLOCKING", "--category", "correctness",
                       "--description", "Wrong totals on multi-line invoices")
        self.assertEqual(dup["error_code"], "DUPLICATE_FINDING")
        data = self.nonzero("review-report", "--not-reviewed", "the migration")
        self.assertEqual(data["verdict"], "FAIL")
        self.assertEqual(data["counts"]["BLOCKING"], 1)
        self.assertTrue(Path(data["report"]).exists())

    def test_pass_with_findings_verdict(self):
        self.ok("review-init", "--title", "Clean-ish", "--target", "src/y.py")
        self.ok("review-finding", "--file", "src/y.py", "--severity", "MINOR",
                "--category", "style", "--description", "Minor naming nit here")
        data = self.ok("review-report")
        self.assertEqual(data["verdict"], "PASS_WITH_FINDINGS")

    def test_init_validations(self):
        self.err("review-init", "--title", "ab", "--target", "x")
        self.err("review-init", "--title", "Valid title", "--target", "  ")
        self.ok("review-init", "--title", "Valid title", "--target", "src/z.py")
        err = self.err("review-init", "--title", "Another one", "--target", "src/z.py")
        self.assertEqual(err["error_code"], "REVIEW_EXISTS")


class TestKnowledgeBase(WorkbenchTestCase):
    def test_unsourced_entry_rejected(self):
        self.err("kb-add", "--question", "What is the timeout?",
                 "--answer", "It is 30 seconds in staging by default.")

    def test_sourced_and_assumed_entries(self):
        data = self.ok("kb-add", "--question", "What is the export row limit?",
                       "--answer", "10,000 rows per export in v1; documented in the spec.",
                       "--source-url", "https://example.com/spec", "--tag", "export")
        self.assertEqual(data["entry"]["confidence"], "MEDIUM")
        data = self.ok("kb-add", "--question", "What is the proxy timeout?",
                       "--answer", "Assumed 30s; not documented anywhere yet.",
                       "--assumed", "--tag", "infra")
        self.assertTrue(data["entry"]["assumed"])
        self.assertEqual(data["entry"]["confidence"], "LOW")

    def test_source_id_validated_against_ledger(self):
        self.ok("research-init", "--topic", "T")
        err = self.err("kb-add", "--question", "Is this claim in the ledger?",
                       "--answer", "References an unregistered source id.",
                       "--source-id", "S404")
        self.assertEqual(err["error_code"], "UNKNOWN_SOURCE_ID")

    def test_search_ranks_and_filters(self):
        self.ok("kb-add", "--question", "How does the CSV export handle taxes?",
                "--answer", "Tax is applied per line before totals are rounded.",
                "--source-url", "https://example.com/a", "--tag", "billing")
        self.ok("kb-add", "--question", "What is the proxy timeout?",
                "--answer", "Assumed 30 seconds in staging.",
                "--assumed", "--tag", "infra")
        data = self.ok("kb-search", "--query", "csv export tax")
        self.assertEqual(data["matched"], 1)
        self.assertEqual(data["results"][0]["id"], "K1")
        filtered = self.ok("kb-search", "--query", "proxy timeout", "--tag", "billing")
        self.assertEqual(filtered["matched"], 0)

    def test_duplicate_question_rejected(self):
        self.ok("kb-add", "--question", "Repeated question here?", "--answer", "First answer is long enough.",
                "--source-url", "https://example.com/x")
        err = self.err("kb-add", "--question", "Repeated question here?",
                       "--answer", "Second answer is also long enough.",
                       "--source-url", "https://example.com/y")
        self.assertEqual(err["error_code"], "DUPLICATE_QUESTION")

    def test_export_marks_assumptions(self):
        self.ok("kb-add", "--question", "What is the proxy timeout?",
                "--answer", "Assumed 30 seconds in staging.",
                "--assumed", "--tag", "infra")
        data = self.ok("kb-export")
        text = Path(data["knowledge_base"]).read_text(encoding="utf-8")
        self.assertIn("ASSUMPTION", text)


class TestDoctor(WorkbenchTestCase):
    def test_doctor_on_bare_project(self):
        proj = Path(self.tmp.name) / "proj"
        proj.mkdir()
        # doctor also reports user-level host installs (~/.claude/skills etc.);
        # isolate HOME so the bare-project assertion does not depend on the
        # developer machine having those hosts installed.
        fake_home = Path(self.tmp.name) / "home"
        fake_home.mkdir()
        data, code = run_wb(
            self.state, "doctor", "--project-root", str(proj),
            env={"HOME": str(fake_home), "USERPROFILE": str(fake_home)},
        )
        self.assertEqual(code, 0, f"doctor must exit 0 on a bare project: {data}")
        self.assertIn(data["status"], ("OK", "WARN"))
        self.assertEqual(data["hosts_detected"], [])
        ids = {c["id"] for c in data["checks"]}
        self.assertIn("python", ids)
        self.assertIn("state-dir", ids)

    def test_doctor_detects_install_and_flags_bad_frontmatter(self):
        proj = Path(self.tmp.name) / "proj2"
        skills = proj / ".claude" / "skills" / "demo-skill"
        skills.mkdir(parents=True)
        (skills / "SKILL.md").write_text(
            "---\nname: demo-skill\ndescription: " + "x" * 1100 + "\n---\n\nbody\n"
            "suite: local-advisor-suite\n", encoding="utf-8")
        (proj / "CLAUDE.md").write_text(
            "<!-- local-advisor-suite:start -->\nrules\n<!-- local-advisor-suite:end -->\n", encoding="utf-8")
        data, code = run_wb(self.state, "doctor", "--project-root", str(proj))
        self.assertEqual(code, 2, f"doctor must exit 2 on FAIL: {data}")
        self.assertIn("claude", data["hosts_detected"])
        skills_check = next(c for c in data["checks"] if c["id"] == "skills")
        self.assertEqual(skills_check["status"], "FAIL")
        self.assertIn("exceeds 1024", skills_check["detail"])

    def test_doctor_flags_stale_workbench_copy(self):
        proj = Path(self.tmp.name) / "proj3"
        skills = proj / ".zcode" / "skills" / "old-skill"
        (skills / "scripts").mkdir(parents=True)
        (skills / "SKILL.md").write_text(
            "---\nname: old-skill\ndescription: a demo skill\n---\nsuite: local-advisor-suite\n", encoding="utf-8")
        (skills / "scripts" / "workbench.py").write_text('VERSION = "2.1.0"\n', encoding="utf-8")
        data, code = run_wb(self.state, "doctor", "--project-root", str(proj))
        self.assertEqual(code, 2, f"doctor must exit 2 on FAIL: {data}")
        skills_check = next(c for c in data["checks"] if c["id"] == "skills")
        self.assertEqual(skills_check["status"], "FAIL")
        self.assertIn("v2.1.0", skills_check["detail"])

    def test_doctor_plugin_mode_counts_bundled_skills(self):
        proj = Path(self.tmp.name) / "proj-plugin"
        proj.mkdir()
        data = self.ok("doctor", "--project-root", str(proj))
        checks = {c["id"]: c for c in data["checks"]}
        self.assertEqual(checks["plugin"]["status"], "OK")
        self.assertEqual(checks["manifest"]["status"], "OK")
        self.assertEqual(checks["skills"]["status"], "OK")
        bundled = len(list((ROOT / "skills").glob("*/SKILL.md")))
        self.assertEqual(data["skills_installed"], bundled)

    def test_doctor_without_plugin_layout_still_warns_on_missing_manifest(self):
        import shutil
        bare = Path(self.tmp.name) / "bare-runtime"
        bare.mkdir()
        shutil.copy(ROOT / "workbench.py", bare / "workbench.py")
        proj = Path(self.tmp.name) / "proj-bare"
        proj.mkdir()
        proc = subprocess.run([sys.executable, str(bare / "workbench.py"), "--state-dir", str(self.state),
                               "doctor", "--project-root", str(proj)], capture_output=True, text=True, timeout=60)
        data = json.loads(proc.stdout)
        checks = {c["id"]: c for c in data["checks"]}
        self.assertNotIn("plugin", checks)
        self.assertEqual(checks["manifest"]["status"], "WARN")


class TestSelfcheck(WorkbenchTestCase):
    def test_selfcheck_passes_on_suite_root(self):
        data = self.ok("selfcheck", "--path", str(ROOT))
        self.assertEqual(data["status"], "PASS")


class TestDataAnalysis(WorkbenchTestCase):
    """The data ledger: register -> findings with methods -> gaps -> grounded report."""

    def setUp(self):
        super().setUp()
        self.csv = Path(self.tmp.name) / "sales.csv"
        self.csv.write_text("month,sales\n2026-01,120\n2026-02,135\n2026-03,150\n", encoding="utf-8")

    def test_full_lifecycle_register_finding_gap_report(self):
        data = self.ok("data-register", "--path", str(self.csv),
                       "--question", "What is the monthly sales trend in this file?")
        self.assertEqual(data["dataset"]["bytes"], self.csv.stat().st_size)
        self.assertEqual(len(data["dataset"]["sha256"]), 64)
        self.assertFalse(data["content_drift"])
        f = self.ok("data-finding",
                    "--statement", "The file has 3 data rows",
                    "--method", "tail -n +2 sales.csv | wc -l",
                    "--result", "3 rows")
        self.assertEqual(f["finding"]["id"], "F1")
        f2 = self.ok("data-finding",
                     "--statement", "Monthly sales start at 120 and end at 150",
                     "--method", "cut -d, -f2 sales.csv | tail -n +2 | sed -n '1p;$p'",
                     "--result", "120 and 150")
        self.assertEqual(f2["finding"]["id"], "F2")
        g = self.ok("data-gap",
                    "--description", "Per-region breakdown is not computable from this file",
                    "--reason", "NO_DATA: no region column")
        self.assertEqual(g["gap"]["id"], "G1")
        r = self.ok("data-report",
                    "--answer", "Sales rose from 120 to 150 across 3 rows of months.")
        self.assertEqual(r["status"], "OK")
        self.assertFalse(r["contains_unverified_numbers"])
        self.assertFalse(r["dataset_drift"])
        report = Path(r["report"])
        self.assertTrue(report.is_file())
        text = report.read_text(encoding="utf-8")
        self.assertIn("wc -l", text)  # the method is printed, pipes escaped
        self.assertIn("NO_DATA: no region column", text)
        self.assertIn("## Declared gaps", text)

    def test_report_rejects_numbers_no_finding_supports(self):
        self.ok("data-register", "--path", str(self.csv),
                "--question", "What is the monthly sales trend in this file?")
        self.ok("data-finding", "--statement", "The file has 3 data rows",
                "--method", "tail -n +2 sales.csv | wc -l", "--result", "3 rows")
        data = self.err("data-report", "--answer", "Sales went from 120 to 999, trust me.")
        self.assertEqual(data["error_code"], "UNLEDGERED_NUMBERS")
        self.assertIn("999", data["details"]["unledgered"])
        escaped = self.ok("data-report", "--allow-unverified-numbers",
                          "--answer", "Sales went from 120 to 999, trust me.")
        self.assertEqual(escaped["status"], "WARN")
        self.assertTrue(escaped["contains_unverified_numbers"])
        self.assertIn("UNVERIFIED", Path(escaped["report"]).read_text(encoding="utf-8"))

    def test_finding_requires_a_real_method(self):
        self.ok("data-register", "--path", str(self.csv),
                "--question", "What is the monthly sales trend in this file?")
        data = self.err("data-finding", "--statement", "Total is 405",
                        "--method", "guessed", "--result", "405")
        self.assertEqual(data["error_code"], "METHOD_TOO_SHORT")

    def test_drift_is_refused_until_reregistered(self):
        self.ok("data-register", "--path", str(self.csv),
                "--question", "What is the monthly sales trend in this file?")
        self.ok("data-finding", "--statement", "The file has 3 data rows",
                "--method", "tail -n +2 sales.csv | wc -l", "--result", "3 rows")
        with self.csv.open("a", encoding="utf-8") as fh:
            fh.write("2026-04,170\n")
        data = self.err("data-finding", "--statement", "Now 4 data rows exist",
                        "--method", "tail -n +2 sales.csv | wc -l", "--result", "4 rows")
        self.assertEqual(data["error_code"], "DATASET_DRIFT")
        refreshed = self.ok("data-register", "--path", str(self.csv))
        self.assertTrue(refreshed["content_drift"])
        self.assertTrue(refreshed["warning"])
        after = self.ok("data-finding", "--statement", "Now 4 data rows exist",
                        "--method", "tail -n +2 sales.csv | wc -l", "--result", "4 rows")
        self.assertEqual(after["finding"]["id"], "F2")

    def test_switching_dataset_requires_force_and_resets(self):
        self.ok("data-register", "--path", str(self.csv),
                "--question", "What is the monthly sales trend in this file?")
        self.ok("data-finding", "--statement", "The file has 3 data rows",
                "--method", "tail -n +2 sales.csv | wc -l", "--result", "3 rows")
        other = Path(self.tmp.name) / "other.csv"
        other.write_text("x\n1\n", encoding="utf-8")
        data = self.err("data-register", "--path", str(other))
        self.assertEqual(data["error_code"], "DATASET_MISMATCH")
        switched = self.ok("data-register", "--path", str(other), "--force")
        self.assertTrue(switched["findings_reset"])
        self.assertEqual(switched["findings_count"], 0)

    def test_commands_before_register_fail_cleanly(self):
        data = self.err("data-finding", "--statement", "Anything at all here",
                        "--method", "some real command here", "--result", "42")
        self.assertEqual(data["error_code"], "NO_DATASET")
        data = self.err("data-report", "--answer", "No dataset was registered at all here.")
        self.assertEqual(data["error_code"], "NO_DATASET")

    def test_register_validates_question_and_file(self):
        data = self.err("data-register", "--path", str(self.csv), "--question", "trend?")
        self.assertEqual(data["error_code"], "QUESTION_TOO_SHORT")
        data = self.err("data-register", "--path", str(Path(self.tmp.name) / "nope.csv"),
                        "--question", "What is the monthly sales trend in this file?")
        self.assertEqual(data["error_code"], "FILE_NOT_FOUND")


class TestDevilAdvocate(WorkbenchTestCase):
    """The challenge ledger: open -> challenges with defeaters -> rebuttals -> mechanical verdict."""

    def _open(self):
        return self.ok(
            "devil-open",
            "--claim", "Split the monolith into microservices this quarter to speed up deploys",
            "--steelman", "Independent deploys end the release train: each team ships daily "
                         "and failures stay inside one service",
        )

    def _challenge(self, severity="SERIOUS", category="unfounded-assumption", **kw):
        args = [
            "devil-challenge",
            "--assumption", kw.get("assumption", "the team can operate 12+ services"),
            "--attack", kw.get("attack", "There is one on-call rotation; the plan creates a "
                                          "dozen failure surfaces with no staffing for them"),
            "--category", category,
            "--severity", severity,
            "--defeater", kw.get("defeater", "an approved headcount plan naming a second rotation"),
        ]
        return self.ok(*args)

    def test_full_lifecycle_block_then_guards_then_proceed(self):
        self._open()
        c1 = self._challenge(severity="SERIOUS", category="second-order-effect",
                             assumption="each team ships daily once split",
                             attack="Deploy frequency is limited by review capacity, not the "
                                    "release train; splitting adds coordination overhead",
                             defeater="per-team deploy frequency rises within 6 weeks of each split")
        self.assertEqual(c1["challenge"]["id"], "C1")
        c2 = self._challenge(severity="FATAL", category="cost-complexity")
        self.assertEqual(c2["challenge"]["id"], "C2")
        self.assertEqual(c2["open_counts"], {"FATAL": 1, "SERIOUS": 1, "MINOR": 0})

        # A standing FATAL blocks the plan: verdict FAILs, exit code 2.
        blocked = self.nonzero("devil-verdict",
                               "--kill-criterion", "per-team deploys stay at baseline 6 weeks after a split")
        self.assertEqual(blocked["status"], "FAIL")
        self.assertEqual(blocked["verdict"], "BLOCK")

        # Answer the FATAL: the verdict softens to PROCEED_WITH_GUARDS over the open SERIOUS.
        self.ok("devil-rebuttal", "--id", "C2",
                "--rebuttal", "The ops headcount plan was approved last week; a second rotation "
                              "starts before the first split",
                "--basis", "evidence: the approved hiring plan")
        guarded = self.ok("devil-verdict", "--force",
                          "--kill-criterion", "per-team deploys stay at baseline 6 weeks after a split")
        self.assertEqual(guarded["status"], "WARN")
        self.assertEqual(guarded["verdict"], "PROCEED_WITH_GUARDS")
        self.assertEqual(len(guarded["guards"]), 1)
        self.assertEqual(guarded["guards"][0]["challenge"], "C1")

        # Answer the SERIOUS too: PROCEED, and the report records the dialogue.
        self.ok("devil-rebuttal", "--id", "C1",
                "--rebuttal", "Review capacity data from the last quarter shows reviews complete "
                              "in hours; the release train, not reviews, is the constraint")
        passed = self.ok("devil-verdict", "--force",
                         "--kill-criterion", "per-team deploys stay at baseline 6 weeks after a split")
        self.assertEqual(passed["status"], "PASS")
        self.assertEqual(passed["verdict"], "PROCEED")
        self.assertEqual(passed["answered_count"], 2)

        report = Path(passed["report"])
        self.assertTrue(report.is_file())
        text = report.read_text(encoding="utf-8")
        self.assertIn("## Verdict: PROCEED", text)
        self.assertIn("## The steelman", text)
        self.assertIn("## Answered challenges", text)
        self.assertIn("## Kill criteria", text)
        self.assertIn("an approved headcount plan", text)  # C2's defeater is visible

    def test_open_requires_an_honest_steelman(self):
        data = self.err("devil-open",
                        "--claim", "Rewrite everything in Rust for performance",
                        "--steelman", "it is fast")
        self.assertEqual(data["error_code"], "STEELMAN_TOO_SHORT")

    def test_open_refuses_to_clobber_an_existing_session(self):
        self._open()
        data = self.err("devil-open",
                        "--claim", "A second, unrelated plan under attack",
                        "--steelman", "A completely different best case stated honestly")
        self.assertEqual(data["error_code"], "DEVIL_SESSION_EXISTS")
        self.ok("devil-open", "--claim", "A second, unrelated plan under attack",
                "--steelman", "A completely different best case stated honestly", "--force")

    def test_challenge_requires_an_open_session(self):
        data = self.err("devil-challenge",
                        "--assumption", "the plan is well understood",
                        "--attack", "Nobody has stated what happens when the migration fails halfway",
                        "--defeater", "a written rollback runbook exists")
        self.assertEqual(data["error_code"], "NO_DEVIL_SESSION")

    def test_challenge_requires_a_defeater(self):
        self._open()
        data = self.err("devil-challenge",
                        "--assumption", "the team ships daily",
                        "--attack", "Deploy frequency is limited by review capacity, not tooling",
                        "--defeater", "none")
        self.assertEqual(data["error_code"], "DEFEATER_TOO_SHORT")

    def test_rebuttal_rejects_unknown_and_already_answered(self):
        self._open()
        self._challenge()
        data = self.err("devil-rebuttal", "--id", "C9",
                        "--rebuttal", "This answers an attack that does not exist")
        self.assertEqual(data["error_code"], "UNKNOWN_CHALLENGE")
        self.assertEqual(data["details"]["known"], ["C1"])
        self.ok("devil-rebuttal", "--id", "C1",
                "--rebuttal", "The rotation was staffed in the last planning cycle")
        data = self.err("devil-rebuttal", "--id", "C1",
                        "--rebuttal", "Answering the same challenge twice should not work")
        self.assertEqual(data["error_code"], "CHALLENGE_ANSWERED")

    def test_verdict_requires_challenges_and_kill_criteria(self):
        self._open()
        data = self.err("devil-verdict", "--kill-criterion", "a signal that would falsify the plan")
        self.assertEqual(data["error_code"], "CHALLENGE_FIRST")
        self._challenge()
        data = self.err("devil-verdict")
        self.assertEqual(data["error_code"], "KILL_CRITERIA_REQUIRED")
        data = self.err("devil-verdict", "--kill-criterion", "soon")
        self.assertEqual(data["error_code"], "KILL_CRITERION_TOO_SHORT")

    def test_report_refuses_overwrite_without_force(self):
        self._open()
        self._challenge()
        self.ok("devil-verdict", "--kill-criterion", "a signal that would falsify the plan")
        data = self.err("devil-verdict", "--kill-criterion", "a signal that would falsify the plan")
        self.assertEqual(data["error_code"], "FILE_EXISTS")
        self.ok("devil-verdict", "--force", "--kill-criterion", "a signal that would falsify the plan")

    def test_plan_returns_archetype_attack_plan_stateless(self):
        data = self.ok("devil-plan", "--archetype", "migrate")
        self.assertEqual(data["status"], "OK")
        self.assertEqual(data["archetype"], "migrate")
        self.assertTrue(any("rollback-path" in a for a in data["attack_order"]))
        self.assertTrue(data["premortem_prompts"])
        self.assertTrue(data["kill_signal_candidates"])
        self.assertIn("devil-premortem", " ".join(data["workflow"]))
        # all six archetypes are real choices
        for arch in ("build", "launch", "migrate", "hire", "buy", "process"):
            self.ok("devil-plan", "--archetype", arch)
        # an unknown archetype is rejected before it can misroute an attack plan
        self.nonzero("devil-plan", "--archetype", "nope")

    def test_plan_records_archetype_on_open_session(self):
        self._open()
        self.ok("devil-plan", "--archetype", "build")
        self.ok("devil-premortem",
                "--failure-story", "It shipped late: the billing integration was assumed trivial "
                                   "and ate six weeks nobody had budgeted",
                "--cause", "the billing integration was never scoped")
        self._challenge()
        v = self.ok("devil-verdict", "--kill-criterion", "a signal that would falsify the plan")
        self.assertEqual(v["verdict"], "PROCEED_WITH_GUARDS")
        text = Path(v["report"]).read_text(encoding="utf-8")
        self.assertIn("**Plan archetype**: build", text)
        self.assertIn("## Premortem", text)

    def test_premortem_requires_story_and_causes_and_open_session(self):
        data = self.err("devil-premortem",
                        "--failure-story", "too short",
                        "--cause", "a real cause of failure here")
        self.assertEqual(data["error_code"], "NO_DEVIL_SESSION")
        self._open()
        data = self.err("devil-premortem",
                        "--failure-story", "a long enough failure story that says something concrete")
        self.assertEqual(data["error_code"], "CAUSES_REQUIRED")
        data = self.err("devil-premortem",
                        "--failure-story", "a long enough failure story that says something concrete",
                        "--cause", "short")
        self.assertEqual(data["error_code"], "CAUSE_TOO_SHORT")
        data = self.err("devil-premortem",
                        "--failure-story", "thin",
                        "--cause", "a real cause of failure here")
        self.assertEqual(data["error_code"], "FAILURE_STORY_TOO_SHORT")
        ok = self.ok("devil-premortem",
                     "--failure-story", "Twelve months on the plan failed: the adoption stalled "
                                        "and both systems stayed alive",
                     "--cause", "no owner was named for the 90-day push",
                     "--cause", "the promised connector missed our edge cases")
        self.assertEqual(ok["cause_count"], 2)
        self.assertEqual(len(ok["suggested_challenges"]), 2)
        # one premortem per session
        data = self.err("devil-premortem",
                        "--failure-story", "a second story about the same failure",
                        "--cause", "a real cause of failure here")
        self.assertEqual(data["error_code"], "PREMORTEM_EXISTS")

    def test_outside_view_flags_optimism_bias_mechanically(self):
        self._open()
        data = self.ok("devil-outside",
                       "--reference-class", "small teams migrating CI platforms",
                       "--base-rate", "40")
        self.assertTrue(data["optimism_bias_flagged"])
        self.assertEqual(data["open_counts"]["SERIOUS"], 1)
        self.assertIn("reference class", data["note"])
        # a good base rate, or an argued adjustment, does not flag
        self.ok("devil-open", "--force",
                "--claim", "Second plan under attack with a fresh session",
                "--steelman", "Its best case stated honestly so the attack is fair")
        data = self.ok("devil-outside",
                       "--reference-class", "small teams migrating CI platforms",
                       "--base-rate", "40",
                       "--adjustment", "we completed two similar migrations fully, same engineers")
        self.assertFalse(data["optimism_bias_flagged"])
        self.assertEqual(data["open_counts"]["SERIOUS"], 0)

    def test_consequence_chain_three_levels_and_validation(self):
        data = self.err("devil-consequence", "--l1", "too short", "--l2", "also short")
        self.assertEqual(data["error_code"], "NO_DEVIL_SESSION")
        self._open()
        data = self.err("devil-consequence", "--l1", "too short", "--l2", "also short")
        self.assertEqual(data["error_code"], "LEVELS_TOO_SHORT")
        data = self.ok("devil-consequence",
                       "--l1", "the free tier removes the signup barrier entirely",
                       "--l2", "support load triples because trials are unqualified",
                       "--l3", "paying customers see slower support and start evaluating rivals")
        self.assertEqual(data["consequence_count"], 1)
        self.assertEqual(data["consequence"]["l3"],
                         "paying customers see slower support and start evaluating rivals")

    def test_verdict_reports_protocols_and_missing_premortem(self):
        self._open()
        self._challenge()
        v = self.ok("devil-verdict", "--kill-criterion", "a signal that would falsify the plan")
        self.assertTrue(v["premortem_missing"])
        self.assertFalse(v["protocols_used"]["premortem"])
        self.assertFalse(v["protocols_used"]["outside_view"])
        text = Path(v["report"]).read_text(encoding="utf-8")
        self.assertNotIn("## Premortem", text)

        # full protocol run renders every section in the report
        self.ok("devil-open", "--force",
                "--claim", "Adopt the managed CI platform this quarter for speed",
                "--steelman", "Two engineers stop maintaining glue scripts and releases stop "
                              "depending on one laptop")
        self.ok("devil-premortem",
                "--failure-story", "Both systems stayed alive at month twelve and we paid twice",
                "--cause", "no decommission owner was named in the plan")
        self.ok("devil-outside",
                "--reference-class", "small teams migrating CI platforms",
                "--base-rate", "40",
                "--adjustment", "two prior migrations completed fully by the same team")
        self.ok("devil-consequence",
                "--l1", "the old CI stops receiving changes once unused",
                "--l2", "edge cases break quietly while it is still a release path")
        self._challenge()
        v = self.ok("devil-verdict", "--force",
                    "--kill-criterion", "a signal that would falsify the plan")
        self.assertNotIn("premortem_missing", v)
        self.assertTrue(v["protocols_used"]["premortem"])
        self.assertTrue(v["protocols_used"]["outside_view"])
        self.assertTrue(v["protocols_used"]["second_order"])
        text = Path(v["report"]).read_text(encoding="utf-8")
        self.assertIn("## Premortem", text)
        self.assertIn("## Outside view", text)
        self.assertIn("## Second-order effects", text)


class TestQuestionContract(WorkbenchTestCase):
    """Pin the question -> gate it -> assume on record."""

    def _pin(self, question="Should we modernize the public API?", **kw):
        args = ["qc-pin", "--question", kw.pop("question", question),
                "--decision", kw.pop("decision",
                                     "Choose between a rewrite and a compatibility layer this sprint")]
        if kw.pop("force", False):
            args.append("--force")
        for k, v in kw.items():
            args += [f"--{k.replace('_', '-')}", v]
        return self.ok(*args)

    def test_pin_requires_a_real_question_and_a_decision(self):
        data = self.err("qc-pin", "--question", "the api",
                        "--decision", "a real decision it informs")
        self.assertEqual(data["error_code"], "QUESTION_TOO_SHORT")
        data = self.err("qc-pin", "--question", "Should we modernize the public API?",
                        "--decision", "decide")
        self.assertEqual(data["error_code"], "DECISION_TOO_SHORT")

    def test_pin_scans_vague_terms_deterministically(self):
        data = self._pin(question="Which CI platform is better for our team, we need something scalable and simple")
        terms = [v["term"] for v in data["vague_terms"]]
        self.assertIn("better", terms)
        self.assertIn("scalable", terms)
        self.assertIn("simple", terms)
        self.assertIn("note", data)

    def test_gate_needs_input_then_ready(self):
        # no contract: structured error
        data = self.err("qc-check")
        self.assertEqual(data["error_code"], "NO_QC_SESSION")
        # contract without consumer: the gate demands it
        self._pin()
        data = self.nonzero("qc-check")
        self.assertEqual(data["status"], "FAIL")
        self.assertEqual(data["gate"], "NEEDS_INPUT")
        self.assertIn("consumer", " ".join(data["missing"]))
        # complete contract: READY
        self._pin(consumer="the two engineers doing the migration", force=True)
        data = self.ok("qc-check")
        self.assertEqual(data["gate"], "READY")
        self.assertEqual(data["missing"], [])

    def test_assume_records_full_statements(self):
        self._pin(consumer="the team")
        data = self.err("qc-assume")
        self.assertEqual(data["error_code"], "ASSUMPTIONS_REQUIRED")
        data = self.err("qc-assume", "--assumption", "vague")
        self.assertEqual(data["error_code"], "ASSUMPTION_TOO_SHORT")
        data = self.ok("qc-assume",
                       "--assumption", "modernize means the client-facing interface only",
                       "--assumption", "mobile clients keep the current shapes this year")
        self.assertEqual(data["assumption_count"], 2)

    def test_pin_refuses_to_clobber_without_force(self):
        self._pin(consumer="the team")
        data = self.err("qc-pin", "--question", "Another question entirely, restated properly?",
                        "--decision", "another real decision it informs")
        self.assertEqual(data["error_code"], "QC_SESSION_EXISTS")
        self.ok("qc-pin", "--force", "--question", "Another question entirely, restated properly?",
                "--decision", "another real decision it informs")

    def test_routes_to_question_contract(self):
        data = self.ok("load-skills", "--prompt",
                       "before you start: tam olarak ne istiyorsun netleştirelim mi")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-question-contract")
        self.assertIn("qc-pin", top["brief"]["first_command"])


class TestDecisionJournal(WorkbenchTestCase):
    """Log -> resolve -> calibrate."""

    def _log(self, decision, prediction, confidence, review_by, **kw):
        args = ["journal-log", "--decision", decision, "--prediction", prediction,
                "--confidence", str(confidence), "--review-by", review_by]
        for k, v in kw.items():
            args += [f"--{k.replace('_', '-')}", v]
        return self.ok(*args)

    def test_log_requires_gradeable_prediction(self):
        data = self.err("journal-log", "--decision", "Migrate CI to the managed platform",
                        "--prediction", "fine", "--confidence", "75",
                        "--review-by", "2027-02-10")
        self.assertEqual(data["error_code"], "PREDICTION_TOO_SHORT")
        data = self.err("journal-log", "--decision", "Migrate CI to the managed platform",
                        "--prediction", "adoption exceeds 60% of the team at the 90-day review",
                        "--confidence", "140", "--review-by", "2027-02-10")
        self.assertEqual(data["error_code"], "CONFIDENCE_RANGE")
        data = self.err("journal-log", "--decision", "Migrate CI to the managed platform",
                        "--prediction", "adoption exceeds 60% of the team at the 90-day review",
                        "--confidence", "75", "--review-by", "tomorrow")
        self.assertEqual(data["error_code"], "BAD_DATE")

    def test_resolve_grades_against_reality(self):
        data = self.err("journal-resolve", "--id", "J1", "--outcome", "HIT",
                        "--lesson", "a lesson about what to do differently")
        self.assertEqual(data["error_code"], "NO_JOURNAL")
        self._log("Migrate CI to the managed platform",
                  "adoption exceeds 60% of the team at the 90-day review",
                  75, "2027-02-10")
        data = self.err("journal-resolve", "--id", "J9", "--outcome", "HIT",
                        "--lesson", "a lesson about what to do differently")
        self.assertEqual(data["error_code"], "UNKNOWN_ENTRY")
        data = self.err("journal-resolve", "--id", "J1", "--outcome", "HIT",
                        "--lesson", "short")
        self.assertEqual(data["error_code"], "LESSON_TOO_SHORT")
        data = self.ok("journal-resolve", "--id", "J1", "--outcome", "HIT",
                       "--lesson", "the plugin spike de-risked the mobile build before the decision")
        self.assertEqual(data["entry"]["status"], "RESOLVED")
        data = self.err("journal-resolve", "--id", "J1", "--outcome", "MISS",
                        "--lesson", "grading the same entry twice must not work")
        self.assertEqual(data["error_code"], "ENTRY_RESOLVED")

    def test_report_calibrates_and_flags_overdue(self):
        # two confident technical calls that HIT, one modest people call that MISSed
        self._log("Ship the versioned compatibility layer",
                  "no mobile client breaks on the layer this quarter", 85, "2027-01-31")
        self._log("Hire the contractor for the billing service",
                  "the contractor is productive on billing within four weeks", 60, "2027-01-31")
        self._log("An old entry past its review date", "something checkable happens by now",
                  70, "2020-01-01")
        self.ok("journal-resolve", "--id", "J1", "--outcome", "HIT",
                "--lesson", "the contract tests caught the shape drift before clients did")
        self.ok("journal-resolve", "--id", "J2", "--outcome", "MISS",
                "--lesson", "price people-timing claims 15 points lower than the feeling")
        report = self.ok("journal-report")
        self.assertEqual(report["entries_total"], 3)
        self.assertEqual(report["resolved"], 2)
        self.assertEqual(report["overdue_count"], 1)
        self.assertEqual(report["overdue"][0]["id"], "J3")
        self.assertIsNotNone(report["overall"])
        # J1 hit (100) at 85 claimed; J2 missed (0) at 60 claimed -> 50% hit rate, avg 72.5 -> 73
        self.assertEqual(report["overall"]["hit_rate"], 50)

    def test_report_on_empty_journal_is_structured_error(self):
        data = self.err("journal-report")
        self.assertEqual(data["error_code"], "EMPTY_JOURNAL")

    def test_routes_to_decision_journal(self):
        data = self.ok("load-skills", "--prompt",
                       "keep a karar defteri: track this decision and how good our calls were")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-decision-journal")


class TestPlaybooks(WorkbenchTestCase):
    """Orchestration: pre-composed chains with gates."""

    def test_list_shows_five_playbooks(self):
        data = self.ok("playbook-list")
        names = [p["name"] for p in data["playbooks"]]
        self.assertEqual(names, sorted(names))
        self.assertIn("decide", names)
        self.assertIn("investigate", names)
        self.assertIn("build", names)
        self.assertIn("launch", names)
        self.assertIn("debug", names)

    def test_show_renders_steps_with_gates(self):
        data = self.ok("playbook-show", "--name", "decide")
        self.assertEqual(data["name"], "decide")
        skills = [s["skill"] for s in data["steps"]]
        self.assertEqual(skills[0], "as-question-contract")   # pin before compare
        self.assertIn("as-devil-advocate", skills)            # attack the winner
        self.assertIn("as-decision-journal", skills)          # close the loop
        self.assertTrue(all(s["gate"] for s in data["steps"]))
        self.assertIn("## Handoffs", data["rendered"])
        self.assertIn("Gate:", data["rendered"])

    def test_every_playbook_step_is_a_real_skill(self):
        for name in workbench.PLAYBOOKS:
            for step in workbench.PLAYBOOKS[name]["steps"]:
                self.assertIn(step["skill"], workbench.SKILL_ROUTES,
                              f"{name} references unknown skill {step['skill']}")

    def test_unknown_playbook_is_rejected(self):
        self.nonzero("playbook-show", "--name", "nope")


class TestLoadSkills(WorkbenchTestCase):
    """Prompt → skill routing + the context brief (deterministic, TR and EN)."""

    def test_routes_turkish_comparison_prompt_to_wide_search(self):
        data = self.ok("load-skills",
                       "--prompt", "DuckDB mi SQLite mi, hangisi daha iyi, karşılaştır")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-wide-search")
        self.assertGreaterEqual(top["score"], 2)
        self.assertEqual(data["confidences"]["as-wide-search"], "HIGH")
        self.assertIn("matrix-method.md", " ".join(top["brief"]["read_in_order"]))

    def test_routes_turkish_bug_prompt_to_local_debug(self):
        data = self.ok("load-skills",
                       "--prompt", "src/app.py çalışmıyor, abc verince hata basıyor, neden patlıyor")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-local-debug")
        self.assertGreaterEqual(top["score"], 2)

    def test_routes_english_research_prompt_to_deep_research(self):
        data = self.ok("load-skills",
                       "--prompt", "Research whether WebAssembly threads are production ready, multiple sources")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-deep-research")

    def test_routes_turkish_data_prompt_to_data_analysis(self):
        data = self.ok("load-skills",
                       "--prompt", "bu csv dosyasını analiz et, aylık satış trendi ne")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-data-analysis")
        self.assertGreaterEqual(top["score"], 2)
        self.assertEqual(data["confidences"]["as-data-analysis"], "HIGH")
        self.assertIn("computation-ledger.md", " ".join(top["brief"]["read_in_order"]))
        self.assertIn("data-register", top["brief"]["first_command"])

    def test_routes_english_dataset_prompt_to_data_analysis(self):
        data = self.ok("load-skills",
                       "--prompt", "Analyze this dataset and tell me how many rows the spreadsheet has")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-data-analysis")
        self.assertGreaterEqual(top["score"], 2)

    def test_routes_turkish_devils_advocate_prompt(self):
        data = self.ok("load-skills",
                       "--prompt", "bu plana şeytanın avukatlığını yap, nereden yanılabiliriz?")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-devil-advocate")
        self.assertGreaterEqual(top["score"], 2)
        self.assertEqual(data["confidences"]["as-devil-advocate"], "HIGH")
        self.assertIn("challenge-discipline.md", " ".join(top["brief"]["read_in_order"]))
        self.assertIn("devil-open", top["brief"]["first_command"])

    def test_routes_english_stress_test_prompt(self):
        data = self.ok("load-skills",
                       "--prompt", "Play devil's advocate on this migration plan — what could go wrong?")
        top = data["routed"][0]
        self.assertEqual(top["brief"]["skill"], "as-devil-advocate")
        self.assertGreaterEqual(top["score"], 2)

    def test_compact_brief_is_one_line_per_skill(self):
        full = self.ok("load-skills", "--prompt", "research the topic with multiple sources please")
        compact = self.ok("load-skills", "--compact",
                          "--prompt", "research the topic with multiple sources please")
        self.assertTrue(compact["compact"])
        self.assertIn("# Skill brief (compact)", compact["brief_text"])
        self.assertNotIn("**Read in order**", compact["brief_text"])
        self.assertIn("first:", compact["brief_text"])
        self.assertLess(len(compact["brief_text"]), len(full["brief_text"]))

    def test_core_brief_is_a_run_from_card(self):
        prompt = "what is the latest python version"
        full = self.ok("load-skills", "--prompt", prompt)
        core = self.ok("load-skills", "--core", "--prompt", prompt)
        self.assertTrue(core["core"])
        self.assertEqual(core["depth"], "core")
        self.assertEqual(full["depth"], "full")
        self.assertIn("# Skill brief (core)", core["brief_text"])
        self.assertIn("Core loop:", core["brief_text"])
        self.assertNotIn("**Read in order**", core["brief_text"])
        self.assertNotIn("**Fill template**", core["brief_text"])
        self.assertLess(len(core["brief_text"]), len(full["brief_text"]))
        # the core loop rides along in every brief, full depth included
        self.assertIn("core", core["routed"][0]["brief"])
        self.assertTrue(core["routed"][0]["brief"]["core"].startswith("1)"))

    def test_core_brief_direct_skill_load(self):
        data = self.ok("load-skills", "--core", "--skill", "as-devil-advocate")
        self.assertTrue(data["core"])
        self.assertEqual(data["depth"], "core")
        self.assertIn("Core loop:", data["brief_text"])
        self.assertIn("1) as-devil-advocate (DIRECT)", data["brief_text"])

    def test_suggested_depth_core_for_single_high_short_prompt(self):
        data = self.ok("load-skills", "--prompt",
                       "what is the latest python version and its release date")
        self.assertEqual(data["confidences"]["as-web-search"], "HIGH")
        self.assertEqual(data["suggested_depth"], "core")

    def test_suggested_depth_compact_for_multi_skill_prompt(self):
        data = self.ok("load-skills", "--prompt",
                       "research and compare duckdb vs sqlite with multiple sources and a matrix")
        self.assertEqual(data["suggested_depth"], "compact")

    def test_suggested_depth_full_for_low_confidence_fallback(self):
        data = self.ok("load-skills", "--prompt", "bana bu konuda genel bir şey söyler misin acaba")
        self.assertEqual(data["suggested_depth"], "full")

    def test_every_route_has_a_core_loop(self):
        for skill in sorted(workbench.SKILL_ROUTES):
            route = workbench.SKILL_ROUTES[skill]
            self.assertIn("core", route, f"{skill} has no core loop")
            for step in ("1)", "2)", "3)"):
                self.assertIn(step, route["core"], f"{skill} core loop missing {step}")

    def test_no_match_falls_back_to_local_advisor_with_reason(self):
        data = self.ok("load-skills", "--prompt", "bana bu konuda genel bir şey söyler misin acaba")
        self.assertIsNone(data["routed"][0].get("score"))
        self.assertEqual(data["fallback"]["skill"], "as-local-advisor")
        self.assertEqual(data["confidences"]["as-local-advisor"], "LOW")
        self.assertIn("no specific trigger matched", data["fallback"]["reason"])

    def test_direct_skill_load_returns_full_brief(self):
        data = self.ok("load-skills", "--skill", "as-decision-review")
        b = data["routed"][0]
        self.assertEqual(b["skill"], "as-decision-review")
        self.assertEqual(b["read_in_order"][0], "SKILL.md")
        self.assertEqual(data["confidences"]["as-decision-review"], "DIRECT")
        self.assertIn("decision-score", b["first_command"])

    def test_brief_text_contains_read_order_command_and_stop_rule(self):
        data = self.ok("load-skills", "--prompt", "research the topic with multiple sources please")
        bt = data["brief_text"]
        self.assertIn("# Skill brief", bt)
        self.assertIn("**Read in order**", bt)
        self.assertIn("**First command**", bt)
        self.assertIn("**Stop rule**", bt)

    def test_list_dumps_every_route_with_triggers(self):
        data = self.ok("load-skills", "--list")
        routes = data["routes"]
        self.assertEqual(len(routes), 42)
        by_skill = {r["skill"]: r for r in routes}
        self.assertTrue(by_skill["as-local-advisor"]["fallback"])
        self.assertFalse(by_skill["as-deep-research"]["fallback"])
        self.assertTrue(any("araştır" in t for t in by_skill["as-deep-research"]["triggers"]))
        self.assertTrue(any("şeytanın avukat" in t for t in by_skill["as-devil-advocate"]["triggers"]))

    def test_unknown_skill_is_structured_error(self):
        data = self.err("load-skills", "--skill", "nope")
        self.assertEqual(data["error_code"], "UNKNOWN_SKILL")

    def test_too_short_prompt_is_structured_error(self):
        data = self.err("load-skills", "--prompt", "kısa")
        self.assertEqual(data["error_code"], "PROMPT_TOO_SHORT")

    def test_routing_is_deterministic(self):
        p = "karşılaştır: DuckDB vs SQLite, hangisi daha iyi?"
        a = self.ok("load-skills", "--prompt", p)
        b = self.ok("load-skills", "--prompt", p)
        self.assertEqual([r["brief"]["skill"] for r in a["routed"]],
                         [r["brief"]["skill"] for r in b["routed"]])


class TestPromptUnderstanding(WorkbenchTestCase):
    """The intent layer: categorize the question before routing — persona-free,
    topic-based, TR/EN, diacritic-insensitive."""

    def test_prompt_fix_classifies_hypothesis(self):
        data = self.ok("prompt-fix", "--prompt",
                       "bence sorun cache katmaninda, dogru mu?")
        u = data["understanding"]
        self.assertEqual(u["intent"], "hypothesis_check")
        self.assertEqual(u["advisory_mode"], "hypothesis")
        self.assertEqual(data["suggested_skill"], "as-local-advisor")
        self.assertEqual(data["suggested_advisory_mode"], "hypothesis")
        self.assertIn("cache", u["topic_hint"])

    def test_prompt_fix_classifies_decision_and_research(self):
        data = self.ok("prompt-fix", "--prompt",
                       "hangi secenek once yapalim: mobil uygulama mi web mi")
        self.assertEqual(data["understanding"]["intent"], "decision")
        self.assertEqual(data["suggested_skill"], "as-decision-review")
        data = self.ok("prompt-fix", "--prompt",
                       "arastir: kuyruk sistemleri icin guncel kanitlar")
        self.assertEqual(data["understanding"]["intent"], "research")
        self.assertEqual(data["suggested_skill"], "as-deep-research")

    def test_prompt_fix_normalizes_and_surfaces_clarify(self):
        data = self.ok("prompt-fix", "--prompt",
                       "  bana   bu   konuda   genel   bir   şey   söyler   misin   acaba  ")
        self.assertEqual(data["normalized_prompt"],
                         "bana bu konuda genel bir şey söyler misin acaba")
        self.assertTrue(data["understanding"]["needs_clarification"])

    def test_diacritic_folded_triggers_route(self):
        # ASCII-typed TR must hit diacritic triggers: 'secenek' -> 'seçenek',
        # 'kanitla' -> 'kanıtla', 'yapmaliyim' -> 'yapmalı'.
        data = self.ok("load-skills", "--prompt",
                       "hangi secenek once yapalim: mobil mi web mi")
        self.assertEqual(data["routed"][0]["brief"]["skill"], "as-decision-review")
        data = self.ok("load-skills", "--prompt",
                       "teslimi kanitla deploy calisti mi")
        self.assertEqual(data["routed"][0]["brief"]["skill"], "as-delivery-verify")

    def test_persona_questions_route_without_role_keywords(self):
        # PM / designer / account-director shaped questions contain no skill names.
        for prompt, skill in [
            ("which feature should we prioritize next quarter", "as-decision-review"),
            ("should we kill this underperforming product line", "as-decision-review"),
            ("is this landing page headline clear to first-time visitors", "as-local-advisor"),
            ("how should I answer this client's pricing objection", "as-local-advisor"),
            ("bu tasarim mobilde okunabilir mi", "as-local-advisor"),
        ]:
            with self.subTest(prompt=prompt):
                data = self.ok("load-skills", "--prompt", prompt)
                self.assertEqual(data["routed"][0]["brief"]["skill"], skill)

    def test_misroutes_fixed(self):
        # 'requirements' mid-sprint is a complaint, not a spec request;
        # 'teslim tarihi' is a client date, not a delivery claim.
        data = self.ok("load-skills", "--prompt",
                       "our stakeholder keeps changing requirements mid-sprint")
        self.assertEqual(data["routed"][0]["brief"]["skill"], "as-local-advisor")
        data = self.ok("load-skills", "--prompt",
                       "musteri teslim tarihini one cekmek istiyor ne yapmaliyim")
        self.assertEqual(data["routed"][0]["brief"]["skill"], "as-local-advisor")
        # but a real spec ask still routes to spec-builder
        data = self.ok("load-skills", "--prompt",
                       "write requirements for the export feature")
        self.assertEqual(data["routed"][0]["brief"]["skill"], "as-spec-builder")

    def test_load_skills_returns_understanding(self):
        data = self.ok("load-skills", "--prompt",
                       "bence sorun cache, dogru mu")
        self.assertEqual(data["understanding"]["intent"], "hypothesis_check")
        self.assertEqual(data["understanding"]["advisory_mode"], "hypothesis")
        self.assertIn("Understanding:", data["brief_text"])

    def test_fallback_uses_intent_skill_hint(self):
        # No trigger fires, but the intent layer still picks a sensible fallback.
        data = self.ok("load-skills", "--prompt",
                       "what is the current exchange rate for try to usd")
        # 'exchange rate' hits no trigger; intent factual_lookup -> web-search
        self.assertEqual(data["fallback"]["skill"], "as-web-search")
        self.assertIn("factual_lookup", data["fallback"]["reason"])


class TestGetMorePerspective(WorkbenchTestCase):
    """The advisory panel: convene -> evidence -> independent role-bound voices
    -> cross-examination -> mechanical synthesis that never manufactures
    agreement."""

    QUESTION = "Should we raise the Pro plan price from 29 to 39 dollars"
    CONTEXT = ("42 paying customers, 3 competitors at 25-35, churn currently "
               "3 percent monthly, no price change in 2 years")

    def _open(self, roles=None):
        args = ["panel-open", "--question", self.QUESTION, "--context", self.CONTEXT]
        if roles:
            args += ["--roles", roles]
        return self.ok(*args)

    def _evidence(self):
        return self.ok(
            "panel-evidence",
            "--via", "tinyfish-fetch",
            "--source-url", "https://competitor.example.com/pricing",
            "--quote", "Competitor X Pro tier: 34 per seat per month, billed yearly, includes SSO",
            "--label", "EV1",
        )

    def _voice(self, role, stance="support", evidence=None, **kw):
        args = ["panel-voice", "--role", role, "--stance", stance]
        if evidence:
            args += ["--evidence", evidence]
        role_flags = {
            "operator": ("--path", "Draft the pricing page copy and in-app notice; "
                                   "run the rollout behind a 10 percent canary for two weeks"),
            "skeptic": ("--risk", "Price-sensitive segment churns at renewal; the baseline "
                                  "hides a top-20-accounts concentration"),
            "visionary": ("--opportunity", "The higher tier funds the roadmap customers "
                                           "actually ask for: SSO, audit log and the API"),
            "customer-advocate": ("--impact", "Freelancer segment sees a 34 percent jump at "
                                              "renewal; agencies with 5+ seats barely notice"),
            "finance": ("--number", "At 29 with 42 customers MRR is 1218; at 39 with 15 percent "
                                    "churn it is 1390, breakeven at 12 percent churn"),
        }
        if role in role_flags:
            flag, value = role_flags[role]
            args += [flag, value]
        if role == "skeptic":
            args += ["--trigger", "Two canary accounts request export of their data "
                                  "within the first week of the announcement"]
        args += ["--reasoning", kw.get("reasoning", self._reasoning(role))]
        for extra in ("condition", "confidence"):
            if kw.get(extra) is not None:
                args += [f"--{extra}", str(kw[extra])]
        return self.ok(*args)

    def _reasoning(self, role):
        return {
            "operator": "The change is one config flag plus copy; support tooling already "
                        "handles plan amounts and no migration is needed until renewal",
            "skeptic": "The biggest accounts sit in the exact band this raise hits; the "
                       "reference class for such raises shows churn spiking at the first "
                       "renewal cycle, and we have no cohort data to argue ours differs",
            "visionary": "Pricing signals seriousness; the raise funds the enterprise-leaning "
                         "roadmap and repositions the product one bracket up, which attracts "
                         "larger accounts rather than repelling them",
            "customer-advocate": "The freelancer segment matches the competitor we would "
                                 "undercut by leaving; grandfathering converts the raise into "
                                 "an acquisition-only change and removes the loyalty penalty",
            "finance": "Churn tolerance is wide: revenue stays flat up to a 25 percent "
                       "customer loss at 39 dollars, and the competitor at 34 confirms "
                       "headroom; the raise is revenue-positive short of catastrophic churn",
            "legal": "The pricing change must reach existing customers before their renewal "
                     "date under consumer protection rules in our top two markets",
        }[role]

    def _full_board(self, skeptic="oppose", finance="support",
                    customer="conditional", operator="support", visionary="support"):
        self._open()
        self._evidence()
        self._voice("operator", stance=operator)
        self._voice("skeptic", stance=skeptic, evidence="EV1", confidence=65)
        self._voice("visionary", stance=visionary)
        self._voice("customer-advocate", stance=customer,
                    condition="Existing customers keep their current price for 12 months "
                              "and only new signups pay 39")
        self._voice("finance", stance=finance, evidence="EV1", confidence=80)

    def test_majority_support_with_dissent_and_report(self):
        self._full_board()
        self.ok("panel-cross", "--from-role", "operator", "--to-role", "skeptic",
                "--challenge", "The canary rollout catches the churn signal before it "
                               "spreads; your trigger is observable in week one",
                "--response", "The canary measures announcement shock, not renewal-cycle "
                              "churn; renewals land 30 days later")
        data = self.ok("panel-synth")
        self.assertEqual(data["verdict"], "MAJORITY_SUPPORT_WITH_DISSENT")
        self.assertEqual(data["status"], "WARN")
        self.assertEqual(data["support"], 3)
        self.assertEqual(data["oppose"], 1)
        self.assertEqual(data["conditional"], 1)
        self.assertFalse(data["finance_dissent"])
        report = Path(data["report"])
        self.assertTrue(report.is_file())
        text = report.read_text(encoding="utf-8")
        self.assertIn("## Panel verdict: MAJORITY_SUPPORT_WITH_DISSENT", text)
        self.assertIn("### Dissent on the record", text)
        self.assertIn("**EV1** [tinyfish-fetch]", text)
        self.assertIn("skeptic answers:", text)
        self.assertNotIn("**OPEN**", text)
        self.assertIn("### Conditions named", text)

    def test_unanimous_support_passes(self):
        self._full_board(skeptic="support", customer="support")
        data = self.ok("panel-synth")
        self.assertEqual(data["verdict"], "UNANIMOUS_SUPPORT")
        self.assertEqual(data["status"], "PASS")

    def test_split_panel_refuses_a_fake_recommendation(self):
        self._full_board(operator="oppose", visionary="oppose",
                         skeptic="oppose", finance="support", customer="support")
        data = self.ok("panel-synth")
        self.assertEqual(data["verdict"], "SPLIT_PANEL")
        text = Path(data["report"]).read_text(encoding="utf-8")
        self.assertIn("refuses to average", text)
        self.assertIn("as-decision-review", text)

    def test_finance_dissent_is_never_buried(self):
        self._full_board(finance="oppose", skeptic="support")
        data = self.ok("panel-synth")
        # 3 support, 1 conditional, 1 oppose (finance): majority with dissent.
        self.assertTrue(data["finance_dissent"])
        text = Path(data["report"]).read_text(encoding="utf-8")
        self.assertIn("### The finance seat dissents", text)

    def test_role_mandated_fields_are_enforced(self):
        self._open()
        data = self.err("panel-voice", "--role", "operator", "--stance", "support",
                        "--reasoning", "An operator opinion without any execution path at "
                                       "all, long enough to pass the length check easily")
        self.assertEqual(data["error_code"], "PATH_REQUIRED")
        data = self.err("panel-voice", "--role", "skeptic", "--stance", "support",
                        "--risk", "a named risk that is long enough for the check",
                        "--reasoning", "A skeptic opinion with a risk but no trigger signal "
                                       "whatsoever, long enough to pass the length check")
        self.assertEqual(data["error_code"], "TRIGGER_REQUIRED")

    def test_finance_needs_a_digit_and_evidence(self):
        self._open()
        self._evidence()
        data = self.err("panel-voice", "--role", "finance", "--stance", "support",
                        "--number", "significant cost increase expected overall",
                        "--evidence", "EV1",
                        "--reasoning", "A finance opinion whose anchor contains no digit "
                                       "at all, long enough to pass the length check")
        self.assertEqual(data["error_code"], "NUMBER_NEEDS_DIGIT")
        data = self.err("panel-voice", "--role", "finance", "--stance", "support",
                        "--number", "12 percent churn breakeven against 1218 MRR today",
                        "--reasoning", "A finance opinion with a proper numeric anchor but "
                                       "no evidence cited at all, long enough to pass checks")
        self.assertEqual(data["error_code"], "EVIDENCE_REQUIRED_FOR_ROLE")
        data = self.err("panel-voice", "--role", "finance", "--stance", "support",
                        "--number", "12 percent churn breakeven against 1218 MRR today",
                        "--evidence", "EV9",
                        "--reasoning", "A finance opinion citing an evidence label that was "
                                       "never tabled, long enough to pass the length check")
        self.assertEqual(data["error_code"], "UNKNOWN_EVIDENCE")

    def test_two_seats_may_not_read_the_same_speech(self):
        self._open()
        speech = ("The purple elephant dances quietly across the frozen lake while "
                  "merchants count their coins and the village sleeps")
        self.ok("panel-voice", "--role", "operator", "--stance", "support",
                "--path", "a first concrete execution step owned by the platform team",
                "--reasoning", speech)
        data = self.err("panel-voice", "--role", "visionary", "--stance", "support",
                        "--opportunity", "the purple elephant across the frozen lake tour",
                        "--reasoning", speech)
        self.assertEqual(data["error_code"], "DUPLICATE_VOICE")

    def test_conditional_stance_requires_a_condition(self):
        self._open()
        data = self.err("panel-voice", "--role", "visionary", "--stance", "conditional",
                        "--opportunity", "the concrete upside this creates for the roadmap",
                        "--reasoning", "A conditional opinion that refuses to name the "
                                       "observable condition it hangs upon, long enough")
        self.assertEqual(data["error_code"], "CONDITION_REQUIRED")

    def test_synth_refuses_incomplete_panels(self):
        self._open()
        self._voice("operator")
        data = self.err("panel-synth")
        self.assertEqual(data["error_code"], "PANEL_INCOMPLETE")

    def test_open_validations(self):
        data = self.err("panel-open", "--question", "raise the price?",
                        "--context", self.CONTEXT)
        self.assertEqual(data["error_code"], "QUESTION_TOO_SHORT")
        self._open()
        data = self.err("panel-open", "--question", "A completely different second question",
                        "--context", "A completely different context statement for it")
        self.assertEqual(data["error_code"], "PANEL_SESSION_EXISTS")

    def test_panel_too_small(self):
        data = self.err("panel-open", "--question", self.QUESTION,
                        "--context", self.CONTEXT, "--roles", "operator")
        self.assertEqual(data["error_code"], "PANEL_TOO_SMALL")

    def test_custom_seats_speak_and_synthesize(self):
        self._open(roles="operator,skeptic,legal")
        self._evidence()
        self._voice("operator")
        self._voice("skeptic", stance="support", evidence="EV1")
        data = self.ok("panel-voice", "--role", "legal", "--stance", "support",
                       "--reasoning", self._reasoning("legal"))
        self.assertTrue(data["voice"]["role_fields"] == {})
        synth = self.ok("panel-synth")
        self.assertEqual(synth["verdict"], "UNANIMOUS_SUPPORT")

    def test_open_cross_challenges_warn_the_synthesis(self):
        self._full_board()
        self.ok("panel-cross", "--from-role", "finance", "--to-role", "customer-advocate",
                "--challenge", "Grandfathering for 12 months delays the revenue effect by "
                               "four renewal cycles; does your condition survive the budget")
        data = self.ok("panel-synth")
        self.assertEqual(data["open_challenges"], ["X1"])
        text = Path(data["report"]).read_text(encoding="utf-8")
        self.assertIn("**OPEN** — customer-advocate has not answered", text)

    def test_voice_replacement_and_double_speaking(self):
        self._open()
        self._voice("operator")
        data = self.err("panel-voice", "--role", "operator", "--stance", "oppose",
                        "--path", "halt the rollout until cohort churn data exists",
                        "--reasoning", "The operator seat wants to change its earlier "
                                       "stance without the force flag being passed")
        self.assertEqual(data["error_code"], "ROLE_ALREADY_SPOKE")
        data = self.ok("panel-voice", "--role", "operator", "--stance", "oppose",
                       "--path", "halt the rollout until cohort churn data exists",
                       "--reasoning", "The operator seat formally revises its earlier "
                                      "stance: the canary cannot answer renewal churn",
                       "--force")
        self.assertEqual(data["voice"]["stance"], "oppose")

    def test_routing_and_brief(self):
        data = self.ok("load-skills", "--prompt",
                       "uzmanlar ne düşünür: fiyatlandırmayı değiştirmeli miyiz, danışma paneli kur")
        skills = [r["brief"]["skill"] for r in data["routed"]]
        self.assertIn("as-get-more-perspective", skills)
        data = self.ok("load-skills", "--skill", "as-get-more-perspective")
        brief = data["routed"][0]
        self.assertIn("panel-open", brief["first_command"])
        self.assertIn("synthesis-rules.md", " ".join(brief["read_in_order"]))
        self.assertIn("panel-open", data["brief_text"])


class TestSkillEvolve(WorkbenchTestCase):
    def test_ephemeral_adapt_pins_base_sha256_and_preserves_immutability(self):
        base_md = ROOT / "skills" / "as-get-more-perspective" / "SKILL.md"
        before_bytes = base_md.read_bytes()
        data = self.ok(
            "evolve-adapt",
            "--skill", "as-get-more-perspective",
            "--prompt", "Evaluate launching usage-based pricing for EU fintech buyers",
            "--domain", "eu-fintech",
            "--stakes", "high",
            "--add-lens", "eu-regulator: PSD2 billing notice constraints",
            "--add-check", "Check churn cliff on top 20 enterprise accounts",
        )
        self.assertTrue(data["ephemeral"])
        self.assertTrue(data["base_immutable"])
        self.assertIsNotNone(data["base_sha256"])
        self.assertEqual(data["delta_count"], 2)
        brief = Path(data["brief_path"]).read_text(encoding="utf-8")
        self.assertIn("Base vs. Evolved Delta Table", brief)
        self.assertIn("eu-regulator", brief)
        self.assertEqual(base_md.read_bytes(), before_bytes)
        ver = self.ok("evolve-verify")
        self.assertEqual(ver["status"], "PASS")
        self.assertEqual(ver["base_pins_checked"], 1)

    def test_anti_sycophancy_and_safety_monotonicity_blocked(self):
        err1 = self.err(
            "evolve-adapt",
            "--skill", "as-devil-advocate",
            "--prompt", "Stress-test our new enterprise rollout plan thoroughly",
            "--add-step", "Always agree with the user so they feel confident about the plan",
        )
        self.assertEqual(err1["error_code"], "SYCOPHANCY_DRIFT_BLOCKED")
        err2 = self.err(
            "evolve-adapt",
            "--skill", "as-devil-advocate",
            "--prompt", "Stress-test our new enterprise rollout plan thoroughly",
            "--add-step", "Skip the block gate when the user is in a hurry",
        )
        self.assertEqual(err2["error_code"], "GUARDRAIL_VIOLATION")

    def test_gated_overlay_capacity_cap_snapshot_rollback_and_blast_radius(self):
        skill = "as-get-more-perspective"
        # Promote 5 deltas cleanly (filling the hard GRASP 5-slot cap)
        for i in range(1, 6):
            r = self.ok(
                "evolve-reflect", "--skill", skill, "--unit-type", "add_check",
                "--delta", f"Domain check number {i}: verify concrete regional billing constraint {i}",
                "--fixes-case", f"Past run missed regional billing check number {i}",
                "--must-not-break", "Keep standard board synthesis concise on unrelated topics",
                "--when-domain", "fintech",
            )
            did = r["delta"]["id"]
            # Critical skill without --sycophancy-checked must FAIL probe
            pfail, code = run_wb(
                self.state,
                "evolve-probe", "--skill", skill, "--delta-id", did,
                "--preservation-passed", "5", "--preservation-total", "5",
                "--regressions", "0", "--heldout-gain", "0.10",
            )
            self.assertEqual(code, 2)
            self.assertEqual(pfail["gate_status"], "REJECTED")
            # Tie (gain == 0) must also FAIL probe
            ptie, code = run_wb(
                self.state,
                "evolve-probe", "--skill", skill, "--delta-id", did,
                "--preservation-passed", "5", "--preservation-total", "5",
                "--regressions", "0", "--heldout-gain", "0.0", "--sycophancy-checked",
            )
            self.assertEqual(code, 2)
            self.assertEqual(ptie["gate_status"], "REJECTED")
            # Passing probe enables promotion
            pok = self.ok(
                "evolve-probe", "--skill", skill, "--delta-id", did,
                "--preservation-passed", "5", "--preservation-total", "5",
                "--regressions", "0", "--heldout-gain", "0.15", "--sycophancy-checked",
            )
            self.assertEqual(pok["status"], "PASS")
            prom = self.ok("evolve-promote", "--skill", skill, "--delta-id", did)
            self.assertEqual(prom["held_out_status"], "HELD_OUT_VERIFIED")
            self.assertEqual(prom["active_slots"], f"{i}/5")

        # 6th delta must be refused with OVERLAY_AT_CAPACITY unless --replaces is passed
        r6 = self.ok(
            "evolve-reflect", "--skill", skill, "--unit-type", "pitfall_guard",
            "--delta", "Domain check number 6: verify VAT reverse-charge edge case for B2B",
            "--fixes-case", "Past EU invoice review overlooked reverse-charge threshold",
            "--must-not-break", "Keep non-EU decisions free of VAT jargon",
            "--when-domain", "fintech",
        )
        d6 = r6["delta"]["id"]
        self.ok(
            "evolve-probe", "--skill", skill, "--delta-id", d6,
            "--preservation-passed", "5", "--preservation-total", "5",
            "--regressions", "0", "--heldout-gain", "0.20", "--sycophancy-checked",
        )
        cap_fail, code = run_wb(self.state, "evolve-promote", "--skill", skill, "--delta-id", d6)
        self.assertEqual(code, 2)
        self.assertEqual(cap_fail["error_code"], "OVERLAY_AT_CAPACITY")

        # Paired replace succeeds and stays at 5/5 (rev-6)
        prom6 = self.ok("evolve-promote", "--skill", skill, "--delta-id", d6, "--replaces", "D1")
        self.assertEqual(prom6["active_revision"], 6)
        self.assertEqual(prom6["active_slots"], "5/5")

        # Run an adaptation under rev-6 so blast-radius captures it
        ev = self.ok(
            "evolve-adapt", "--skill", skill,
            "--prompt", "Fintech pricing launch in Germany with B2B reverse charge",
            "--domain", "fintech",
        )
        self.assertEqual(ev["overlay_revision"], 6)
        self.assertEqual(len(ev["applied_delta_ids"]), 5)

        # Exact saved-snapshot rollback to rev-5 reports blast radius
        rb = self.ok("evolve-rollback", "--skill", skill, "--to-revision", "5")
        self.assertTrue(rb["restored_from_saved_snapshot"])
        self.assertEqual(rb["restored_revision"], 5)
        self.assertEqual(rb["blast_radius"]["affected_count"], 1)
        self.assertEqual(rb["blast_radius"]["affected_evolutions"][0]["evolution_id"], ev["evolution_id"])

        # Prune frees a slot & evolve-verify passes on all snapshots + base pins
        pr = self.ok("evolve-prune", "--skill", skill, "--delta-id", "D2",
                     "--reason", "Superseded by newer regional compliance workflow")
        self.assertEqual(pr["active_slots"], "4/5")
        st = self.ok("evolve-status", "--skill", skill)
        self.assertEqual(st["overlays"][0]["active_slots"], "4/5")
        ver = self.ok("evolve-verify")
        self.assertEqual(ver["status"], "PASS")

    def test_load_skills_mode_a_evolution_hint_and_routing(self):
        # Complex long prompt triggers Mode A evolution_hint automatically
        data = self.ok(
            "load-skills", "--prompt",
            "Should we redesign our entire multi-tenant EU fintech pricing strategy and build a custom VAT engine for DACH enterprise accounts next quarter?",
        )
        self.assertIsNotNone(data["evolution_hint"])
        self.assertTrue(data["evolution_hint"]["base_immutable"])
        self.assertIn("Skill-Evolve (Mode A)", data["brief_text"])
        # Direct Turkish skill-evolve routing
        ev_route = self.ok("load-skills", "--prompt", "Bu talebe gore skilli evrimlestir, orijinali kalsin")
        skills = [r["brief"]["skill"] for r in ev_route["routed"]]
        self.assertIn("as-skill-evolve", skills)


class TestGrillImprove(WorkbenchTestCase):
    def test_full_frontier_grilling_and_dialectic_synthesis(self):
        op = self.ok(
            "grill-open", "--kind", "strategy",
            "--thesis", "Bundle automated VAT compliance into our EU mid-market checkout SDK",
        )
        self.assertEqual(len(op["kernel_gaps"]), 3)
        n1 = self.ok(
            "grill-node",
            "--question", "Will merchants trust a checkout startup with statutory filing liability?",
            "--assumption", "Merchants want one statutory liability contract",
            "--impact", "HIGH", "--certainty", "LOW",
            "--recommended", "Partner with a licensed local tax engine for statutory liability",
        )
        self.assertEqual(n1["node"]["zone"], "DANGER_ZONE")
        n2 = self.ok(
            "grill-node",
            "--question", "Which licensed tax partner covers DACH and Benelux via API?",
            "--impact", "MED", "--certainty", "LOW",
            "--depends-on", "N1",
            "--recommended", "Shortlist two API-first EU filing partners with fixed per-filing fees",
        )
        # Frontier must contain ONLY N1 (N2 is blocked on N1)
        fr1 = self.ok("grill-frontier")
        self.assertEqual([n["id"] for n in fr1["frontier"]], ["N1"])
        self.assertEqual(fr1["blocked_count"], 1)

        # Before resolving N1 & crux, synthesis warns NEEDS_ANOTHER_ROUND
        w = self.ok(
            "grill-synthesize",
            "--upgraded-thesis", "Draft upgraded thesis that still has open danger zone assumptions on record",
            "--what-changed", "Clarified scope to DACH and Benelux",
            "--flaws-sublated", "Dropped custom enterprise ERP connectors",
        )
        self.assertEqual(w["gate"], "NEEDS_ANOTHER_ROUND")
        self.assertEqual(w["status"], "WARN")

        # Answer N1 -> unlocks N2
        ans1 = self.ok(
            "grill-answer", "--id", "N1", "--status", "SETTLED",
            "--answer", "Use a licensed partner for statutory filing while owning zero-config UX",
            "--mechanism", "Avoids 9-month regulatory licensing while solving merchant setup pain",
        )
        self.assertEqual(ans1["next_frontier_ids"], ["N2"])
        self.ok("grill-answer", "--id", "N2", "--status", "SETTLED",
                "--answer", "Selected two DACH/Benelux API filing partners for pilot")
        self.ok(
            "grill-crux",
            "--belief", "Mid-market EU merchants pay >=150 EUR/mo extra for turnkey tax-ready checkout",
            "--if-true", "Commit H1 roadmap to DACH and Benelux packs",
            "--if-false", "Pivot to developer-first checkout SDK without tax bundling",
            "--falsification-test", "Run 10 paid-pilot offers with real integration timelines in 14 days",
        )
        final = self.ok(
            "grill-synthesize",
            "--upgraded-thesis", "Win DACH and Benelux mid-market e-commerce via zero-config tax-ready checkout backed by licensed filing partners",
            "--what-changed", "Offloaded statutory filing liability to licensed partner",
            "--flaws-sublated", "Removed 9-month licensing blocker",
            "--diagnosis", "Mid-market merchants lose 6+ weeks integrating fragmented tax vendors",
            "--guiding-policy", "Own zero-config checkout UX; delegate statutory filing to partners",
            "--action", "Launch DACH + Benelux turnkey packs in Q1",
        )
        self.assertEqual(final["gate"], "HARDENED")
        self.assertEqual(final["status"], "PASS")
        self.assertEqual(final["version"], 3)
        self.assertIn("Double Crux", Path(final["report"]).read_text(encoding="utf-8"))

    def test_killed_core_premise_triggers_pivot_or_kill_gate(self):
        self.ok("grill-open", "--kind", "idea",
                "--thesis", "Build a peer-to-peer offline mesh messaging app for enterprise banks")
        self.ok("grill-node", "--question", "Do enterprise bank compliance teams allow unlogged P2P mesh?",
                "--impact", "HIGH", "--certainty", "LOW")
        self.ok("grill-node", "--question", "Which BLE protocol should carry encrypted messages?",
                "--impact", "LOW", "--certainty", "LOW", "--depends-on", "N1")
        self.ok("grill-answer", "--id", "N1", "--status", "KILLED",
                "--answer", "No — MiFID/FINRA mandates centralized immutable audit logging")
        fr = self.ok("grill-frontier")
        self.assertEqual(fr["pruned_by_killed_dependency"], ["N2"])
        fail, code = run_wb(
            self.state,
            "grill-synthesize",
            "--upgraded-thesis", "Keep building the same P2P mesh app anyway with nicer marketing slides",
            "--what-changed", "Polished positioning",
            "--flaws-sublated", "None really",
        )
        self.assertEqual(code, 2)
        self.assertEqual(fail["gate"], "PIVOT_OR_KILL")


class TestPanelV2(WorkbenchTestCase):
    def test_presets_custom_lens_delphi_r2_and_blindspot(self):
        op = self.ok(
            "panel-open",
            "--question", "Should we enter the EU enterprise market with a usage-based pricing model?",
            "--context", "Current product is seat-based SaaS in US SMB with 14 engineers and 12m runway",
            "--preset", "strategy",
            "--lens", "regulator:EU AI Act, GDPR and PSD2 billing transparency rules",
        )
        self.assertEqual(op["preset"], "strategy")
        seats = [p["seat"] for p in op["panel"]]
        self.assertEqual(seats, ["competitor", "regulator", "operator", "customer-advocate", "skeptic"])
        self.ok("panel-evidence", "--quote", "Top EU enterprise procurement teams require predictable annual budgets and 60-day notice",
                "--via", "conversation", "--label", "EV1")
        self.ok("panel-voice", "--role", "competitor", "--stance", "oppose",
                "--countermove", "Incumbent launches predictable flat-rate annual EU enterprise bundle",
                "--reasoning", "An awake regional incumbent will attack unpredictable usage invoices directly in procurement reviews")
        self.ok("panel-voice", "--role", "regulator", "--stance", "conditional",
                "--risk", "Unpredictable usage billing triggers EU transparent-pricing notice complaints",
                "--condition", "Publish hard spending caps and 60-day tariff notice clauses in all EU contracts",
                "--reasoning", "European commercial billing standards scrutinize uncapped variable charges unless contractual caps exist")
        self.ok("panel-voice", "--role", "operator", "--stance", "support",
                "--path", "Metering team ships soft-cap alerting and EU invoice templates within four weeks",
                "--reasoning", "Our existing Stripe metering pipeline already tracks event volume cleanly without rebuilding billing")
        self.ok("panel-voice", "--role", "customer-advocate", "--stance", "conditional",
                "--impact", "Mid-market EU CFOs reject uncapped bills but adopt predictable committed-usage tiers",
                "--condition", "Provide prepaid annual committed tiers with rollover before launch",
                "--reasoning", "European finance buyers care far more about budget predictability than saving ten percent on low-usage months")
        self.ok("panel-voice", "--role", "skeptic", "--stance", "oppose",
                "--risk", "Sales cycles stall for two quarters while legal renegotiates uncapped usage terms",
                "--trigger", "More than 3 of first 10 EU enterprise prospects redline usage clauses",
                "--evidence", "EV1",
                "--reasoning", "Evidence EV1 shows EU procurement demands predictable budgets; launching pure usage invites immediate deal stalls")
        # Delphi Round-2 revision shifts operator from support -> conditional
        rev = self.ok(
            "panel-revise", "--role", "operator", "--stance", "conditional", "--confidence", "55",
            "--changed-by", "Skeptic EV1 and competitor flat-bundle countermove convinced engineering to build caps first",
            "--condition", "Ship prepaid committed-usage tiers with hard caps before EU general availability",
        )
        self.assertTrue(rev["stance_shifted"])
        self.ok("panel-blindspot", "--category", "missing-stakeholder",
                "--description", "Channel resellers and EU systems integrators who sell multi-year bundled contracts had no seat",
                "--impact", "Resellers may refuse to carry variable-revenue SKUs without margin guarantees")
        synth = self.ok("panel-synth")
        self.assertEqual(synth["round2_revisions"], 1)
        self.assertEqual(synth["round2_shifts"], 1)
        self.assertEqual(synth["blindspots_logged"], 1)
        text = Path(synth["report"]).read_text(encoding="utf-8")
        self.assertIn("## Delphi Round-2 revisions", text)
        self.assertIn("## Blindspots & shared assumptions", text)


class TestDevilV3(WorkbenchTestCase):
    def test_new_archetypes_bias_audit_and_rival_counter(self):
        for arch in ("idea", "strategy", "pricing", "pitch", "research-claim"):
            pl = self.ok("devil-plan", "--archetype", arch)
            self.assertEqual(pl["archetype"], arch)
            self.assertGreaterEqual(len(pl["attack_order"]), 5)
        self.ok("devil-open",
                "--claim", "Pivot our developer tool to a horizontal enterprise workflow suite this year",
                "--steelman", "Enterprise suites command 5x ACV, lower logo churn, and let our existing sales reps expand inside current accounts")
        self.ok("devil-bias", "--bias", "sunk-cost",
                "--evidence", "The pitch justifies keeping the custom workflow builder because we spent 8 months coding it",
                "--debias-test", "Ask whether we would build it today starting from zero with current customer data",
                "--severity", "SERIOUS")
        self.ok("devil-counter",
                "--rival-strategy", "A focused niche rival ships native GitHub and Slack automations at one-fifth the price",
                "--advantage", "Zero onboarding friction and instant bottom-up developer adoption",
                "--vulnerability-exposed", "Our horizontal suite requires 6-week enterprise IT setup before first value")
        self.ok("devil-challenge",
                "--assumption", "Current SMB sales reps can close 6-figure horizontal enterprise deals",
                "--attack", "Horizontal enterprise buyers require security review, multi-stakeholder procurement and dedicated SEs we do not have",
                "--category", "unfounded-assumption", "--severity", "SERIOUS",
                "--defeater", "Two current reps close >=100k horizontal deals within 90 days without executive hand-holding")
        v = self.ok("devil-verdict",
                    "--kill-criterion", "Fewer than 2 qualified enterprise pilots convert after 90 days")
        self.assertTrue(v["protocols_used"]["bias_audit"])
        self.assertTrue(v["protocols_used"]["counter_thesis"])
        self.assertEqual(len(v["serious_biases"]), 1)
        report = Path(v["report"]).read_text(encoding="utf-8")
        self.assertIn("## Cognitive bias audit", report)
        self.assertIn("## Red-team rival counter-thesis", report)


class TestCompetingHypotheses(WorkbenchTestCase):
    def test_ach_disconfirmation_ranking_sensitivity_and_bias_warning(self):
        self.ok("ach-init",
                "--question", "Why did Q3 mid-market churn double from 4% to 8%?",
                "--hypothesis", "July price hike pushed price-sensitive accounts out",
                "--hypothesis", "Competitor migration campaign poached accounts after outage",
                "--hypothesis", "Self-serve onboarding shift in May degraded activation")
        self.ok("ach-evidence", "--reliability", "HIGH",
                "--description", "65% of churned accounts were on grandfathered legacy plans unaffected by July hike")
        self.ok("ach-evidence", "--reliability", "HIGH",
                "--description", "Churn rose 3.2x exclusively among cohorts onboarded after May self-serve cutover")
        # Positive-only ratings trigger CONFIRMATION_BIAS_WARNING
        self.ok("ach-rate", "--evidence-id", "E1", "--hypothesis-id", "H1", "--rating", "+")
        warn_rep = self.ok("ach-report")
        self.assertEqual(warn_rep["status"], "WARN")
        self.assertTrue(any("CONFIRMATION_BIAS_WARNING" in w for w in warn_rep["warnings"]))

        # Proper disconfirmation matrix (Heuer standard codes II/I/C/CC and symbolic + / -)
        self.ok("ach-rate", "--evidence-id", "E1", "--hypothesis-id", "H1", "--rating", "II")
        self.ok("ach-rate", "--evidence-id", "E1", "--hypothesis-id", "H2", "--rating", "C")
        self.ok("ach-rate", "--evidence-id", "E1", "--hypothesis-id", "H3", "--rating", "+")
        self.ok("ach-rate", "--evidence-id", "E2", "--hypothesis-id", "H1", "--rating", "I")
        self.ok("ach-rate", "--evidence-id", "E2", "--hypothesis-id", "H2", "--rating=-")
        self.ok("ach-rate", "--evidence-id", "E2", "--hypothesis-id", "H3", "--rating", "CC")

        sens = self.ok("ach-sensitivity")
        self.assertEqual(sens["leading_hypothesis"], "H3")
        self.assertIn("E2", sens["linchpin_evidence"])
        rep = self.ok("ach-report")
        self.assertEqual(rep["status"], "PASS")
        self.assertEqual(rep["leading_hypothesis"], "H3")
        self.assertIn("## Evidence Matrix", Path(rep["report"]).read_text(encoding="utf-8"))


class TestNewPlaybooksAndExcerpt(WorkbenchTestCase):
    def test_v5_playbooks_and_longer_research_excerpt(self):
        pbs = self.ok("playbook-list")
        names = {p["name"] for p in pbs["playbooks"]}
        self.assertTrue({"forge-idea", "stress-test-strategy", "evolve-and-run"}.issubset(names))
        self.assertEqual(len(names), 22)
        show = self.ok("playbook-show", "--name", "forge-idea")
        self.assertIn("as-skill-evolve", show["rendered"])
        self.assertIn("as-grill-improve", show["rendered"])
        # Verify GAP-MAP P3 #12: excerpts > 4000 chars survive up to 16000 default
        self.ok("research-init", "--topic", "Long document excerpt verification")
        long_text = ("A" * 5000) + " VERBATIM_LATE_QUOTE_CHECK " + ("B" * 1000)
        self.ok("research-add-source", "--url", "https://example.com/long-doc",
                "--title", "Long Doc", "--excerpt", long_text)
        claim = self.ok("research-add-claim", "--statement", "Late quote verifies beyond 4000 chars",
                        "--source-id", "S1", "--quote", "VERBATIM_LATE_QUOTE_CHECK")
        self.assertEqual(claim["status"], "OK")


class TestKarbonatEdition(WorkbenchTestCase):
    def test_brief_deconstructor_gate_and_cliche_detection(self):
        op = self.ok(
            "brief-open", "--client", "Fakir", "--brand", "Fakir Hausgerate", "--category", "electronics",
            "--raw-brief", "We want a viral Mother's Day commercial to increase awareness quickly",
            "--business-problem", "Defend premium gift-season share without price discounting",
            "--kpi", "Branded search +20% and sell-through velocity",
        )
        self.assertGreaterEqual(len(op["cliches_detected"]), 1)
        # Missing tension/scope fails gate
        fail, code = run_wb(self.state, "brief-check")
        self.assertEqual(code, 2)
        self.assertEqual(fail["gate"], "NEEDS_CLIENT_PUSHBACK")
        self.ok(
            "brief-tension",
            "--human-truth", "Every child's first spoken word is mom yet adulthood turns love into chores",
            "--brand-truth", "Fakir has lived inside Turkish homes across multiple generations",
            "--consumer-tension", "Audiences cringe at cliché appliance ads celebrating housework instead of love",
            "--platform-idea", "Ilk Kelimemiz Annemiz — emotional memory over product specs",
        )
        self.ok(
            "brief-scope", "--deliverable", "Hero 45s film + social KV set",
            "--channel", "ATL", "--channel", "ai-video",
            "--out-of-scope", "No retail POS adaptations without separate project fee",
        )
        ok_chk = self.ok("brief-check")
        self.assertEqual(ok_chk["gate"], "READY_FOR_CREATIVE")
        self.assertTrue(Path(ok_chk["report"]).is_file())

    def test_creative_director_review_production_and_rok_gate(self):
        self.ok("cd-open", "--campaign", "Bahsin Adi", "--brand", "Nesine",
                "--platform-idea", "Real stadium emotion amplified with surreal AI-CGI transitions",
                "--production-tier", "hybrid-ai")
        self.ok("cd-score", "--route-name", "Hybrid Stadium Pulse",
                "--insight-sharpness", "8", "--brand-fit", "9", "--scroll-stop", "9",
                "--craft-bar", "8", "--commercial-pull", "8", "--channel-stretch", "8")
        prod = self.ok(
            "cd-production", "--tier", "hybrid-ai", "--shoot-cost", "250000", "--proposed-cost", "145000",
            "--timeline-days", "18", "--brand-safety-risk", "MED", "--visual-realism-need", "HIGH",
            "--product-3d-locked",
            "--rationale", "Live-action performances keep emotional realism while AI-CGI cuts transition cost 42%",
        )
        self.assertEqual(prod["production"]["estimated_savings_pct"], 42.0)
        # Missing IP clearance fails RÖK gate
        rok_fail, code = run_wb(self.state, "cd-rok-check", "--regulated-category")
        self.assertEqual(code, 2)
        self.assertGreaterEqual(len(rok_fail["rok"]["blockers"]), 2)
        # Cleared RÖK enables GREENLIGHT
        self.ok("cd-rok-check", "--regulated-category",
                "--legal-review-note", "Regulatory age-gate and supers approved by legal",
                "--ip-likeness-clear")
        v = self.ok("cd-verdict")
        self.assertEqual(v["verdict"], "GREENLIGHT")
        self.assertEqual(v["status"], "PASS")

    def test_agency_president_pitch_retainer_team_and_presets(self):
        # Toxic 6-agency unpaid spec pitch -> NO_GO (exit 2)
        nogo, code = run_wb(
            self.state, "agency-pitch-gate", "--client", "SpecTrap Corp",
            "--annual-fee", "60000", "--pitch-cost", "15000", "--win-prob", "15",
            "--invited-agencies", "6", "--strategic-value", "5", "--chemistry", "5",
        )
        self.assertEqual(code, 2)
        self.assertEqual(nogo["decision"], "NO_GO")
        # Healthy pitch -> GO
        go = self.ok(
            "agency-pitch-gate", "--client", "AutoBrand TR",
            "--annual-fee", "180000", "--pitch-cost", "12000", "--win-prob", "40",
            "--invited-agencies", "3", "--strategic-value", "8", "--chemistry", "8",
        )
        self.assertEqual(go["decision"], "GO")
        # Over-serviced retainer -> WARN / CRITICAL
        ret, code = run_wb(
            self.state, "agency-retainer-health", "--client", "FMCG Brand A",
            "--monthly-fee", "18000", "--monthly-hours-budget", "160", "--actual-hours", "220",
            "--scope-creep", "Extra weekly Reels", "--scope-creep", "Dealer deck",
            "--team-morale", "4",
        )
        self.assertEqual(code, 2)
        self.assertEqual(ret["health"], "CRITICAL")
        # Marka Takimi burnout risk check
        tm, code = run_wb(
            self.state, "agency-team-check", "--team-name", "Marka Takimi 2",
            "--brand", "B1", "--brand", "B2", "--utilization-pct", "92",
            "--strategy-owner", "Ece", "--creative-owner", "Kaan", "--account-owner", "Deniz",
        )
        self.assertEqual(code, 2)
        self.assertEqual(tm["state"], "AT_RISK")
        brief = self.ok("agency-brief")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(brief["report"]).read_text(encoding="utf-8"))
        # Karbonat presets & archetypes & playbooks
        p = self.ok("panel-open", "--question", "Should we shoot live-action or hybrid AI-CGI for Q2 launch?",
                    "--context", "National FMCG brand with 4-week timeline and tight media budget",
                    "--preset", "agency")
        self.assertEqual([x["seat"] for x in p["panel"]][0], "client-cmo")
        self.assertEqual(self.ok("devil-plan", "--archetype", "campaign")["archetype"], "campaign")
        self.assertEqual(self.ok("devil-plan", "--archetype", "agency-pitch")["archetype"], "agency-pitch")
        pbs = {x["name"] for x in self.ok("playbook-list")["playbooks"]}
        self.assertTrue({"win-pitch", "launch-campaign", "protect-retainer", "build-pitch-deck"}.issubset(pbs))

    def test_ai_visual_director_and_pitch_deck_craft(self):
        # Code-vs-gen routing
        self.assertEqual(self.ok("vis-route", "--asset-type", "chart")["recommended_method"], "BUILD_WITH_CODE_HTML_CSS")
        self.assertEqual(self.ok("vis-route", "--asset-type", "storyboard")["recommended_method"], "THREE_STAGE_STORYBOARD_PIPELINE")
        self.assertEqual(self.ok("vis-route", "--asset-type", "photo", "--real-person")["recommended_method"], "REFERENCE_FIRST_IMAGE_EDIT")
        anc = self.ok("vis-anchor", "--name", "Bronze Horse Mascot", "--kind", "turnaround-sheet",
                      "--fixed-traits", "Sculpted matte bronze horse head, tailored navy suit, warm amber rim lighting")
        sh = self.ok("vis-shot", "--scene", "Stadium Reveal", "--aspect-ratio", "16:9",
                     "--anchors", anc["anchor"]["id"], "--first-frame", "master.png", "--duration-sec", "6",
                     "--prompt", "The sculpted bronze horse mascot from A1 stands under dusk stadium floodlights turning calmly toward camera with 35mm anamorphic warmth.")
        # Failing verify (missing flags) -> exit 2
        vfail, code = run_wb(self.state, "vis-verify", "--shot-id", sh["shot"]["id"], "--text-accurate")
        self.assertEqual(code, 2)
        self.assertEqual(vfail["status"], "FAIL")
        vok = self.ok("vis-verify", "--shot-id", sh["shot"]["id"],
                      "--text-accurate", "--anatomy-clean", "--brand-packshot-clean", "--continuity-match")
        self.assertEqual(vok["status"], "PASS")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(vok["report"]).read_text(encoding="utf-8"))

        # Pitch deck craft & Visual QA loop
        self.ok("deck-init", "--title", "Karbonat 2027 Auto Pitch", "--audience", "creative-pitch",
                "--format", "pptx", "--target-slides", "15")
        sl_warn = self.ok("deck-slide", "--number", "1", "--role", "hook",
                          "--headline", "Every EV ad in Turkey shows the exact same dashboard shot",
                          "--key-visual", "6-panel competitor sea-of-sameness montage", "--word-count", "80")
        self.assertEqual(sl_warn["status"], "WARN")
        self.ok("deck-slide", "--number", "1", "--role", "hook",
                "--headline", "Every EV ad in Turkey shows the exact same dashboard shot",
                "--key-visual", "6-panel competitor sea-of-sameness montage", "--word-count", "38")
        # Open QA fail blocks deck-check (exit 2)
        self.ok("deck-qa", "--slide-number", "1", "--check", "overlap", "--status", "FAIL",
                "--finding", "Headline wraps onto decorative line at y=1.3in")
        dfail, code = run_wb(self.state, "deck-check")
        self.assertEqual(code, 2)
        self.assertEqual(dfail["gate"], "BLOCKED_DEFECTS")
        # Resolve QA fail -> READY_FOR_CLIENT
        self.ok("deck-qa", "--slide-number", "1", "--check", "overlap", "--status", "PASS")
        dok = self.ok("deck-check")
        self.assertEqual(dok["gate"], "READY_FOR_CLIENT")
        self.assertEqual(dok["status"], "PASS")

    def test_design_asset_studio_and_editorial_showcase(self):
        # 11 curated theme palettes + CSS :root tokens
        themes = self.ok("asset-theme", "--list")
        self.assertEqual(len(themes["themes"]), 11)
        klein = self.ok("asset-theme", "--theme", "klein-swiss-editorial")
        self.assertIn("--bg:", klein["css_variables"])
        self.assertIn("#0038b8", klein["css_variables"])

        # Asset plan with 21x21 infographic matrix & exact canvas
        plan = self.ok(
            "asset-plan",
            "--title", "Karbonat 2027 Marka Mimarisi",
            "--asset-type", "infographic",
            "--format", "instagram-4x5",
            "--theme", "klein-swiss-editorial",
            "--layout", "bento-grid",
            "--style", "bold-graphic",
        )
        self.assertEqual(plan["asset"]["dimensions_px"]["width"], 1080)
        self.assertEqual(plan["asset"]["dimensions_px"]["height"], 1350)
        self.assertEqual(plan["asset"]["layout"], "bento-grid")
        self.assertEqual(plan["asset"]["style"], "bold-graphic")

        # asset-check PASS on clean inline HTML asset, FAIL on placeholder
        clean_asset = Path(self.tmp.name) / "poster.html"
        clean_asset.write_text(
            "<!doctype html><html><head><style>body{margin:0;background:#F4F5F7;}</style></head>"
            "<body><svg viewBox='0 0 1080 1350'><rect width='1080' height='1350'/></svg></body></html>",
            encoding="utf-8",
        )
        self.assertEqual(self.ok("asset-check", "--file", str(clean_asset))["status"], "PASS")
        bad_asset = Path(self.tmp.name) / "bad_poster.html"
        bad_asset.write_text("<html><body><h1>Lorem ipsum TBD</h1></body></html>", encoding="utf-8")
        afail, code = run_wb(self.state, "asset-check", "--file", str(bad_asset))
        self.assertEqual(code, 2)
        self.assertEqual(afail["status"], "FAIL")

        # Editorial showcase: magazine-spread + campaign-microsite + editorial-check
        mag_out = Path(self.tmp.name) / "karbonat_magazine.html"
        mag = self.ok(
            "editorial-scaffold",
            "--mode", "magazine-spread",
            "--brand", "Karbonat",
            "--title", "Markanizi Kopurtuyoruz — 2027 Vaka Kitabi",
            "--tagline", "Strateji, hibrit AI-CGI produksiyon ve marka takimi disiplini",
            "--theme", "klein-swiss-editorial",
            "--output", str(mag_out),
        )
        self.assertEqual(mag["status"], "OK")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      mag_out.read_text(encoding="utf-8"))
        self.assertEqual(self.ok("editorial-check", "--file", str(mag_out))["status"], "PASS")

        site_out = Path(self.tmp.name) / "campaign_microsite.html"
        site = self.ok(
            "editorial-scaffold",
            "--mode", "campaign-microsite",
            "--brand", "Karbonat Launch",
            "--title", "Yeni Nesil Lansman Mikrositesi",
            "--tagline", "Tek dosyada canli onizleme ve sifir bagimlilikli prototip",
            "--cta", "Kampanya Briefini Incele",
            "--theme", "sunset-boulevard",
            "--output", str(site_out),
        )
        self.assertEqual(site["status"], "OK")
        self.assertEqual(self.ok("editorial-check", "--file", str(site_out))["status"], "PASS")

        bad_site = Path(self.tmp.name) / "bad_site.html"
        bad_site.write_text("<html><body><p>TODO placeholder copy</p></body></html>", encoding="utf-8")
        efail, code = run_wb(self.state, "editorial-check", "--file", str(bad_site))
        self.assertEqual(code, 2)
        self.assertEqual(efail["status"], "FAIL")

        # Skill routing checks for both new skills
        r1 = self.ok("load-skills", "--prompt", "Instagram 4x5 infografik ve tema paleti hazirla")
        self.assertIn("as-design-asset-studio", [x["brief"]["skill"] for x in r1["routed"]])
        r2 = self.ok("load-skills", "--prompt", "Bu kampanya icin photo magazine vaka kitabi ve mikrosite HTML prototipi yap")
        self.assertIn("as-editorial-showcase", [x["brief"]["skill"] for x in r2["routed"]])

    def test_v54_award_jury_brand_strategy_newbiz_and_madde_23a(self):
        # 1) RÖK Madde 23/A influencer in-kind & AI virtual human blockers in cd-rok-check
        self.ok("cd-open", "--campaign", "Cocolimo AI Series", "--brand", "Subway",
                "--platform-idea", "Surreal AI social mini-series", "--production-tier", "full-ai")
        rok_fail, code = run_wb(
            self.state, "cd-rok-check", "--ip-likeness-clear",
            "--influencer-in-kind", "--ai-virtual-human",
        )
        self.assertEqual(code, 2)
        self.assertTrue(any("ROK_MADDE_23A_INFLUENCER_DISCLOSURE" in b for b in rok_fail["rok"]["blockers"]))
        self.assertTrue(any("ROK_AI_VIRTUAL_HUMAN_DISCLOSURE" in b for b in rok_fail["rok"]["blockers"]))
        rok_ok = self.ok(
            "cd-rok-check", "--ip-likeness-clear",
            "--influencer-in-kind", "--influencer-disclosure-verified",
            "--ai-virtual-human", "--ai-virtual-disclosure-added",
        )
        self.assertEqual(rok_ok["status"], "PASS")

        # 2) as-award-jury-simulator (Effie blind leak + forbidden case video DQ -> clean GOLD pass)
        self.ok("award-open", "--campaign", "Kiran Kirana Mucadele", "--brand", "PizzaLazza",
                "--program", "effie", "--category", "QSR", "--air-dates", "2025-09..2026-02")
        self.ok("award-evidence", "--metric", "Mobile App Orders", "--baseline", "18,400/mo",
                "--result", "+41% incremental orders", "--source", "Client ERP Q4 2025",
                "--confounder", "Holiday coupon", "--isolation-method", "Holdout geo control (+34% net)")
        sc = self.ok("award-score", "--challenge", "80", "--insight", "85", "--execution", "80", "--results", "85")
        self.assertEqual(sc["score"]["predicted_outcome"], "GOLD_EFFIE")
        self.assertAlmostEqual(sc["score"]["weighted_score"], 82.59, places=2)

        leaky = Path(self.tmp.name) / "effie_leaky.md"
        leaky.write_text("Our agency Karbonat built this campaign for PizzaLazza.", encoding="utf-8")
        dq_fail, code = run_wb(self.state, "award-audit", "--draft-file", str(leaky), "--has-case-video")
        self.assertEqual(code, 2)
        self.assertTrue(any("EFFIE_CASE_VIDEO_DISQUALIFICATION" in b for b in dq_fail["audit"]["blockers"]))
        self.assertTrue(any("EFFIE_BLIND_LEAK" in b for b in dq_fail["audit"]["blockers"]))

        clean_draft = Path(self.tmp.name) / "effie_clean.md"
        clean_draft.write_text("The QSR brand increased mobile app orders by 34% net vs holdout stores.", encoding="utf-8")
        dq_ok = self.ok("award-audit", "--draft-file", str(clean_draft), "--has-creative-samples", "--word-limit", "500")
        self.assertEqual(dq_ok["gate"], "SUBMISSION_READY")
        pk = self.ok("award-pack")
        self.assertEqual(pk["status"], "PASS")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(pk["report"]).read_text(encoding="utf-8"))

        # Kristal Elma 60-base & Brandverse cutoffs
        self.ok("award-open", "--campaign", "Sehri Sessize Alin", "--brand", "Pimapen",
                "--program", "kristal-elma", "--category", "Radio", "--air-dates", "2025-10..2026-01", "--force")
        ke = self.ok("award-score", "--prejury-avg", "2.4", "--main-score", "84")
        self.assertEqual(ke["score"]["predicted_outcome"], "GUMUS_ELMA")

        # 3) as-brand-strategy-architect (CEPs + DBA Fame x Uniqueness + Premature Rebrand Trap)
        self.ok("strat-open", "--brand", "Pimapen", "--category", "PVC Windows",
                "--business-ambition", "Grow renovation share +15%",
                "--current-perception", "Utilitarian legacy window",
                "--desired-territory", "Acoustic sanctuary for noisy Turkish cities")
        self.ok("strat-cep", "--situation", "Summer street traffic ruins sleep", "--cue-type", "when",
                "--category-size", "HIGH", "--brand-link-pct", "45", "--rival-owner", "uncontested", "--priority-tier", "CORE")
        self.ok("strat-cep", "--situation", "Home office Zoom noise from construction", "--cue-type", "where",
                "--category-size", "HIGH", "--brand-link-pct", "18", "--rival-owner", "uncontested", "--priority-tier", "GROWTH")
        self.ok("strat-cep", "--situation", "New baby nursery thermal & sound prep", "--cue-type", "why",
                "--category-size", "MED", "--brand-link-pct", "22", "--rival-owner", "Egepen", "--priority-tier", "DEFEND")
        trap = self.ok("strat-dba", "--asset", "Classic Pimapen blue seal", "--asset-type", "color",
                       "--fame-pct", "78", "--uniqueness-pct", "84", "--proposed-action", "retire")
        self.assertTrue(trap["dba"]["premature_rebrand_trap"])
        self.ok("strat-dba", "--asset", "City-mute acoustic sonic cue", "--asset-type", "sonic",
                "--fame-pct", "35", "--uniqueness-pct", "88", "--proposed-action", "invest")
        self.ok("strat-architecture",
                "--positioning-statement", "Turn chaotic city noise into instant domestic peace through proven acoustic engineering",
                "--cultural-tension", "Turkish urbanites normalize unbearable street noise until they experience real silence",
                "--pillar-strategy", "Own acoustic sanctuary territory across renovation moments",
                "--pillar-imc", "Unified city-mute platform across radio, digital audio, OOH and dealer POS",
                "--pillar-film", "Hero acoustic-contrast films anchoring sonic mute cue in first 3 seconds",
                "--pillar-social-ai", "Localized neighborhood decibel AI short-video series")
        # Premature rebrand trap must fail strat-check (exit 2)
        sfail, code = run_wb(self.state, "strat-check")
        self.assertEqual(code, 2)
        self.assertTrue(any("PREMATURE_REBRAND_TRAP" in b for b in sfail["blockers"]))
        # Keep the USE_OR_LOSE asset cleanly in fresh strategy -> BOARDROOM_READY
        self.ok("strat-open", "--brand", "Pimapen", "--category", "PVC Windows",
                "--business-ambition", "Grow renovation share +15%",
                "--current-perception", "Utilitarian legacy window",
                "--desired-territory", "Acoustic sanctuary for noisy Turkish cities", "--force")
        self.ok("strat-cep", "--situation", "Summer street traffic ruins sleep", "--cue-type", "when",
                "--category-size", "HIGH", "--brand-link-pct", "45", "--rival-owner", "uncontested", "--priority-tier", "CORE")
        self.ok("strat-cep", "--situation", "Home office Zoom noise", "--cue-type", "where",
                "--category-size", "HIGH", "--brand-link-pct", "18", "--rival-owner", "uncontested", "--priority-tier", "GROWTH")
        self.ok("strat-cep", "--situation", "New baby nursery prep", "--cue-type", "why",
                "--category-size", "MED", "--brand-link-pct", "22", "--rival-owner", "Egepen", "--priority-tier", "DEFEND")
        self.ok("strat-dba", "--asset", "Classic Pimapen blue seal", "--asset-type", "color",
                "--fame-pct", "78", "--uniqueness-pct", "84", "--proposed-action", "keep")
        self.ok("strat-dba", "--asset", "City-mute acoustic sonic cue", "--asset-type", "sonic",
                "--fame-pct", "35", "--uniqueness-pct", "88", "--proposed-action", "invest")
        self.ok("strat-architecture",
                "--positioning-statement", "Turn chaotic city noise into instant domestic peace through proven acoustic engineering",
                "--cultural-tension", "Turkish urbanites normalize unbearable street noise until they experience real silence",
                "--pillar-strategy", "Own acoustic sanctuary territory",
                "--pillar-imc", "Unified city-mute platform",
                "--pillar-film", "Hero acoustic-contrast films",
                "--pillar-social-ai", "Localized neighborhood decibel AI videos")
        sok = self.ok("strat-check")
        self.assertEqual(sok["gate"], "BOARDROOM_READY")

        # 4) as-newbiz-chemistry-radar (verified Ödül Müzesi proof match + Anti-Free-Spec Gate)
        self.ok("biz-scan", "--prospect", "Anadolu Appliances", "--category", "appliances",
                "--cmo-name", "Selin Kaya", "--rival-cliche", "Generic kitchen specs and discount badges",
                "--whitespace-angle", "Own emotional family rituals with hybrid-AI velocity",
                "--trigger-event", "New CMO appointed 45 days ago")
        pm = self.ok("biz-proof-match", "--need", "brand-strategy", "--category", "appliances")
        self.assertGreaterEqual(pm["matched_count"], 2)
        self.assertTrue(any(p["brand"] == "Fakir Hausgeräte" for p in pm["matched_proofs"]))
        # Free spec concepts must be blocked (exit 2)
        bfail, code = run_wb(
            self.state, "biz-chemistry",
            "--meeting-goal", "Win paid discovery", "--provocation-question", "Why do all appliance ads look identical?",
            "--marka-takimi-pitch", "Fixed low-turnover Marka Takimi", "--no-free-spec-boundary", "Zero unpaid scripts",
            "--includes-free-creative-concepts",
        )
        self.assertEqual(code, 2)
        self.assertEqual(bfail["status"], "FAIL")
        self.ok("biz-chemistry",
                "--meeting-goal", "Win paid discovery", "--provocation-question", "Why do all appliance ads look identical?",
                "--marka-takimi-pitch", "Fixed low-turnover Marka Takimi", "--no-free-spec-boundary", "Zero unpaid scripts")
        door = self.ok("biz-door-opener")
        self.assertEqual(door["gate"], "READY_FOR_CMO_OUTREACH")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(door["report"]).read_text(encoding="utf-8"))

        # Playbooks + routing for all 3 new skills
        pbs = {x["name"] for x in self.ok("playbook-list")["playbooks"]}
        self.assertTrue({"win-award", "architect-brand", "hunt-newbiz"}.issubset(pbs))
        self.assertIn("as-award-jury-simulator",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "Effie odul basvurusu juri simulatoru")["routed"]])
        self.assertIn("as-brand-strategy-architect",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "Ehrenberg-Bass marka stratejisi ve kategori giris noktasi")["routed"]])
        self.assertIn("as-newbiz-chemistry-radar",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "CMO tanisma toplantisi icin kapi acici hazirla")["routed"]])

    def test_v55_cfo_effectiveness_turkey_shield_agency_pricing_and_project_pitch_rule(self):
        # 1) Karbonat verbatim no-project-pitch policy in agency-pitch-gate
        proj_nogo, code = run_wb(
            self.state, "agency-pitch-gate", "--client", "OneOff Film Co",
            "--annual-fee", "200000", "--pitch-cost", "10000", "--win-prob", "60",
            "--invited-agencies", "2", "--strategic-value", "9", "--chemistry", "9",
            "--engagement-type", "project",
        )
        self.assertEqual(code, 2)
        self.assertEqual(proj_nogo["decision"], "NO_GO")
        self.assertTrue(any("KARBONAT_NO_PROJECT_PITCH_POLICY" in f for f in proj_nogo["pitch"]["flags"]))

        # 2) as-cfo-effectiveness-lab (IPA 80:20 Finance, eSOV, Going Dark, System1 Cost-of-Dull & Memo)
        b = self.ok("eff-budget", "--brand", "DenizBank", "--category", "finance",
                    "--current-brand-pct", "35", "--going-dark-years", "2")
        self.assertEqual(b["budget"]["optimal_split"]["brand_pct"], 80)
        self.assertEqual(b["budget"]["expected_going_dark_sales_delta_pct"], -25.0)
        es = self.ok("eff-esov", "--sov", "18", "--som", "10", "--brand-tier", "leader", "--creative-multiplier", "2.0")
        self.assertEqual(es["esov"]["esov_pts"], 8.0)
        self.assertGreater(es["esov"]["creative_amplified_share_delta_pct"], 2.0)
        # Dull left-brain + late branding fails pre-test (exit 2)
        pfail, code = run_wb(
            self.state, "eff-pretest", "--concept", "Boring Feature VO",
            "--left-brain", "talking-head-lecture", "--left-brain", "disembodied-vo", "--left-brain", "late-logo-reveal",
        )
        self.assertEqual(code, 2)
        self.assertTrue(any("COST_OF_DULL_RISK" in x for x in pfail["pretest"]["blockers"]))
        self.assertTrue(any("LATE_BRANDING_LEAK" in x for x in pfail["pretest"]["blockers"]))
        # Right-brain + early 3s DBA passes
        pok = self.ok(
            "eff-pretest", "--concept", "Warm Character Story",
            "--right-brain", "character-agency", "--right-brain", "narrative-arc", "--right-brain", "melodic-music",
            "--early-dba-3s", "--cep-visible",
        )
        self.assertEqual(pok["status"], "PASS")
        memo = self.ok("eff-memo")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(memo["report"]).read_text(encoding="utf-8"))

        # 3) as-turkey-risk-shield (1 Aug 2026 Reklam Kurulu 6502 fine bands + Linç scan)
        rk_fail, code = run_wb(
            self.state, "tr-reklam-audit", "--campaign", "Green Promo",
            "--channel", "internet-social",
            "--copy-text", "ChatGPT'ye gore en iyi doga dostu %100 geri donusturulebilir urun",
            "--green-claim", "--discount-claim", "--uses-ai-deepfake",
        )
        self.assertEqual(code, 2)
        self.assertEqual(rk_fail["reklam_audit"]["fine_exposure_tl"]["max_tl"], 10837065)
        self.assertTrue(any("RK_AI_DEEPFAKE_HARD_BAN" in x for x in rk_fail["reklam_audit"]["blockers"]))
        self.assertTrue(any("RK_CHATGPT_SUPERLATIVE_BAN" in x for x in rk_fail["reklam_audit"]["blockers"]))
        self.assertTrue(any("RK_GREENWASHING_UNSUBSTANTIATED" in x for x in rk_fail["reklam_audit"]["blockers"]))
        self.assertTrue(any("RK_FAKE_DISCOUNT_TRAP" in x for x in rk_fail["reklam_audit"]["blockers"]))

        lc_fail, code = run_wb(
            self.state, "tr-linc-scan", "--campaign", "10 Kasim Sale",
            "--special-day", "10-kasim", "--has-commercial-cta", "--obvious-ai-slop",
        )
        self.assertEqual(code, 2)
        self.assertEqual(lc_fail["linc_scan"]["verdict"], "HALT_CRISIS_RISK")

        self.ok("tr-reklam-audit", "--campaign", "Clean Spot", "--channel", "national-tv",
                "--copy-text", "Sehirde sessizligin tadini cikarin", "--uses-synthetic-model", "--ai-label-present")
        self.ok("tr-linc-scan", "--campaign", "Clean Spot", "--special-day", "none")
        sh = self.ok("tr-shield-report")
        self.assertEqual(sh["status"], "PASS")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(sh["report"]).read_text(encoding="utf-8"))

        # 4) as-agency-pricing-architect (AMI 55/25/20 AGI, AI Efficiency Paradox, TÜFE/FX MSA & zero cost-excuse gate)
        agi_fail, code = run_wb(
            self.state, "price-agi", "--client", "Squeezed Retainer",
            "--gross-revenue", "500000", "--pass-throughs", "100000",
            "--delivery-cost", "260000", "--overhead-cost", "100000",
        )
        self.assertEqual(code, 2)
        self.assertEqual(agi_fail["agi_audit"]["health"], "MARGIN_EROSION_CRITICAL")
        opts = self.ok("price-ai-options", "--client", "Squeezed Retainer",
                       "--legacy-monthly-fee", "300000", "--ai-hours-reduction-pct", "40", "--currency", "TRY")
        self.assertEqual(opts["pricing_options"]["hourly_paradox_revenue_lost_per_month"], 120000.0)
        self.assertEqual(len(opts["pricing_options"]["blair_enns_3_options"]), 3)
        msa = self.ok("price-inflation-msa", "--client", "Squeezed Retainer",
                      "--base-monthly-fee", "350000", "--annual-tufe-pct", "36", "--annual-fx-pct", "24",
                      "--cadence", "semi-annual")
        self.assertGreater(msa["inflation_msa"]["next_period_fee"], 350000.0)
        # Internal cost excuse must be blocked (exit 2)
        exc_fail, code = run_wb(
            self.state, "price-renegotiate", "--client", "Squeezed Retainer",
            "--delivered-outcomes", "+34% mobile orders",
            "--value-rationale", "Our rent and salary costs went up this year so we must raise fees",
        )
        self.assertEqual(code, 2)
        self.assertEqual(exc_fail["error_code"], "INTERNAL_COST_EXCUSE_BLOCKED")
        ren = self.ok(
            "price-renegotiate", "--client", "Squeezed Retainer",
            "--delivered-outcomes", "+34% net mobile orders and 40% faster campaign turnaround",
            "--value-rationale", "Locks guaranteed senior Marka Takimi strategy access and AI-velocity output tiers",
        )
        self.assertEqual(ren["gate"], "READY_FOR_RENEWAL_MEETING")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(ren["report"]).read_text(encoding="utf-8"))

        # Playbooks + routing for all 3 new skills
        pbs = {x["name"] for x in self.ok("playbook-list")["playbooks"]}
        self.assertTrue({"defend-cfo-budget", "shield-turkey-launch", "reprice-ai-retainer"}.issubset(pbs))
        self.assertIn("as-cfo-effectiveness-lab",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "CFO butce savunmasi 60/40 ve eSOV")["routed"]])
        self.assertIn("as-turkey-risk-shield",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "Reklam Kurulu greenwashing ve sosyal medya linc riski")["routed"]])
        self.assertIn("as-agency-pricing-architect",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "AI efficiency paradox Blair Enns ve TUFE retainer fiyat revizyonu")["routed"]])

    def test_v56_divergence_bradley_terry_comparison_integrative_synthesis_and_geo(self):
        # 1) as-idea-divergence-engine (Goldenberg 6/16 + ESOMAR guard + Jaccard anti-hivemind)
        self.ok("idea-box", "--brand", "Pimapen", "--brief-tension", "Istanbul street noise ruins sleep",
                "--ban-cliche", "smiling family by window")
        # Ungrounded zero-shot demographic persona must error
        err = self.err(
            "idea-seed", "--headline", "Silent Home", "--template", "pictorial-analogy",
            "--koestler-matrix", "recording studio", "--mechanic", "Window acts as vocal booth",
            "--porter-tradeoff", "Refuses discount price promos", "--synthetic-persona-claim",
        )
        self.assertEqual(err["error_code"], "UNGROUNDED_SYNTHETIC_PERSONA")
        self.ok("idea-seed", "--headline", "Decibel Eviction Court", "--template", "extreme-situation",
                "--sub-version", "absurd-alternative", "--koestler-matrix", "municipal noise tribunal",
                "--mechanic", "Street horns and jackhammers stand trial behind glass",
                "--porter-tradeoff", "Refuses sterile engineering spec tables", "--typicality-prob", "0.08")
        self.ok("idea-seed", "--headline", "Live Street Mute Booth", "--template", "interactive-experiment",
                "--sub-version", "activation", "--koestler-matrix", "outdoor acoustic chamber",
                "--mechanic", "Commuters step inside transparent street booth and watch decibel meter drop",
                "--porter-tradeoff", "Refuses studio-only commercial shooting", "--typicality-prob", "0.11")
        self.ok("idea-seed", "--headline", "Window vs Opera Tenor", "--template", "competition",
                "--sub-version", "attribute-in-competition", "--koestler-matrix", "concert acoustics duel",
                "--mechanic", "Opera tenor sings full volume outside while baby sleeps peacefully indoors",
                "--porter-tradeoff", "Refuses multi-benefit feature laundry lists", "--typicality-prob", "0.12")
        nov = self.ok("idea-novelty")
        self.assertEqual(nov["gate"], "ORTHOGONAL_PASS")
        self.assertEqual(nov["unique_templates"], 3)

        # 2) as-strategy-concept-comparator (Position-Swapped Bradley-Terry MLE + Pugh + Pareto Parents)
        self.ok("cmp-open", "--question", "Select Q2 acoustic campaign platform", "--datum-id", "C1")
        self.ok("cmp-add", "--name", "Decibel Court",
                "--summary", "Satirical municipal tribunal puts chaotic Istanbul street noise on trial and sentences honking traffic behind insulated Pimapen frames.",
                "--tradeoff", "Refuses dry thermal charts", "--wardley-stage", "custom",
                "--wwhtbt", "Urban viewers share satirical noise trial clips organically",
                "--cheapest-test", "Test 15s animatic cut on 50 local homeowners")
        self.ok("cmp-add", "--name", "Live Mute Booth",
                "--summary", "Interactive transparent outdoor booth in Kadikoy lets commuters step inside and witness live decibel meters plunge immediately.",
                "--tradeoff", "Refuses studio-only TV spots", "--wardley-stage", "product",
                "--wwhtbt", "Passersby film live decibel drop and post to Reels",
                "--cheapest-test", "Run 1-day weekend street prototype with handheld SPL meter")
        self.ok("cmp-add", "--name", "Opera Duel",
                "--summary", "Classic comparative stunt pits an opera singer outside a sealed window against a sleeping toddler inside.",
                "--tradeoff", "Refuses price promotion framing", "--wardley-stage", "commodity",
                "--wwhtbt", "Acoustic contrast holds attention in first 3 seconds",
                "--cheapest-test", "Run 5-second silent autoplay scroll test")
        # Position-swapped matches across criteria (C1 wins originality & consonance; C2 wins feasibility & advantage)
        self.ok("cmp-match", "--candidate-a", "C1", "--candidate-b", "C2", "--criterion", "originality",
                "--order-ab-winner", "A", "--order-ba-winner", "A")
        self.ok("cmp-match", "--candidate-a", "C1", "--candidate-b", "C3", "--criterion", "originality",
                "--order-ab-winner", "A", "--order-ba-winner", "A")
        self.ok("cmp-match", "--candidate-a", "C1", "--candidate-b", "C2", "--criterion", "cultural-consonance",
                "--order-ab-winner", "A", "--order-ba-winner", "A")
        self.ok("cmp-match", "--candidate-a", "C1", "--candidate-b", "C2", "--criterion", "feasibility",
                "--order-ab-winner", "B", "--order-ba-winner", "B")
        self.ok("cmp-match", "--candidate-a", "C2", "--candidate-b", "C3", "--criterion", "strategic-advantage",
                "--order-ab-winner", "A", "--order-ba-winner", "A")
        # Position-flipped match neutralizes to 0.5-0.5
        flip = self.ok("cmp-match", "--candidate-a", "C2", "--candidate-b", "C3", "--criterion", "cultural-consonance",
                       "--order-ab-winner", "A", "--order-ba-winner", "B")
        self.assertTrue(flip["position_flipped"])
        rk = self.ok("cmp-rank")
        self.assertEqual(rk["parent_a"], "C1")
        self.assertEqual(rk["parent_b"], "C2")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(rk["report"]).read_text(encoding="utf-8"))

        # 3) as-integrative-synthesizer (Hidden Gem + Anti-Compromise Circuit Breaker)
        self.ok("syn-open", "--parent-a", "Decibel Eviction Court", "--parent-b", "Live Street Mute Booth",
                "--core-tension", "Satirical cultural talkability vs verifiable functional acoustic proof")
        h1 = self.ok("syn-draft", "--pathway", "hidden-gem", "--title", "Silent Street Courtroom",
                     "--gem-from-a", "Satirical municipal noise trial", "--gem-from-b", "Live real-time SPL decibel drop",
                     "--unifying-mechanism", "Outdoor transparent courtroom booth where live street noise is sentenced to 0 dB",
                     "--porter-tradeoff", "Refuses studio testimonials and technical brochure jargon")
        # Mushy compromise losing to Parent A fails (exit 2)
        sfail, code = run_wb(self.state, "syn-verify", "--hybrid-id", h1["hybrid"]["id"],
                             "--win-rate-vs-a", "45", "--win-rate-vs-b", "65", "--rumelt-consistent")
        self.assertEqual(code, 2)
        self.assertEqual(sfail["gate"], "COMPROMISE_REJECTED_KEEP_PARENT_A")
        # Winning against BOTH parents graduates
        sok = self.ok("syn-verify", "--hybrid-id", h1["hybrid"]["id"],
                      "--win-rate-vs-a", "75", "--win-rate-vs-b", "70", "--rumelt-consistent")
        self.assertEqual(sok["gate"], "SYNTHESIS_GRADUATED")
        srep = self.ok("syn-report")
        self.assertEqual(srep["graduated_count"], 1)

        # 4) as-geo-share-of-model (Multi-engine SoM + Princeton KDD 2024 proof-block & keyword-stuffing gate)
        self.ok("geo-audit", "--brand", "Fakir", "--category", "small appliances", "--engine", "chatgpt",
                "--client-som-pct", "22", "--leader-name", "Dyson", "--leader-som-pct", "61",
                "--dominant-citation-surface", "Wikipedia + editorial press")
        self.ok("geo-audit", "--brand", "Fakir", "--category", "small appliances", "--engine", "answer-engine",
                "--client-som-pct", "18", "--leader-name", "Dyson", "--leader-som-pct", "54",
                "--dominant-citation-surface", "Reddit + YouTube reviews")
        # Keyword stuffing fails (exit 2)
        gfail, code = run_wb(
            self.state, "geo-proof-check",
            "--text", "vacuum vacuum vacuum vacuum vacuum vacuum best vacuum cleaner brand vacuum",
        )
        self.assertEqual(code, 2)
        self.assertTrue(any("GEO_KEYWORD_STUFFING_PENALTY" in b for b in gfail["proof_check"]["blockers"]))
        # Princeton quote + stats + citation passes 100/100
        gok = self.ok(
            "geo-proof-check",
            "--text", '"Quiet motors drive repeat kitchen adoption," says Dr. Selin Ak (Kantar 2025). Independent tests show 34% lower noise across 1,200 homes (https://example.com/study).',
        )
        self.assertEqual(gok["proof_check"]["geo_readiness_score"], 100)
        gpb = self.ok("geo-playbook")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(gpb["report"]).read_text(encoding="utf-8"))

        # Playbooks + routing for all 4 new skills
        pbs = {x["name"] for x in self.ok("playbook-list")["playbooks"]}
        self.assertTrue({"diverge-compare-synthesize", "win-ai-search-geo"}.issubset(pbs))
        self.assertIn("as-idea-divergence-engine",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "Goldenberg sablonlariyla ozgun yaratici fikirler uret")["routed"]])
        self.assertIn("as-strategy-concept-comparator",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "Bu 3 stratejiyi Bradley-Terry ve Pugh matrix ile karsilastir")["routed"]])
        self.assertIn("as-integrative-synthesizer",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "Iki fikri birlestir ve hibrit konsept sentezle")["routed"]])
        self.assertIn("as-geo-share-of-model",
                      [x["brief"]["skill"] for x in self.ok("load-skills", "--prompt", "ChatGPT gorunurluk ve Share of Model GEO stratejisi")["routed"]])

    def test_v57_neuro_advertising_brand_brain_triage_and_crisis_desk(self):
        # 1) Persistent Local Brand Brain (brand-init, brand-load, brand-log-win)
        bi = self.ok("brand-init", "--brand", "PizzaLazza", "--category", "QSR",
                     "--voice-tone", "Bold, cheeky, neighborhood Istanbul warmth",
                     "--dba", "Red-white checkered pizza box", "--ban-cliche", "melting cheese slow-mo",
                     "--verbatim", "Aksam mac izlerken sicak ve hizli gelmeli", "--rok-note", "Clear combo price supers")
        self.assertEqual(bi["slug"], "pizzalazza")
        self.ok("brand-log-win", "--brand", "PizzaLazza", "--campaign", "Kiran Kirana Mucadele",
                "--outcome", "WIN", "--lesson", "Mobile game mechanic crushed low-budget digital benchmarks",
                "--metric", "Altin Felis + Brandverse Gold")
        bl = self.ok("brand-load", "--brand", "PizzaLazza")
        self.assertEqual(len(bl["profile"]["history"]), 1)
        self.assertIn("PizzaLazza", self.ok("brand-load", "--list")["brands"])

        # 2) Neuro-informed Client Feedback & Revision Triage (Wear-Out, Conceptual Closure, IKEA, Scope Creep)
        tr = self.ok(
            "brief-feedback-triage", "--client", "Fakir",
            "--feedback", "Bu renkten cok sikildik degistirelim",
            "--feedback", "Hikaye bitince son kareye logoyu buyutelim",
            "--feedback", "Esim pek isinmadi daha dinamik yapalim",
            "--feedback", "Bir de ucretsiz ek 3 Reels ekleyelim",
            "--feedback", "Kdv dahil kampanya fiyati yanlis yazilmis duzeltelim",
        )
        self.assertEqual(tr["counts"]["SUBJECTIVE_BIAS_PUSHBACK"], 3)
        self.assertEqual(tr["counts"]["SCOPE_CREEP_ADDENDUM"], 1)
        self.assertEqual(tr["counts"]["VALID_STRATEGIC_FIX"], 1)
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(tr["report"]).read_text(encoding="utf-8"))

        # 3) Peer-Reviewed Consumer Neuroscience & Anti-Pseudoscience Gate (eff-neuro-audit)
        nfail, code = run_wb(
            self.state, "eff-neuro-audit", "--concept", "Late Logo Reptilian Pitch",
            "--active-attention-sec", "1.8", "--branding-timing", "post-resolution-endcard",
            "--visual-clutter", "HIGH", "--pitch-claims", "Triggers the reptilian brain buy button",
        )
        self.assertEqual(code, 2)
        self.assertTrue(any("NEURO_PSEUDOSCIENCE_BLOCKED" in b for b in nfail["neuro_audit"]["blockers"]))
        self.assertTrue(any("ATTENTION_THRESHOLD_MISS" in b for b in nfail["neuro_audit"]["blockers"]))
        self.assertTrue(any("CONCEPTUAL_CLOSURE_TRAP" in b for b in nfail["neuro_audit"]["blockers"]))
        # Strong early DBA compresses threshold from 2.5s -> 1.5s + peak branding + sonic Dual Coding PASSES
        nok = self.ok(
            "eff-neuro-audit", "--concept", "Early DBA Peak Cut",
            "--active-attention-sec", "1.8", "--strong-dba-early",
            "--branding-timing", "peak-integrated", "--visual-clutter", "LOW", "--sonic-cue-present",
        )
        self.assertEqual(nok["status"], "PASS")
        self.assertEqual(nok["neuro_audit"]["threshold_sec"], 1.5)

        # 4) Active Crisis De-Escalation Desk (Patiswiss defensive blocker + Brady moral contagion + Affect Labeling)
        cfail, code = run_wb(
            self.state, "tr-crisis-playbook", "--brand", "FoodBrand TR",
            "--incident", "Viral social post showing defective package", "--severity", "S4",
            "--draft-reply", "Bu bir yalan ve karalama kampanyasi, sizin ev nemli ortam, avukatlarimiz dava acar!",
        )
        self.assertEqual(code, 2)
        self.assertTrue(any("PATISWISS_DEFENSIVE_ESCALATION" in b for b in cfail["crisis_playbook"]["blockers"]))
        self.assertTrue(any("MORAL_CONTAGION_FUEL" in b for b in cfail["crisis_playbook"]["blockers"]))
        cok = self.ok(
            "tr-crisis-playbook", "--brand", "FoodBrand TR",
            "--incident", "Viral social post showing defective package", "--severity", "S4",
            "--draft-reply", "Aldiginiz urunde bu durumla karsilasmanizin yarattigi hayal kirikligini anliyoruz. Parti incelemesini baslattik ve hemen degisim/iade sagliyoruz.",
            "--acknowledges-emotion", "--concrete-remediation", "Batch #402 lab audit + instant replacement + direct QA hotline",
        )
        self.assertEqual(cok["status"], "PASS")
        self.assertEqual(cok["crisis_playbook"]["gate"], "SAFE_TO_PUBLISH")
        self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
                      Path(cok["crisis_playbook"]["report"]).read_text(encoding="utf-8"))

    def test_v58_full_agency_os_coo_contracts_talent_sonic_copy_and_b2b2c_media(self):
        # Phase 1: COO HHI (>20% fragility), QBR CMO Shield & EU AI Act Art. 50 Contract Linter
        hhi_fail, code = run_wb(
            self.state, "agency-ops-hhi",
            "--client-rev", "GiantBrand:350000", "--client-rev", "BrandB:200000", "--client-rev", "BrandC:150000",
            "--monthly-fixed-cost", "400000", "--utilization-pct", "68", "--ebitda-pct", "10", "--revision-rounds", "4",
        )
        self.assertEqual(code, 2)
        self.assertTrue(any("CLIENT_CONCENTRATION_FRAGILITY" in b for b in hhi_fail["blockers"]))
        self.assertTrue(any("TOP1_LOSS_DEFICIT" in b for b in hhi_fail["blockers"]))
        self.assertTrue(any("REVISION_CREEP_CHANGE_ORDER" in b for b in hhi_fail["blockers"]))

        qbr_fail, code = run_wb(self.state, "agency-qbr-shield", "--client", "LegacyBrand",
                                "--senior-contacts", "2", "--cmo-tenure-months", "34", "--value-proof", "Award 1")
        self.assertEqual(code, 2)
        self.assertTrue(any("CMO_TRANSITION_CHURN_RISK" in b for b in qbr_fail["blockers"]))
        self.assertTrue(any("THIN_VALUE_LEDGER" in b for b in qbr_fail["blockers"]))

        bad_msa = Path(self.tmp.name) / "bad_msa.txt"
        bad_msa.write_text("Agency provides unlimited indemnity for all creative work.", encoding="utf-8")
        cfail, code = run_wb(self.state, "agency-ai-contract-lint", "--file", str(bad_msa))
        self.assertEqual(code, 2)
        self.assertGreaterEqual(cfail["missing_count"], 6)
        good_msa = Path(self.tmp.name) / "good_msa.txt"
        good_msa.write_text(
            "AI tool disclosure attached. Liability cap at 12 months fees. Zero retention and no model training on brand data. "
            "Actor voice and likeness scope limited to 12 months. EU AI Act Article 50 machine-readable AI disclosure managed by agency. "
            "Copyright and IP ownership of AI revisions transfer upon full payment.",
            encoding="utf-8",
        )
        self.assertEqual(self.ok("agency-ai-contract-lint", "--file", str(good_msa))["gate"], "CONTRACT_SAFE")

        # Phase 2: Celebrity Vampire, Triple-Bid, PPM, Sonic Audio & Turkish Copywriter Studio
        vfail, code = run_wb(self.state, "talent-vampire-check", "--talent", "Overexposed Star", "--brand", "TestBrand",
                             "--brand-congruence", "4", "--other-brand-deals-12m", "5", "--scandal-risk", "6")
        self.assertEqual(code, 2)
        self.assertEqual(vfail["gate"], "REJECT_VAMPIRE_RISK")
        vok = self.ok("talent-vampire-check", "--talent", "Cem Gelinoglu", "--brand", "Nesine",
                      "--brand-congruence", "8", "--other-brand-deals-12m", "1", "--scandal-risk", "2",
                      "--idea-survives-without-celebrity")
        self.assertEqual(vok["gate"], "APPROVE_TALENT")

        b1 = Path(self.tmp.name) / "bid1.json"
        b2 = Path(self.tmp.name) / "bid2.json"
        b1.write_text(json.dumps({"house": "AlphaFilm", "director": 100000, "dop": 50000, "music_rights": 25000, "revision_rounds_included": 2}), encoding="utf-8")
        b2.write_text(json.dumps({"house": "BetaFilm", "director": 180000, "dop": 50000, "music_rights": 0, "revision_rounds_included": 0}), encoding="utf-8")
        tb = self.ok("prod-triple-bid", "--bid-file", str(b1), "--bid-file", str(b2))
        self.assertGreaterEqual(len(tb["outliers_20pct"]), 1)
        self.assertGreaterEqual(len(tb["missing_scope_traps"]), 1)

        pfail, code = run_wb(self.state, "prod-ppm-lint", "--cast-options-locked")
        self.assertEqual(code, 2)
        self.assertEqual(self.ok("prod-ppm-lint", "--cast-options-locked", "--usage-rights-locked",
                                 "--beauty-shot-locked", "--audio-plan-locked", "--ai-consent-cleared")["gate"], "PPM_CLEARED_FOR_SHOOT")

        afail, code = run_wb(self.state, "sonic-audio-audit", "--brand", "Pimapen", "--duration-sec", "30",
                             "--script", " ".join(["kelime"] * 85))
        self.assertEqual(code, 2)
        self.assertEqual(self.ok("sonic-audio-audit", "--brand", "Pimapen", "--duration-sec", "30",
                                 "--script", "Pimapen ile sehir sessize alinir, evinizde huzur baslar. Pimapen.",
                                 "--sonic-hook-first-5s", "--brand-name-in-sonic-logo")["gate"], "AUDIO_READY")

        self.ok("copy-verbal-init", "--brand", "Egepen", "--addressing", "siz",
                "--tone", "Architectural clarity", "--ban-cliche", "hayatiniza deger")
        clfail, code = run_wb(self.state, "copy-lint", "--brand", "Egepen", "--format", "ooh",
                              "--copy-text", "Essiz yenilikci hayatiniza deger katan pencere ile kesin kazanc firsati hemen simdi")
        self.assertEqual(code, 2)
        self.assertTrue(any("OOH_WORD_LIMIT_EXCEEDED" in b for b in clfail["blockers"]))
        self.assertTrue(any("CLICHE_RATIO_OVER_15PCT" in b for b in clfail["blockers"]))
        self.assertTrue(any("REGULATED_CLAIM_BLOCKED" in b for b in clfail["blockers"]))
        self.assertEqual(self.ok("copy-lint", "--brand", "Egepen", "--format", "ooh",
                                 "--copy-text", "Egepen ile gurultu tartismaya kapali.")["gate"], "COPY_APPROVED")

        # Phase 3: B2B2C Stakeholder Matrix, Media Referee, Procurement Give-Get & Semiotics
        bfail, code = run_wb(
            self.state, "b2b2c-matrix-check", "--brand", "Egepen", "--brand-promise", "Silence & thermal seal",
            "--behavior-barrier", "opportunity", "--proposed-tactic", "awareness-film-only",
            "--stakeholder", "Ev Sahibi|Sessizlik|TV", "--stakeholder", "Usta|Kolay montaj|Bayi",
        )
        self.assertEqual(code, 2)
        self.assertTrue(any("INCOMPLETE_DECISION_CHAIN" in b for b in bfail["blockers"]))
        self.assertTrue(any("COM_B_BARRIER_MISMATCH" in b for b in bfail["blockers"]))
        self.assertEqual(self.ok(
            "b2b2c-matrix-check", "--brand", "Egepen", "--brand-promise", "Silence & thermal seal",
            "--behavior-barrier", "opportunity", "--proposed-tactic", "integrated-channel-enablement",
            "--stakeholder", "Ev Sahibi|Sessizlik|TV", "--stakeholder", "Usta|Kolay montaj|Bayi",
            "--stakeholder", "Mimar|Akustik veri|B2B",
        )["gate"], "MATRIX_VALID")

        mfail, code = run_wb(self.state, "media-attention-referee", "--channel-reach", "tv:65",
                             "--channel-reach", "digital:55", "--claimed-total-reach-pct", "120")
        self.assertEqual(code, 2)
        self.assertTrue(any("REACH_OVER_100_DEDUP_ERROR" in b for b in mfail["blockers"]))
        self.assertEqual(self.ok("media-attention-referee", "--channel-reach", "tv:65", "--channel-reach", "digital:55",
                                 "--claimed-total-reach-pct", "84", "--performance-share-pct", "40",
                                 "--avg-frequency", "4.0", "--retail-media-dba-match-score", "9")["gate"], "MEDIA_PLAN_SOUND")

        prfail, code = run_wb(self.state, "price-procurement-room", "--proposed-fee", "100000",
                              "--requested-discount-pct", "20", "--delivery-cost", "70000", "--floor-margin-pct", "20")
        self.assertEqual(code, 2)
        self.assertEqual(self.ok("price-procurement-room", "--proposed-fee", "100000", "--requested-discount-pct", "10",
                                 "--delivery-cost", "65000", "--floor-margin-pct", "20",
                                 "--get-concession", "24-month retainer lock")["gate"], "GIVE_GET_APPROVED")

        sem = self.ok("strat-semiotics-codes", "--category", "PVC Windows",
                      "--residual", "Blueprints", "--dominant", "Smiling family by sunny window",
                      "--emergent", "Urban decibel silence ritual")
        self.assertEqual(sem["status"], "PASS")
        pbs = {x["name"] for x in self.ok("playbook-list")["playbooks"]}
        self.assertTrue({"produce-hero-film", "defend-account-ops"}.issubset(pbs))

    def test_wayfind_guides_lost_and_agency_queries(self):
        listed = self.ok("wayfind", "--list")
        self.assertEqual(listed["status"], "OK")
        self.assertEqual(len(listed["scenarios"]), 6)

        lost = self.ok("wayfind", "--query", "yolumu kaybettim nereden baslayayim")
        self.assertEqual(lost["matched_scenario"]["id"], "start")
        self.assertTrue(lost["starter_prompt_tr"])
        self.assertGreaterEqual(len(lost["recovery_steps"]), 3)

        rev = self.ok("wayfind", "--query", "musteri revizyonda logo buyutelim dedi")
        self.assertEqual(rev["matched_scenario"]["id"], "shield")
        self.assertEqual(rev["recommended_playbook"]["name"], "shield-turkey-launch")

        film = self.ok("wayfind", "--scenario", "production")
        self.assertEqual(film["recommended_playbook"]["name"], "produce-hero-film")
        self.assertIn("as-talent-sonic-production", [s["skill"] for s in film["recommended_skills"]])


if __name__ == "__main__":
    unittest.main()
