"""Package consistency tests: 22 skills, frontmatter contracts, generated-file drift, docs."""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

EXPECTED_SKILLS = {
    "as-prompt-fixer", "as-local-advisor", "as-decision-review", "as-local-debug", "as-web-search",
    "as-deep-research", "as-wide-search", "as-evidence-audit", "as-delivery-verify",
    "as-artifact-studio", "as-session-handoff", "as-spec-builder", "as-code-review",
    "as-knowledge-capture", "as-data-analysis", "as-devil-advocate", "as-question-contract",
    "as-decision-journal", "as-get-more-perspective",
    "as-skill-evolve", "as-grill-improve", "as-competing-hypotheses",
    "as-brief-deconstructor", "as-creative-director-review", "as-agency-president",
    "as-ai-visual-director", "as-pitch-deck-craft",
    "as-design-asset-studio", "as-editorial-showcase",
    "as-award-jury-simulator", "as-brand-strategy-architect", "as-newbiz-chemistry-radar",
    "as-cfo-effectiveness-lab", "as-turkey-risk-shield", "as-agency-pricing-architect",
    "as-idea-divergence-engine", "as-strategy-concept-comparator", "as-integrative-synthesizer", "as-geo-share-of-model",
    "as-talent-sonic-production", "as-turkish-copy-verbal-studio", "as-stakeholder-media-architect",
}

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
DESC_RE = re.compile(r"^description:\s*(.+)$", re.M)


def frontmatter(text):
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if km and km.group(2).strip() and not km.group(2).strip().startswith((">", "|")):
            fm[km.group(1)] = km.group(2).strip().strip('"')
    return fm


class TestSkillLayer(unittest.TestCase):
    def test_expected_skills_present(self):
        found = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(found, EXPECTED_SKILLS, f"skill set mismatch: {found ^ EXPECTED_SKILLS}")

    def test_frontmatter_contract(self):
        """name matches the directory; description present, single-line, <= 1024 chars (ZCode)."""
        for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
            with self.subTest(skill=skill_md.parent.name):
                text = skill_md.read_text(encoding="utf-8")
                fm = frontmatter(text)
                self.assertEqual(fm.get("name"), skill_md.parent.name)
                self.assertIn("description", fm)
                self.assertLessEqual(len(fm["description"]), 1024)
                self.assertIn("suite: serhat-local-advisor", text)
                self.assertIn("from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!", text)
                self.assertLessEqual(len(text), 100 * 1024)
                self.assertIn("compatibility:", text)

    def test_workbench_copies_match_root(self):
        root_wb = (ROOT / "workbench.py").read_bytes()
        for skill in sorted(EXPECTED_SKILLS):
            copy = ROOT / "skills" / skill / "scripts" / "workbench.py"
            self.assertTrue(copy.is_file(), f"missing workbench copy for {skill}")
            self.assertEqual(copy.read_bytes(), root_wb, f"drifted copy: {skill}")

    def test_openai_yaml_present_and_valid(self):
        for skill in sorted(EXPECTED_SKILLS):
            yml = ROOT / "skills" / skill / "agents" / "openai.yaml"
            self.assertTrue(yml.is_file(), f"missing openai.yaml for {skill}")
            text = yml.read_text(encoding="utf-8")
            self.assertIn("display_name:", text)
            self.assertIn("allow_implicit_invocation: true", text)

    def test_references_present_per_skill(self):
        required = {
            "as-prompt-fixer": {"interpretation-rules.md"},
            "as-local-advisor": {"advisory-modes.md", "answer-standards.md"},
            "as-decision-review": {"scoring-guide.md", "reversibility-classes.md"},
            "as-local-debug": {"hypothesis-discipline.md", "escalation.md"},
            "as-web-search": {"host-tools.md", "quick-verification-protocol.md"},
            "as-deep-research": {"research-protocol.md", "source-quality.md", "synthesis-standard.md"},
            "as-wide-search": {"matrix-method.md"},
            "as-evidence-audit": {"audit-rules.md"},
            "as-delivery-verify": {"level-selection.md"},
            "as-artifact-studio": {"writing-standards.md"},
            "as-session-handoff": {"handoff-protocol.md", "state-inventory.md"},
            "as-spec-builder": {"acceptance-criteria.md", "task-breakdown.md"},
            "as-code-review": {"severity-model.md", "review-checklist.md"},
            "as-knowledge-capture": {"entry-standards.md", "lifecycle.md"},
            "as-data-analysis": {"dataset-intake.md", "computation-ledger.md", "pitfalls.md"},
            "as-devil-advocate": {"challenge-discipline.md", "attack-categories.md",
                           "premortem-protocol.md", "outside-view.md",
                           "second-order-effects.md", "falsification.md",
                           "cognitive-biases.md"},
            "as-question-contract": {"contract-fields.md", "vague-terms.md"},
            "as-decision-journal": {"journal-discipline.md", "calibration.md"},
            "as-get-more-perspective": {"panel-roles.md", "tinyfish-evidence.md",
                                    "synthesis-rules.md", "delphi-and-lenses.md"},
            "as-skill-evolve": {"evolution-protocol.md", "evidence-and-limits.md"},
            "as-grill-improve": {"rumelt-and-assumptions.md", "frontier-grilling.md",
                                 "dialectic-synthesis.md"},
            "as-competing-hypotheses": {"ach-protocol.md"},
            "as-brief-deconstructor": {"karbonat-brief-craft.md"},
            "as-creative-director-review": {"production-and-rok.md"},
            "as-agency-president": {"agency-economics.md"},
            "as-ai-visual-director": {"visual-consistency-and-video.md"},
            "as-pitch-deck-craft": {"deck-visual-qa.md", "brand-creative-decks.md"},
            "as-design-asset-studio": {"profiles-social-poster.md", "infographic-21x21-matrix.md", "theme-palettes.md"},
            "as-editorial-showcase": {"editorial-magazine-system.md", "microsite-and-design-tokens.md"},
            "as-award-jury-simulator": {"award-rubrics-turkey.md"},
            "as-brand-strategy-architect": {"ehrenberg-bass-strategy.md"},
            "as-newbiz-chemistry-radar": {"cmo-chemistry-playbook.md"},
            "as-cfo-effectiveness-lab": {"ipa-system1-benchmarks.md"},
            "as-turkey-risk-shield": {"reklam-kurulu-2026-and-linc.md"},
            "as-agency-pricing-architect": {"ai-era-agency-pricing.md"},
            "as-idea-divergence-engine": {"goldenberg-and-diversity.md"},
            "as-strategy-concept-comparator": {"debiased-comparison-protocol.md"},
            "as-integrative-synthesizer": {"integrative-synthesis-protocol.md"},
            "as-geo-share-of-model": {"geo-share-of-model-guide.md"},
            "as-talent-sonic-production": {"talent-production-and-sonic.md"},
            "as-turkish-copy-verbal-studio": {"turkish-verbal-craft.md"},
            "as-stakeholder-media-architect": {"b2b2c-and-media-referee.md"},
        }
        for skill, refs in required.items():
            for ref in refs:
                p = ROOT / "skills" / skill / "references" / ref
                self.assertTrue(p.is_file(), f"missing {skill}/references/{ref}")
                self.assertGreater(len(p.read_text(encoding="utf-8")), 500, f"too thin: {ref}")

    def test_templates_present(self):
        pairs = [
            ("as-decision-review", "adr.md"),
            ("as-decision-review", "decision-spec.json"),
            ("as-artifact-studio", "technical-report.md"),
            ("as-artifact-studio", "executive-summary.md"),
            ("as-artifact-studio", "presentation-outline.md"),
            ("as-artifact-studio", "data-schema.md"),
            ("as-artifact-studio", "incident-postmortem.md"),
            ("as-local-advisor", "advisory-brief.md"),
            ("as-data-analysis", "analysis-report.md"),
            ("as-devil-advocate", "challenge-report.md"),
            ("as-prompt-fixer", "prompt-brief.md"),
            ("as-question-contract", "question-contract.md"),
            ("as-decision-journal", "decision-entry.md"),
            ("as-get-more-perspective", "panel-report.md"),
            ("as-skill-evolve", "evolved-skill-brief.md"),
            ("as-grill-improve", "grill-report.md"),
            ("as-competing-hypotheses", "ach-matrix.md"),
            ("as-brief-deconstructor", "creative-brief.md"),
            ("as-creative-director-review", "cd-review.md"),
            ("as-agency-president", "president-desk.md"),
            ("as-ai-visual-director", "production-bible.md"),
            ("as-pitch-deck-craft", "deck-qa.md"),
            ("as-design-asset-studio", "asset-brief.md"),
            ("as-editorial-showcase", "editorial-brief.md"),
            ("as-award-jury-simulator", "award-case.md"),
            ("as-brand-strategy-architect", "brand-architecture.md"),
            ("as-newbiz-chemistry-radar", "cmo-door-opener.md"),
            ("as-cfo-effectiveness-lab", "cfo-effectiveness-memo.md"),
            ("as-turkey-risk-shield", "turkey-risk-shield.md"),
            ("as-agency-pricing-architect", "pricing-architecture.md"),
            ("as-idea-divergence-engine", "idea-territories.md"),
            ("as-strategy-concept-comparator", "concept-comparison.md"),
            ("as-integrative-synthesizer", "integrative-synthesis.md"),
            ("as-geo-share-of-model", "geo-share-of-model.md"),
            ("as-talent-sonic-production", "production-ppm-brief.md"),
            ("as-turkish-copy-verbal-studio", "verbal-identity.md"),
            ("as-stakeholder-media-architect", "b2b2c-stakeholder-matrix.md"),
        ]
        for skill, tpl in pairs:
            self.assertTrue((ROOT / "skills" / skill / "templates" / tpl).is_file(),
                            f"missing {skill}/templates/{tpl}")

    def test_artifact_templates_start_with_purpose_comment(self):
        for tpl in sorted((ROOT / "skills" / "as-artifact-studio" / "templates").glob("*.md")):
            first = tpl.read_text(encoding="utf-8").lstrip().splitlines()[0]
            self.assertTrue(first.startswith("<!--"), f"{tpl.name} must start with a purpose comment")

    def test_examples_have_real_json_outputs(self):
        for skill in sorted(EXPECTED_SKILLS):
            examples = list((ROOT / "skills" / skill / "examples").glob("*.md"))
            self.assertGreaterEqual(len(examples), 1, f"{skill} has no examples")
            for ex in examples:
                text = ex.read_text(encoding="utf-8")
                self.assertIn("```json", text, f"{ex} has no JSON output block")
                blocks = re.findall(r"```json\n(.*?)```", text, re.S)
                self.assertGreaterEqual(len(blocks), 1)
                for b in blocks:
                    json.loads(b)  # every JSON block must parse

    def test_skill_md_commands_exist_in_workbench(self):
        """Every $WB command mentioned in SKILL.md bodies must be a real subcommand."""
        import workbench
        parser = workbench.build_parser()
        sub = [a for a in parser._actions if hasattr(a, "choices") and isinstance(a.choices, dict)][0]
        known = set(sub.choices.keys())
        for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
            text = skill_md.read_text(encoding="utf-8")
            for cmd in re.findall(r"\$WB\s+([a-z][a-z0-9-]+)", text):
                self.assertIn(cmd, known, f"{skill_md.parent.name} references unknown command '{cmd}'")


class TestSharedLayer(unittest.TestCase):
    def test_shared_references_exist(self):
        for ref in ("README.md", "architecture-and-boundaries.md", "evidence-ledger-schema.md",
                    "host-compatibility.md", "citation-and-reporting-standard.md"):
            self.assertTrue((ROOT / "references" / ref).is_file(), f"missing references/{ref}")

    def test_shared_templates_exist(self):
        for tpl in ("README.md", "AGENTS.snippet.md", "adr-template.md",
                    "executive-research-report.md", "wide-comparison-matrix.md",
                    "bug-escalation-brief.md"):
            self.assertTrue((ROOT / "templates" / tpl).is_file(), f"missing templates/{tpl}")

    def test_plugin_manifests(self):
        for mf in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
                   ".codex-plugin/plugin.json", ".agents/plugins/marketplace.json"):
            p = ROOT / mf
            self.assertTrue(p.is_file(), f"missing {mf}")
            json.loads(p.read_text(encoding="utf-8"))  # must parse
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["version"], "5.9.0")
        self.assertEqual(plugin["name"], "serhat-local-advisor")
        # Claude Code auto-discovers skills/ at the plugin root; a manifest `skills`
        # key would only *add* directories and double-register the skills.
        self.assertNotIn("skills", plugin)
        self.assertTrue((ROOT / "skills").is_dir())

    def test_repo_root_marketplace_resolves_plugin_chain(self):
        """/plugin marketplace add <repo> needs .claude-plugin/marketplace.json at the
        REPO ROOT; its plugin source must point at a directory that actually contains
        a plugin manifest and every skill."""
        repo_root = ROOT.parent
        if not (repo_root / "INSTALL.md").is_file():
            self.skipTest("not in the repository layout (e.g. running from an installed plugin)")
        market = repo_root / ".claude-plugin" / "marketplace.json"
        self.assertTrue(market.is_file(),
                        "repo root has no .claude-plugin/marketplace.json — Claude Code "
                        "cannot add this repository as a plugin marketplace")
        data = json.loads(market.read_text(encoding="utf-8"))
        entries = data.get("plugins", [])
        self.assertTrue(entries, "root marketplace.json lists no plugins")
        for entry in entries:
            src = entry["source"].lstrip("./")
            plugin_dir = repo_root / src
            self.assertTrue((plugin_dir / ".claude-plugin" / "plugin.json").is_file(),
                            f"marketplace source '{entry['source']}' has no plugin manifest")
            manifest = json.loads((plugin_dir / ".claude-plugin" / "plugin.json")
                                  .read_text(encoding="utf-8"))
            self.assertEqual(manifest["name"], entry["name"],
                             "marketplace entry name and plugin manifest name disagree")
            skills_dir = plugin_dir / "skills"
            skill_mds = sorted(skills_dir.glob("*/SKILL.md"))
            self.assertGreaterEqual(len(skill_mds), 42,
                                    "plugin ships fewer than the expected 42 skills")

    def test_every_skill_md_documents_the_runtime(self):
        """Every SKILL.md must tell the agent how to resolve $WB — the note is what
        keeps plugin installs (no host rules file) self-contained."""
        for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
            text = skill_md.read_text(encoding="utf-8")
            self.assertIn("scripts/workbench.py", text,
                          f"{skill_md.parent.name} does not document its workbench runtime")


    def test_host_compatibility_covers_six_hosts(self):
        text = (ROOT / "references" / "host-compatibility.md").read_text(encoding="utf-8")
        for host in ("Codex", "Claude Code", "ZCode", "Cursor", "OpenCode", "AGENTS.md"):
            self.assertIn(host, text)

    def test_evidence_schema_documents_v30_ledgers(self):
        text = (ROOT / "references" / "evidence-ledger-schema.md").read_text(encoding="utf-8")
        for ledger in ("spec_ledger.json", "review_ledger.json", "kb_ledger.json"):
            self.assertIn(ledger, text)


class TestVersionConsistency(unittest.TestCase):
    def test_versions_align_everywhere(self):
        import workbench
        import install
        self.assertEqual(workbench.VERSION, "5.9.0")
        self.assertEqual(install.VERSION, "5.9.0")
        gen = (ROOT / "tools" / "generate_shared.py").read_text(encoding="utf-8")
        self.assertIn('VERSION = "5.9.0"', gen)
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["version"], "5.9.0")
        manifest_like = (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
        # The advertised skill count must track the skills that actually ship,
        # and every skill directory must be in the generator registry — a skill
        # missing from SKILL_INTERFACES drifts silently (no workbench resync).
        skill_dirs = sorted(d.name for d in (ROOT / "skills").iterdir() if (d / "SKILL.md").is_file())
        self.assertIn(f'"{len(skill_dirs)} provider-neutral skills', manifest_like)
        gen = (ROOT / "tools" / "generate_shared.py").read_text(encoding="utf-8")
        for name in skill_dirs:
            self.assertIn(f'"{name}":', gen, f"skills/{name} missing from SKILL_INTERFACES")

    def test_skill_spec_lint(self):
        """Open-standard SKILL.md limits plus Claude plugin structure rules (sources: agentskills.io spec, Claude Code plugin docs)."""
        total = 0
        for d in sorted((ROOT / "skills").iterdir()):
            md = d / "SKILL.md"
            if not md.is_file():
                continue
            text = md.read_text(encoding="utf-8")
            fm = re.match(r"---\n(.*?)\n---\n", text, re.S).group(1)
            name = re.search(r"^name:\s*(.+)$", fm, re.M).group(1).strip()
            desc = re.search(r"^description:\s*(.+)$", fm, re.M).group(1).strip()
            self.assertEqual(name, d.name)
            self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertLessEqual(len(name), 64)
            self.assertLessEqual(len(desc), 1024, f"{name} description over 1024")
            self.assertLess(text.count("\n"), 500, f"{name} SKILL.md over 500 lines")
            self.assertNotIn("\\", " ".join(re.findall(r"(?:scripts|references)/[^\s`]+", text)), f"{name}: backslash path")
            total += len(desc)
        self.assertLess(total, 8000, "combined skill listing too large for a 1% context budget")

    def test_plugin_has_no_cowork_incompatible_components(self):
        self.assertFalse((ROOT / "bin").exists(), "bin/ makes claude.ai and Cowork reject the plugin")
        for bad in ("skills", "hooks", "agents", "commands"):
            self.assertFalse((ROOT / ".claude-plugin" / bad).exists(), f".claude-plugin/{bad} silently fails to load")
        self.assertFalse((ROOT / "hooks").exists(), "hooks run outside the sandbox; the suite ships none")
        self.assertFalse((ROOT / ".mcp.json").exists(), "the suite must not bundle MCP servers")

    def test_trigger_query_set_covers_every_skill(self):
        data = json.loads((ROOT / "tests" / "trigger-queries.json").read_text(encoding="utf-8"))["skills"]
        skill_dirs = sorted(d.name for d in (ROOT / "skills").iterdir() if (d / "SKILL.md").is_file())
        self.assertEqual(sorted(data), skill_dirs)
        for name, q in data.items():
            self.assertGreaterEqual(len(q["should_trigger"]), 3, name)
            self.assertGreaterEqual(len(q["near_miss"]), 2, name)
            self.assertEqual(len(set(q["should_trigger"]) & set(q["near_miss"])), 0, name)

    def test_mcp_research_reference_ships_with_research_skills(self):
        ref = (ROOT / "skills" / "as-web-search" / "references" / "mcp-research-tools.md").read_text(encoding="utf-8")
        for skill in ("as-web-search", "as-deep-research", "as-wide-search"):
            p = ROOT / "skills" / skill / "references" / "mcp-research-tools.md"
            self.assertEqual(p.read_text(encoding="utf-8"), ref, f"{skill} copy drifted")
            self.assertIn("mcp-research-tools.md", (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8"))

    def test_local_advisor_has_hypothesis_review(self):
        base = ROOT / "skills" / "as-local-advisor"
        skill = (base / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("--mode hypothesis", skill)
        self.assertIn("Prefer a check over a question", skill)
        std = (base / "references" / "answer-standards.md").read_text(encoding="utf-8")
        for part in ("Verdict", "The deciding evidence", "What the theory missed", "Verified / unverified"):
            self.assertIn(part, std)
        self.assertIn("## hypothesis", (base / "references" / "advisory-modes.md").read_text(encoding="utf-8"))
        ex = (base / "examples" / "hypothesis-review.md").read_text(encoding="utf-8")
        self.assertIn('"mode": "hypothesis"', ex)

    def test_consult_loop_chains_existing_skills_with_stop_rules(self):
        base = ROOT / "skills" / "as-local-advisor"
        loop = (base / "references" / "consult-loop.md").read_text(encoding="utf-8")
        skills = {d.name for d in (ROOT / "skills").iterdir() if (d / "SKILL.md").is_file()}
        for name in ("as-question-contract", "as-deep-research", "as-get-more-perspective", "as-devil-advocate", "as-evidence-audit"):
            self.assertIn(name, skills)
            self.assertIn(f"`{name}`", loop)
        for word in ("BLOCK", "PROCEED_WITH_GUARDS", "PROCEED", "SPLIT_PANEL", "At most 2 re-research rounds"):
            self.assertIn(word, loop)
        skill = (base / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("--mode consult", skill)
        self.assertIn("references/consult-loop.md", skill)
        self.assertIn("without the options section", skill)  # step 3 no longer contradicts the hypothesis shape
        self.assertIn("hypothesis and consult modes", skill)

    def test_cli_versions(self):
        for script in ("workbench.py", "install.py"):
            proc = subprocess.run([sys.executable, str(ROOT / script), "--version"],
                                  capture_output=True, text=True, timeout=60)
            self.assertEqual(proc.returncode, 0)
            self.assertIn("5.9.0", proc.stdout + proc.stderr)


class TestDocs(unittest.TestCase):
    def test_readme_covers_all_skills_and_hosts(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        for skill in EXPECTED_SKILLS:
            self.assertIn(f"`{skill}`", text, f"README missing skill {skill}")
        for host in ("claude", "codex", "zcode", "cursor", "opencode", "generic"):
            self.assertIn(host, text, f"README missing host {host}")

    def test_changelog_has_300_entry(self):
        text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("## 3.0.0", text)

    def test_rule_templates_routing_table_complete(self):
        for tpl in ("AGENTS.template.md", "CLAUDE.template.md", "CURSOR_RULE.template.mdc"):
            text = (ROOT / tpl).read_text(encoding="utf-8")
            for skill in EXPECTED_SKILLS:
                self.assertIn(skill, text, f"{tpl} routing table missing {skill}")
            self.assertIn("{{WORKBENCH}}", text)


class TestHostManifests(unittest.TestCase):
    def test_portable_and_zcode_manifests_in_sync(self):
        """The Codex portable manifest and the ZCode recommended manifest track the runtime version."""
        import workbench
        manifests = {
            "plugin.json": ROOT / "plugin.json",
            ".zcode-plugin/plugin.json": ROOT / ".zcode-plugin" / "plugin.json",
        }
        for rel, path in manifests.items():
            with self.subTest(manifest=rel):
                self.assertTrue(path.is_file(), f"missing {rel}")
                data = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(data.get("name"), "serhat-local-advisor")
                self.assertEqual(data.get("version"), workbench.VERSION)


if __name__ == "__main__":
    unittest.main()
