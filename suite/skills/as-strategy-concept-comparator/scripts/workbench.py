#!/usr/bin/env python3
"""
Serhat Local Advisor — Karbonat President & Creative Director Edition (v5.3.0).
from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!

A deterministic, zero-dependency Python 3 CLI runtime built on local-advisor-suite v5.0,
tailored for Agency President & Creative Director leadership at Karbonat (karbonat.com)
and optimized for Claude Desktop, Cowork, Claude Code, Codex, ZCode, Cursor and OpenCode:
  - as-brief-deconstructor (brief-*): real commercial problem, consumer tension, platform idea, Brand Team scope
  - as-creative-director-review (cd-*): 6-axis creative scoring, Full-Shoot vs Hybrid AI-CGI vs Full-AI production matrix, RÖK pre-flight
  - as-agency-president (agency-*): Pitch Go/No-Go ROI gate, retainer burn & scope-creep audit, Marka Takımı protection
  - as-ai-visual-director (vis-*): vendor-neutral AI visual/video direction — code vs generation, reference-first real people, canonical anchors, video shot staging & accuracy QA loop
  - as-pitch-deck-craft (deck-*): Claude Desktop pitch deck & client doc blueprint, brand-creative anti-AI-slop rules, wall-of-text guard, placeholder scan & visual QA loop
  - as-design-asset-studio (asset-*): HTML/CSS/SVG social visuals, posters, 21x21 infographics & 10 curated Theme Factory palettes for Claude Desktop Artifacts
  - as-editorial-showcase (editorial-*): magazine-quality landscape editorial reports & self-contained campaign microsite HTML prototypes
  - + agency & pitch panel presets, campaign & agency-pitch devil-advocate archetypes, and 4 Karbonat playbooks.

Original Local Advisor & Deep Research Workbench foundation:

A deterministic, zero-dependency Python 3 CLI runtime that supports portable
skills across Codex CLI, Claude Code, ZCode, Cursor, OpenCode, and any
AGENTS.md-compatible agent without connecting to any hosted research vendor
or hidden third-party API.

Capabilities:
1. Advisory & Decision Engine:
   - Structured intake, option matrix scoring, sensitivity checks, ADR generation.
2. Scoped Local File Inspector & Debugger:
   - Strictly bounded to an explicit `--project-root`.
   - Rejects home-directory sweeps, parent traversal (`..`), symlink escapes,
     secret files (`.env`, `.ssh`, keys), and binary dumps.
   - Hypothesis ledger with a hard 2-failed-attempt circuit breaker.
3. Local Deep Research & Evidence Ledger:
   - Research plan initialization with sub-questions, entity matrix, and query budgets.
   - Canonical URL normalization and deduplication.
   - Source registration (from host-fetched pages or local files) with SHA-256 content hashing.
   - Atomic claim extraction with mandatory quote spans, source IDs, and confidence tiers.
   - Contradiction detection and explicit knowledge-gap tracking.
   - Safe public HTTPS URL fetching (`fetch-url`) with private-IP/SSRF blocking and caching.
4. Evidence Audit & Delivery Verification:
   - Automated verification that every claim maps to a fetched source and non-empty quote.
   - Markdown report citation linter (verifies inline `[Anchor](URL)` links against ledger).
   - Observable command verification runner for delivery gates.
5. v2.1 extensions (same JSON contract, same --state-dir):
   - research-score / research-gaps / research-resolve / research-pack
   - wide-table (entity x field matrix, every cell bound to a ledger claim)
   - decision-score sensitivity block, adr-new / adr-check
   - verify-delivery L0-L4 ladder (--check LEVEL:CMD, --require)
   - debug-report, handoff-check, artifact-list / artifact-new, selfcheck
6. v3.0 additions (additive only; every v2.1 command and flag still works):
   - doctor (environment + installation health check across all six hosts)
   - as-spec-builder ledger: spec-new / spec-criterion / spec-task / spec-check
     (goal -> user stories -> Given/When/Then acceptance criteria -> tasks
      that must verify at least one criterion each)
   - as-code-review ledger: review-init / review-finding / review-report
     (severity-graded findings with a deterministic FAIL verdict when any
      BLOCKING finding is open)
   - knowledge base: kb-add / kb-search / kb-export
     (sourced or explicitly-assumed Q&A entries, offline deterministic
      keyword search, markdown export)
7. v3.2 additions (additive only):
   - data analysis ledger: data-register / data-finding / data-gap /
     data-report (dataset pinned by SHA-256, every number logged as a
     finding carrying the re-runnable command or formula that produced
     it, gaps declared instead of guessed, answer numbers linted
     against the findings before the report renders)
8. v3.4 additions (additive only):
   - load-skills depth system: --core renders a run-from-this-card brief
     (skill + 3-step core loop + first command + stop rule, zero file
     reading) so quick asks skip the full protocol; every prompt routing
     also returns a deterministic suggested_depth (core / compact / full)
     so the agent spends context only when the ask is worth it
9. v3.5 additions (additive only):
   - as-devil-advocate red-team protocols: devil-plan (archetype attack
     plans for build / launch / migrate / hire / buy / process),
     devil-premortem (the failure story, written before the challenges),
     devil-outside (reference class + base rate; a bad base rate with no
     argued adjustment auto-opens a SERIOUS optimism-bias challenge),
     devil-consequence (L1 -> L2 -> L3 'and then what?' chains). The
     CHALLENGE.md verdict now renders premortem, outside view and
     second-order sections plus a protocols_used summary.
10. v3.6 additions (additive only):
   - as-question-contract ledger: qc-pin / qc-check / qc-assume (pin the
     question, the decision it informs and the consumer before spending
     tokens; deterministic vague-term scan with the clarifying question
     each vague word demands; a READY / NEEDS_INPUT gate; assumptions
     recorded where the question was ambiguous, to be stated in the
     answer's caveat)
11. v3.7 additions (additive only):
   - decision journal: journal-log / journal-resolve / journal-report
     (decisions logged with falsifiable predictions, confidence and a
     review date; resolved HIT / MISS / PARTIAL against reality with the
     lesson; calibration report per confidence band with an
     overconfidence verdict and overdue-entry tracking)
12. v3.8 additions (additive only):
   - playbooks: playbook-list / playbook-show — five pre-composed skill
     chains (decide, investigate, build, launch, debug) with per-step
     gates and handoff rules; orchestration without a state machine
13. v4.0: the suite grows from a skill collection into an advisory
    system — depth-aware routing (core/compact/full with suggested_depth),
    a red-team protocol stack (premortem, outside view, second-order
    chains, archetype attack plans), a pre-flight question contract, a
    decision journal with calibration scoring, and five playbooks that
    compose the skills into end-to-end chains with gates.
14. v4.1 additions (additive only):
   - as-get-more-perspective advisory panel: panel-open (convene the board —
     five default seats or a custom roster), panel-evidence (quoted
     observations on the table, gathered via the TinyFish search/fetch
     pattern or the suite's own fetch-url; the skeptic and finance
     seats may not speak without them), panel-voice (independent,
     role-mandated opinions — a skeptic without a named risk and trigger
     signal is refused at the door, finance without a digit-bearing
     anchor likewise, and two seats may not read the same speech),
     panel-cross (seat-to-seat challenges that stay OPEN until answered),
     panel-synth (mechanical verdict: UNANIMOUS_SUPPORT /
     SUPPORT_WITH_CONDITIONS / MAJORITY_SUPPORT_WITH_DISSENT /
     SPLIT_PANEL — manufactured agreement is forbidden, a split stays a
     split, and a finance dissent is never buried under a majority).
15. v4.4 additions (additive only):
   - advise-check: deterministic lint of an advisory draft against
     answer-standards.md before it is delivered — verdict presence for
     hypothesis reviews, a command (not a question) as deciding evidence,
     confidence label, verified/unverified note, calibrated wording and
     citation-anchor hygiene. Reuses the intake's recorded mode unless
     --mode overrides it.
   - advise-intake --reversibility (R0-R3) and a suggested_next list in
     the response: consult loop for consult mode or R2/R3 decisions,
     as-decision-review for option-heavy modes, advise-run-check for
     hypothesis mode, advise-check before every delivery.
   - advise-intake also returns recalled_hypotheses: past kb entries
     tagged 'hypothesis' that rhyme with the question, so the advisor
     remembers what the user guessed wrong before.
16. v4.6 additions (additive only):
   - advise-run-check: executes a whitelisted read-only inspection
     command (ls/cat/stat/ps/df/pm2 info|logs|list/docker ps|logs|
     images/kubectl get|logs/curl localhost-only/find without
     -delete/-exec, no shell operators) to settle a hypothesis with
     real output instead of handing commands back. Every run is logged
     to advisory_checks.json as citable evidence.
17. v5.0 additions (additive only; every v2.1-v4.7 command preserved):
   - as-skill-evolve: evidence-hardened non-destructive skill evolution
     (evolve-adapt / evolve-reflect / evolve-probe / evolve-promote /
     evolve-rollback / evolve-prune / evolve-status / evolve-verify).
     Canonical SKILL.md stays immutable & SHA-256 pinned; ephemeral-first
     request-time specialization; durable overlays gated by held-out +
     preservation regression budget, anti-sycophancy/monotonicity checks,
     hard 5-slot capacity cap, and byte-for-byte snapshot rollback with
     blast-radius audit.
   - as-grill-improve: Socratic frontier grilling + Rumelt Strategy Kernel +
     2x2 Assumption Map + Double Crux + Dialectic Synthesis
     (grill-open / grill-node / grill-frontier / grill-answer / grill-crux /
     grill-synthesize).
   - as-get-more-perspective v2: domain lens presets (board/strategy/idea/
     temporal/hats), custom --lens, Delphi Round-2 stance updates
     (panel-revise), and blindspot/groupthink audit (panel-blindspot).
   - as-devil-advocate v3: 5 new strategic/idea archetypes (idea/strategy/
     pricing/pitch/research-claim), evidence-backed cognitive bias audit
     (devil-bias), and Red-Team rival counter-thesis (devil-counter).
   - as-competing-hypotheses: CIA ACH disconfirmation matrix + diagnosticity
     sensitivity (ach-init / ach-evidence / ach-rate / ach-sensitivity /
     ach-report).
   - 3 new playbooks: forge-idea, stress-test-strategy, evolve-and-run.
   - research-add-source default excerpt limit raised 4000 -> 16000
     (--excerpt-limit configurable).

Network policy: the only command that can open a socket is `fetch-url`, and only
with --allow-network. Every other command is offline and deterministic.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html.parser
import ipaddress
import json
import math
import os
import re
import shlex
import socket
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


VERSION = "3.0.0"
DEFAULT_STATE_DIR = ".local-workbench"
MAX_FILE_BYTES = 512 * 1024  # 512 KB cap for scoped local file reads
MAX_SCAN_FILES = 200
MAX_FETCH_BYTES = 1024 * 1024  # 1 MB cap for explicit URL fetches

FORBIDDEN_DIR_NAMES = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".tox",
    ".mypy_cache",
    ".pytest_cache",
    "dist",
    "build",
    ".next",
    ".nuxt",
    ".idea",
    ".vscode",
}

SENSITIVE_FILE_PATTERNS = (
    r"^\.env(\..+)?$",
    r".*\.pem$",
    r".*\.key$",
    r"^id_rsa.*",
    r"^id_ed25519.*",
    r"^\.netrc$",
    r"^\.npmrc$",
    r"^\.pypirc$",
    r"^credentials\.json$",
    r"^secrets\..*$",
)


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()


def sha256_file(path: Path) -> str:
    """Hash a file in 1 MiB chunks (used to pin dataset identity)."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonicalize_url(raw_url: str) -> str:
    """Normalize URL for deduplication while preserving meaningful query params."""
    parsed = urllib.parse.urlsplit(raw_url.strip())
    scheme = parsed.scheme.lower() or "https"
    netloc = parsed.netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    path = re.sub(r"/+", "/", parsed.path or "/")
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    # Drop tracking parameters
    query_pairs = urllib.parse.parse_qsl(parsed.query, keep_blank_values=True)
    filtered_pairs = [
        (k, v)
        for (k, v) in query_pairs
        if not k.lower().startswith(("utm_", "fbclid", "gclid", "mc_cid", "mc_eid"))
    ]
    filtered_pairs.sort()
    query = urllib.parse.urlencode(filtered_pairs)
    return urllib.parse.urlunsplit((scheme, netloc, path, query, ""))


class WorkbenchError(Exception):
    """Structured error for predictable CLI failures."""

    def __init__(self, code: str, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details or {}


class HTMLTextExtractor(html.parser.HTMLParser):
    """Minimal HTML-to-clean-text extractor using Python standard library."""

    SKIP_TAGS = {"script", "style", "noscript", "svg", "head", "template"}

    def __init__(self) -> None:
        super().__init__()
        self._skip_depth = 0
        self.title: str = ""
        self._in_title = False
        self._chunks: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        if t in self.SKIP_TAGS:
            self._skip_depth += 1
        elif t == "title":
            self._in_title = True
        elif t in {"p", "div", "section", "article", "br", "li", "tr", "h1", "h2", "h3", "h4"}:
            self._chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in self.SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
        elif t == "title":
            self._in_title = False
        elif t in {"p", "div", "section", "article", "li", "tr", "h1", "h2", "h3", "h4"}:
            self._chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if self._in_title and not self.title:
            self.title = " ".join(data.split()).strip()
        if self._skip_depth == 0:
            cleaned = " ".join(data.split())
            if cleaned:
                self._chunks.append(cleaned + " ")

    def get_text(self) -> str:
        raw = "".join(self._chunks)
        lines = [" ".join(line.split()) for line in raw.splitlines()]
        non_empty = [line for line in lines if line]
        return "\n".join(non_empty)


def ensure_state_dir(state_dir: Path) -> Path:
    state_dir.mkdir(parents=True, exist_ok=True)
    return state_dir


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False, sort_keys=True)
        f.write("\n")
    tmp.replace(path)


def validate_scoped_path(project_root: Path, target_path: Path) -> Path:
    """
    Enforce strict project-root containment:
    - Target must resolve inside resolved project_root.
    - Reject symlink escapes.
    - Reject sensitive credential files.
    """
    root_resolved = project_root.resolve(strict=True)
    # Check raw relative components for parent traversal before resolving
    try:
        candidate = (project_root / target_path) if not target_path.is_absolute() else target_path
    except Exception as exc:
        raise WorkbenchError("INVALID_PATH", f"Invalid path: {target_path}") from exc

    if candidate.is_symlink():
        raise WorkbenchError(
            "SYMLINK_BLOCKED",
            f"Refusing to read symlink directly: {candidate}",
            {"path": str(candidate)},
        )

    resolved = candidate.resolve(strict=False)
    try:
        rel = resolved.relative_to(root_resolved)
    except ValueError as exc:
        raise WorkbenchError(
            "SCOPE_VIOLATION",
            f"Path '{target_path}' escapes project root '{root_resolved}'. Never scan outside the active repository.",
            {"project_root": str(root_resolved), "attempted_path": str(resolved)},
        ) from exc

    for part in rel.parts:
        if part in {".ssh", ".aws", ".gnupg"}:
            raise WorkbenchError(
                "SENSITIVE_DIR_BLOCKED",
                f"Access to sensitive directory '{part}' is prohibited.",
                {"path": str(rel)},
            )

    filename = resolved.name
    for pattern in SENSITIVE_FILE_PATTERNS:
        if re.match(pattern, filename, re.IGNORECASE):
            raise WorkbenchError(
                "SENSITIVE_FILE_BLOCKED",
                f"Access to sensitive file '{filename}' is prohibited.",
                {"path": str(rel)},
            )

    return resolved


def is_binary_bytes(sample: bytes) -> bool:
    if not sample:
        return False
    if b"\x00" in sample:
        return True
    non_text = sum(1 for b in sample if b < 9 or (13 < b < 32))
    return (non_text / len(sample)) > 0.30


def check_public_ip(hostname: str) -> None:
    """Block localhost, private networks, link-local, and metadata IPs (SSRF guard)."""
    if hostname.lower() in {"localhost", "localhost.localdomain"}:
        raise WorkbenchError("PRIVATE_HOST_BLOCKED", f"Host '{hostname}' is local and blocked.")
    try:
        infos = socket.getaddrinfo(hostname, None)
    except socket.gaierror as exc:
        raise WorkbenchError("DNS_RESOLUTION_FAILED", f"Could not resolve host '{hostname}': {exc}") from exc

    for info in infos:
        ip_str = info[4][0]
        ip_obj = ipaddress.ip_address(ip_str)
        if (
            ip_obj.is_private
            or ip_obj.is_loopback
            or ip_obj.is_link_local
            or ip_obj.is_multicast
            or ip_obj.is_reserved
            or ip_obj.is_unspecified
        ):
            raise WorkbenchError(
                "PRIVATE_IP_BLOCKED",
                f"Host '{hostname}' resolved to non-public IP '{ip_str}'. Refusing connection.",
                {"hostname": hostname, "ip": ip_str},
            )


# ============================================================================
# Subcommand Implementations
# ============================================================================


WAYFINDER_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": "start",
        "title": "İlk kullanım / Yolumu kaybettim",
        "keywords": ["basla", "ilk", "nasil", "kayboldum", "bilmiyorum", "yardim", "rehber", "karisik", "prompt", "start", "lost", "help", "guide"],
        "playbook": "decide",
        "reason": "Önce ne istediğini netleştirip dağınık talebi temiz bir karara veya plana çevirerek başla.",
        "skills": ["as-prompt-fixer", "as-question-contract", "as-local-advisor"],
        "starter_prompt_tr": "Nereden başlayacağımı bilmiyorum. Şu anki durumum: [2 cümle yaz]. Önce soruyu netleştir, sonra bana en uygun playbook ve skill sırasını öner.",
    },
    {
        "id": "pitch",
        "title": "Konkür / Yeni müşteri kazanma",
        "keywords": ["konkur", "pitch", "yeni musteri", "rfp", "cmo", "sunum", "teklif", "kazan", "deck", "newbiz"],
        "playbook": "win-pitch",
        "reason": "Karbonat kuralı: önce Go/No-Go ROI kapısından geç, sonra brief'i parçalayıp sunumu ve kırmızı takım testini kur.",
        "skills": ["as-agency-president", "as-brief-deconstructor", "as-pitch-deck-craft", "as-newbiz-chemistry-radar"],
        "starter_prompt_tr": "Yeni bir konkur daveti geldi: [marka / tahmini yıllık fee / rakip sayısı]. Önce Go/No-Go ROI kapısını çalıştır, uygunsa brief'i ayır ve sunum iskeletini kur.",
    },
    {
        "id": "strategy",
        "title": "Marka stratejisi, CFO bütçe & GEO",
        "keywords": ["strateji", "cfo", "butce", "cep", "dba", "marka", "geo", "aeo", "b2b2c", "usta", "bayi", "mimar", "medya", "perakende", "esov", "ipa"],
        "playbook": "architect-brand",
        "reason": "Marka mimarisi, CFO bütçe savunması, çok paydaşlı B2B2C veya AI arama görünürlüğü (GEO) için doğru rota.",
        "skills": ["as-brand-strategy-architect", "as-cfo-effectiveness-lab", "as-stakeholder-media-architect", "as-geo-share-of-model"],
        "starter_prompt_tr": "[Marka] için Head of Strategy masasını aç: CEP/DBA haritasını çıkar, kategori görsel kodlarını tara ve bütçe savunması için IPA/eSOV özetini hazırla.",
    },
    {
        "id": "creative",
        "title": "Yaratıcı fikir, kıyaslama & sentez",
        "keywords": ["fikir", "konsept", "yaratici", "klise", "karsilastir", "sentez", "goldenberg", "sec", "ideation", "compare", "synthesize"],
        "playbook": "diverge-compare-synthesize",
        "reason": "Klişeleri kırarak farklı alanlar üret, önyargısız turnuvayla sırala ve en iyi iki fikri sulandırmadan birleştir.",
        "skills": ["as-idea-divergence-engine", "as-strategy-concept-comparator", "as-integrative-synthesizer"],
        "starter_prompt_tr": "[Marka] için Goldenberg 6/16 ile 4 farklı yaratıcı alan üret, Bradley-Terry ile karşılaştır ve en güçlü 2 fikri Hidden Gem ile sulandırmadan sentezle.",
    },
    {
        "id": "production",
        "title": "Film, ünlü, ses, metin & ödül",
        "keywords": ["film", "produksiyon", "unlu", "vampir", "ppm", "radyo", "ses", "jingle", "metin", "slogan", "copy", "acikhava", "effie", "felis", "kristal", "odul", "triple-bid", "sonic"],
        "playbook": "produce-hero-film",
        "reason": "Ünlü riski, 3 yapım teklifi kıyası, radyo/jingle temposu, Türkçe metin kontrolü ve ödül jürisi simülasyonu.",
        "skills": ["as-talent-sonic-production", "as-turkish-copy-verbal-studio", "as-award-jury-simulator", "as-creative-director-review"],
        "starter_prompt_tr": "Yeni kampanya filmimiz için ünlü vampir etkisi testi yap, 30 sn radyo metnini sonic kurallarla ve Türkçe sözlü kimlikle denetle, ardından Effie jürisi simülasyonu çalıştır.",
    },
    {
        "id": "shield",
        "title": "Hukuk, linç, revizyon & COO kalkanı",
        "keywords": ["hukuk", "reklam kurulu", "ceza", "linc", "kriz", "revizyon", "logo", "sozlesme", "ai act", "telif", "indirim", "satinalma", "hhi", "burnout", "turnover", "qbr", "retainer", "msa"],
        "playbook": "shield-turkey-launch",
        "reason": "Yayın öncesi hukuk/linç riskini kes, müşteri revizyonlarını nörobilimle triyajla, sözleşme ve kârlılık kalkanını çalıştır.",
        "skills": ["as-turkey-risk-shield", "as-brief-deconstructor", "as-agency-president", "as-agency-pricing-architect"],
        "starter_prompt_tr": "Yayın öncesi acil kontrol: [reklam metni / müşteri revizyon talebi]. 1 Ağustos 2026 Reklam Kurulu ceza riskini, linç ihtimalini ve revizyon triyajını çıkar.",
    },
]


def cmd_wayfind(args: argparse.Namespace) -> Dict[str, Any]:
    """Guide lost or unsure users to the right Karbonat scenario, playbook,
    ordered skill chain and ready-to-paste Turkish starter prompt."""
    if args.list:
        return {
            "status": "OK",
            "version": VERSION,
            "total_skills": len(SKILL_ROUTES),
            "total_playbooks": len(PLAYBOOKS),
            "scenarios": [
                {
                    "id": s["id"],
                    "title": s["title"],
                    "playbook": s["playbook"],
                    "skills": s["skills"],
                }
                for s in WAYFINDER_SCENARIOS
            ],
            "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
        }

    chosen = None
    query = (args.query or "").strip()
    if args.scenario:
        chosen = next((s for s in WAYFINDER_SCENARIOS if s["id"] == args.scenario), None)
    if chosen is None and query:
        folded = _fold(query)
        best_score = 0
        for s in WAYFINDER_SCENARIOS:
            score = sum(2 for kw in s["keywords"] if _fold(kw) in folded)
            if score > best_score:
                best_score = score
                chosen = s
    if chosen is None:
        chosen = WAYFINDER_SCENARIOS[0]

    direct_hits = _route_prompt(query) if query else []
    ordered_skills: List[str] = []
    for h in direct_hits[:3]:
        if h["skill"] not in ordered_skills:
            ordered_skills.append(h["skill"])
    for sk in chosen["skills"]:
        if sk not in ordered_skills and len(ordered_skills) < 4:
            ordered_skills.append(sk)

    pb_name = chosen["playbook"]
    pb = PLAYBOOKS.get(pb_name, {})
    return {
        "status": "OK",
        "version": VERSION,
        "query": query or None,
        "matched_scenario": {
            "id": chosen["id"],
            "title": chosen["title"],
            "reason": chosen["reason"],
        },
        "recommended_playbook": {
            "name": pb_name,
            "purpose": pb.get("purpose", ""),
            "steps": [
                {"skill": step.get("skill", ""), "gate": step.get("gate", "")}
                for step in pb.get("chain", [])
            ],
        },
        "recommended_skills": [
            {
                "skill": sk,
                "wants_tr": SKILL_ROUTES[sk].get("wants_tr") or SKILL_ROUTES[sk].get("wants"),
                "core": SKILL_ROUTES[sk].get("core"),
                "first_command": SKILL_ROUTES[sk].get("first_command"),
                "stop_rule": SKILL_ROUTES[sk].get("stop_rule"),
            }
            for sk in ordered_skills
            if sk in SKILL_ROUTES
        ],
        "starter_prompt_tr": chosen["starter_prompt_tr"],
        "recovery_steps": [
            "1) Ne yapmak istediğini tek cümleyle yaz ve 'wayfind --query \"...\"' çalıştır.",
            "2) Önerilen playbook zincirindeki ilk skill'i starter_prompt_tr ile başlat.",
            "3) Sonucu doğrulamadan bitirme: her skill'in stop_rule kapısını kontrol et.",
        ],
        "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
    }


def cmd_havas_meaningful_audit(args: argparse.Namespace) -> Dict[str, Any]:
    """Deep Meaningful Brands™ equity audit with greenwashing/purpose-washing penalty cap & Converged.AI plan."""
    f = max(0.0, min(10.0, args.functional))
    p = max(0.0, min(10.0, args.personal))
    c_raw = max(0.0, min(10.0, args.collective))
    a = max(0.0, min(10.0, args.adaptability))
    claim_text = (args.claim_text or "").strip()
    fold_claim = _fold(claim_text)
    proof_count = max(0, int(args.proof_count or 0))

    gw_terms = [
        "eco-friendly", "100% green", "carbon neutral", "saving the planet", "net zero",
        "sustainable future", "planet positive", "zero impact", "doga dostu", "surdurulebilir gelecek",
        "karbon notr", "yesil marka", "dunyayi kurtar",
    ]
    gw_hits = [t for t in gw_terms if t in fold_claim]
    purpose_washing_risk = bool(gw_hits and proof_count < 2)
    c_eff = min(c_raw, 5.0) if purpose_washing_risk else c_raw

    score = round((f * 0.30 + p * 0.25 + c_eff * 0.25 + a * 0.20) * 10, 1)
    # Trust resilience band aligned to Meaningful Brands™ benchmark (~+63% trust index for top tier)
    trust_tier = (
        "HIGH_MEANINGFUL_TRUST" if score >= 78 else
        "COMPETITIVE_MEANINGFUL" if score >= 65 else
        "AT_APATHY_RISK_78PCT"
    )
    gate = "MEANINGFUL_READY" if score >= 65.0 and not purpose_washing_risk else "REWORK_MEANINGFUL_GAPS"

    gaps = []
    actions = []
    if f < 6:
        gaps.append("Functional equity weak (<6/10): tangible utility is unproven.")
        actions.append("Add 1 third-party performance benchmark or concrete CX friction removed.")
    if p < 6:
        gaps.append("Personal equity weak (<6/10): daily human life delta is unclear.")
        actions.append("Reframe around saved time, reduced anxiety, or recurring daily ritual.")
    if purpose_washing_risk:
        gaps.append(f"PURPOSE-WASHING CAP APPLIED: Unsubstantiated claims ({', '.join(gw_hits)}) with only {proof_count} proof point(s). Collective capped {c_raw} -> {c_eff}.")
        actions.append("Replace vague green slogans with audited KPIs (scope, baseline year, verifier) OR supply >=2 third-party proofs.")
    elif c_eff < 6:
        gaps.append("Collective equity weak (<6/10): low societal/community credibility.")
        actions.append("Anchor 1 verifiable community or supply-chain action before pitching purpose.")
    if a < 6:
        gaps.append("Dynamic Adaptability weak (<6/10): static annual campaign cadence.")
        actions.append("Connect Converged.AI weekly telemetry loop to iterate creative/media monthly.")

    return {
        "status": "PASS" if gate == "MEANINGFUL_READY" else "FAIL",
        "gate": gate,
        "brand": args.brand,
        "meaningful_score": score,
        "trust_tier": trust_tier,
        "apathy_benchmark_note": "Global Meaningful Brands baseline: ~78% of brands could disappear without consumers caring; top meaningful brands index sharply higher on trust.",
        "pillars": {
            "functional_30pct": f,
            "personal_25pct": p,
            "collective_25pct_raw": c_raw,
            "collective_25pct_effective": c_eff,
            "dynamic_adaptability_20pct": a,
        },
        "purpose_washing_risk": purpose_washing_risk,
        "greenwash_hits": gw_hits,
        "proof_count": proof_count,
        "gaps": gaps,
        "next_90_day_actions": actions or ["Proceed to Havas Village One-P&L & Converged.AI activation blueprint."],
        "converged_pillars_required": ["Intelligence", "Design", "Activate", "Measurement"],
        "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
    }


def cmd_havas_village_pnl(args: argparse.Namespace) -> Dict[str, Any]:
    """Check Havas Village One-P&L discipline integration, silo risk & Converged.AI pillar ownership."""
    discs = sorted({d.strip().title() for d in (args.discipline or []) if d.strip()})
    cv = sorted({c.strip().title() for c in (args.converged_pillar or []) if c.strip()})
    required_cv = ["Intelligence", "Design", "Activate", "Measurement"]
    missing_cv = [p for p in required_cv if p not in cv]
    silo_conflict = bool(args.separate_pnl_targets)
    integrated = len(discs) >= 3 and not missing_cv and not silo_conflict
    risks = []
    if len(discs) < 3:
        risks.append(f"Only {len(discs)} discipline(s) active; Havas Village target is >=3 (Creative, Media, CX, PR, Health).")
    if missing_cv:
        risks.append(f"Missing Converged.AI pillars: {', '.join(missing_cv)}.")
    if silo_conflict:
        risks.append("Separate discipline P&L targets detected — creates fee-cannibalization & fragmented client advice.")
    return {
        "status": "PASS" if integrated else "WARN",
        "gate": "ONE_PNL_INTEGRATED" if integrated else "SILO_RISK",
        "account": args.account,
        "disciplines_active": discs,
        "converged_pillars_active": cv,
        "converged_pillars_missing": missing_cv,
        "separate_pnl_targets": silo_conflict,
        "risks": risks,
        "operating_blueprint": {
            "governance": "Single Client Managing Partner + unified One-P&L scorecard",
            "weekly_ritual": "30-min Village pod sync covering Intelligence -> Design -> Activate -> Measurement",
            "shared_kpis": ["Net client retention & meaningful lift", "Cross-discipline blended AGI margin", "Time from signal to live asset"],
        },
        "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
    }


def cmd_eu_us_ad_audit(args: argparse.Namespace) -> Dict[str, Any]:
    """Cross-border compliance risk engine: EU AI Act Art. 50, US FTC/BIPA, UK ASA, GDPR/CCPA & TR 6502."""
    markets = sorted({m.strip().upper() for m in args.markets.split(",") if m.strip()})
    copy_text = (args.copy_text or "").strip()
    fold_copy = _fold(copy_text)
    turnover = max(0.0, float(args.annual_turnover_eur or 0.0))

    eu_max_penalty = max(15_000_000.0, round(turnover * 0.03, 0)) if "EU" in markets and turnover > 0 else (15_000_000.0 if "EU" in markets else 0.0)
    gdpr_max_penalty = max(20_000_000.0, round(turnover * 0.04, 0)) if any(m in markets for m in ["EU", "UK"]) and turnover > 0 else (20_000_000.0 if any(m in markets for m in ["EU", "UK"]) else 0.0)

    findings: List[Dict[str, str]] = []
    if args.uses_ai and "EU" in markets and not args.ai_disclosed:
        findings.append({
            "severity": "BLOCKER",
            "jurisdiction": "EU AI Act Art. 50",
            "issue": "Synthetic/AI media targeting EU lacks visible/audible disclosure & C2PA/machine-readable watermark.",
            "exposure": f"Up to EUR {int(eu_max_penalty):,} (EUR 15M or 3% global turnover).",
            "fix": "Add clear on-screen/audio disclosure on first exposure and verify provider C2PA provenance metadata.",
        })
    if args.uses_ai and "US" in markets and not args.ai_disclosed:
        findings.append({
            "severity": "BLOCKER",
            "jurisdiction": "US FTC Section 5 / Endorsement Guides",
            "issue": "AI avatars, virtual influencers or synthetic voice-overs require clear and conspicuous disclosure.",
            "exposure": "Federal injunction, civil penalties & consumer restitution orders.",
            "fix": "Display unambiguous 'Created with AI' / 'Synthetic voice' notice adjacent to the endorsement.",
        })
    if args.uses_voice_or_face_clone and "US" in markets and not args.consent_verified:
        findings.append({
            "severity": "BLOCKER",
            "jurisdiction": "US Biometric Privacy (e.g., IL BIPA)",
            "issue": "Voice/likeness cloning without explicit written biometric release & retention schedule.",
            "exposure": "Statutory damages per violation + class-action exposure.",
            "fix": "Execute written talent biometric release specifying territory, duration, revocation & deletion date.",
        })
    if args.uses_client_data_for_training and not args.consent_verified:
        findings.append({
            "severity": "BLOCKER",
            "jurisdiction": "GDPR / CCPA",
            "issue": "Training external AI models on EU/UK/US personal or client data without explicit verified consent.",
            "exposure": f"Up to EUR {int(gdpr_max_penalty):,} (GDPR max 4% global turnover).",
            "fix": "Enable zero-retention enterprise API/contractual opt-out or collect verifiable opt-in consent.",
        })
    if args.uses_ai and "UK" in markets and not args.human_reviewed:
        findings.append({
            "severity": "WARN",
            "jurisdiction": "UK ASA CAP / BCAP",
            "issue": "Synthetic product visuals/claims have not passed human misleadingness review.",
            "exposure": "ASA ad ban & public ruling.",
            "fix": "Document named human reviewer sign-off comparing visuals against real product output.",
        })

    # Claim-by-claim risky copy scan
    superlatives = ["#1", "number one", "best in europe", "guaranteed", "100% safe", "avrupanin 1 numarali", "en iyi", "en ucuz", "kesin sonuc"]
    green_claims = ["carbon neutral", "100% green", "eco-friendly", "zero emissions", "karbon notr", "doga dostu"]
    superlative_hits = [s for s in superlatives if s in fold_copy]
    green_hits = [g for g in green_claims if g in fold_copy]
    if superlative_hits:
        findings.append({
            "severity": "WARN",
            "jurisdiction": "EU/UK/US/TR Substantiation",
            "issue": f"Unsubstantiated absolute/superlative claim(s): {', '.join(superlative_hits)}.",
            "exposure": "Competitor challenge, ASA ban, FTC demand letter, or TR 6502 administrative fine.",
            "fix": "Attach dated independent study citation or soften to defensible comparative wording.",
        })
    if green_hits and ("EU" in markets or "UK" in markets):
        findings.append({
            "severity": "WARN",
            "jurisdiction": "EU Empowering Consumers / UK Green Claims",
            "issue": f"Generic environmental claim(s): {', '.join(green_hits)}.",
            "exposure": "Mandatory withdrawal & greenwashing enforcement.",
            "fix": "Specify exact lifecycle scope, baseline year, reduction % and third-party verifier.",
        })

    blockers = [f for f in findings if f["severity"] == "BLOCKER"]
    disclosures = {
        "EU_EN": "Contains AI-generated or synthetically altered media. Verified before release.",
        "US_FTC": "Disclosure: This endorsement/visual includes AI-generated elements.",
        "TR": "Bu içerikte yapay zekâ destekli görsel/ses unsurları kullanılmıştır.",
    }
    return {
        "status": "FAIL" if blockers else "PASS",
        "gate": "COMPLIANCE_BLOCKED" if blockers else "CROSS_BORDER_CLEARED",
        "campaign": args.campaign,
        "markets": markets,
        "blocker_count": len(blockers),
        "warning_count": len(findings) - len(blockers),
        "max_eu_ai_act_exposure_eur": eu_max_penalty,
        "max_gdpr_exposure_eur": gdpr_max_penalty,
        "findings": findings,
        "ready_to_paste_disclosures": disclosures,
        "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
    }


def cmd_cx_hub_margin_check(args: argparse.Namespace) -> Dict[str, Any]:
    """Deep HAVAS CX Global Delivery P&L simulator: FX stress tests, break-even utilization & onshore savings."""
    bill = float(args.bill_rate_eur)
    cost = float(args.delivery_cost_eur)
    team = max(1, int(args.team_size or 1))
    hours_yr = max(100, int(args.annual_billable_hours_per_fte or 1600))
    default_onshore = {"EU": 145.0, "UK": 155.0, "US": 165.0, "GLOBAL": 150.0}[args.region]
    onshore = float(args.onshore_rate_eur or default_onshore)

    margin_pct = round(((bill - cost) / bill) * 100, 1) if bill > 0 else 0.0
    annual_rev = round(bill * team * hours_yr * (args.utilization_pct / 100.0), 0)
    annual_cost = round(cost * team * hours_yr, 0)
    annual_gp = round(annual_rev - annual_cost, 0)
    client_onshore_savings = round((onshore - bill) * team * hours_yr * (args.utilization_pct / 100.0), 0)
    break_even_util = round((cost / bill) * 100, 1) if bill > 0 else 100.0

    # FX / local wage inflation stress test against fixed EUR/USD rate card
    stress_matrix = []
    for shock in [0, 15, 25, 40]:
        shocked_cost = cost * (1.0 + shock / 100.0)
        shocked_margin = round(((bill - shocked_cost) / bill) * 100, 1) if bill > 0 else 0.0
        stress_matrix.append({
            "local_cost_shock_pct": f"+{shock}%",
            "stressed_cost_eur_hr": round(shocked_cost, 2),
            "gross_margin_pct": shocked_margin,
            "healthy_above_35pct": shocked_margin >= 35.0,
        })

    flags = []
    if margin_pct < 35.0:
        flags.append(f"Gross margin {margin_pct}% is below 35% global delivery floor.")
    if args.overlap_hours < 3.0:
        flags.append(f"Timezone overlap ({args.overlap_hours}h) below 3h minimum for {args.region} pods.")
    if args.utilization_pct < 70.0:
        flags.append(f"Utilization ({args.utilization_pct}%) trails 75% benchmark.")
    elif args.utilization_pct > 88.0:
        flags.append(f"Utilization ({args.utilization_pct}%) signals burnout/attrition risk.")
    if stress_matrix[2]["gross_margin_pct"] < 35.0:
        flags.append("At +25% TRY wage/FX shock, gross margin drops under 35% — add quarterly FX indexation clause.")

    gate = "HUB_MARGIN_HEALTHY" if not flags else "HUB_REVIEW_REQUIRED"
    return {
        "status": "PASS" if not flags else "WARN",
        "gate": gate,
        "client": args.client,
        "region": args.region,
        "team_size_fte": team,
        "bill_rate_eur": bill,
        "delivery_cost_eur": cost,
        "onshore_benchmark_eur": onshore,
        "gross_margin_pct": margin_pct,
        "break_even_utilization_pct": break_even_util,
        "annual_revenue_eur": annual_rev,
        "annual_gross_profit_eur": annual_gp,
        "client_annual_savings_vs_onshore_eur": client_onshore_savings,
        "fx_wage_stress_test": stress_matrix,
        "flags": flags,
        "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
    }


def cmd_prosumer_shift_scan(args: argparse.Namespace) -> Dict[str, Any]:
    """Compare EU/US/TR Prosumer (top 15-20% early-adopter) cultural tension signals."""
    markets = [m.strip().upper() for m in args.markets.split(",") if m.strip()]
    adoption_gap = round(args.prosumer_score - args.mainstream_score, 1)
    stage = (
        "MAINSTREAM_READY" if adoption_gap >= 2.0 else
        "EARLY_SIGNAL" if adoption_gap >= 0.8 else
        "SATURATED_OR_FLAT"
    )
    return {
        "status": "PASS",
        "gate": stage,
        "trend": args.trend,
        "markets": markets,
        "prosumer_score_10": args.prosumer_score,
        "mainstream_score_10": args.mainstream_score,
        "lead_gap": adoption_gap,
        "recommendation": {
            "MAINSTREAM_READY": "Prosumers strongly lead mainstream — ideal window to anchor a differentiated EU/US/TR platform.",
            "EARLY_SIGNAL": "Emerging cultural tension — test with targeted digital/CX pilots before full ATL spend.",
            "SATURATED_OR_FLAT": "Little Prosumer lead — risk of cliché; reframe or discard.",
        }[stage],
        "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
    }


def cmd_thought_post_lint(args: argparse.Namespace) -> Dict[str, Any]:
    """Executive editorial audit: argument rigor, 210-char hook, engagement-bait, AI-slop & GEO JSON-LD."""
    text = (args.text or "").strip()
    fold = _fold(text)
    slop_terms = [
        "game-changer", "game changer", "in today's fast-paced world", "unlock the power",
        "synergy", "leverage", "delve", "devrim niteliginde", "ezber bozan", "cigir acan",
        "essiz", "sinir tanimayan",
    ]
    bait_terms = ["agree?", "thoughts?", "drop a comment", "comment below", "katiliyor musunuz", "sizce?", "like if you"]
    slop_hits = [t for t in slop_terms if t in fold]
    bait_hits = [t for t in bait_terms if t in fold]

    hook = text[:210]
    has_hook_tension = any(ch in hook for ch in ["?", ":", "—", "!", "%"]) or len(hook.split()) >= 10
    has_number = bool(re.search(r"\d+\s*(%|m|b|k|eur|usd|tl|x|yil|ay|saat)?", fold))
    has_source_hint = any(k in fold for k in ["http", "source", "kaynak", "study", "arastirma", "report", "rapor", "harvard", "havas", "ftc", "eu ai act", "yougov", "intellect"])
    has_counterpoint = any(k in fold for k in ["however", "but ", "yet ", "not ", "unless", "ancak", "fakat", "degil", "oysa", "buna karsin"])
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    long_paras = [i + 1 for i, p in enumerate(paragraphs) if len(p.split()) > 65]

    rigor = {
        "hook_tension_210": has_hook_tension,
        "numeric_evidence": has_number,
        "named_source_anchor": has_source_hint,
        "counterclaim_nuance": has_counterpoint,
        "scannable_pacing": not long_paras,
    }
    score = 100
    issues = []
    if not has_hook_tension:
        score -= 20; issues.append("Weak hook in first 210 chars (before LinkedIn 'see more' fold).")
    if slop_hits:
        score -= min(30, 10 * len(slop_hits)); issues.append(f"AI-slop / cliché terms: {', '.join(slop_hits)}.")
    if bait_hits:
        score -= 10; issues.append(f"Low-status engagement bait detected: {', '.join(bait_hits)}.")
    if not has_number:
        score -= 15; issues.append("Missing concrete numeric stat anchor (hurts executive authority & GEO citations).")
    if not has_source_hint:
        score -= 15; issues.append("Missing primary source/study anchor.")
    if not has_counterpoint:
        score -= 10; issues.append("No counterclaim/nuance marker ('however / yet / ancak / değil') — reads like one-sided advocacy.")
    if long_paras:
        score -= 10; issues.append(f"Wall-of-text paragraphs: {long_paras} (>65 words).")

    score = max(0, score)
    gate = "READY_TO_PUBLISH" if score >= 75 and not slop_hits and not bait_hits else "REVISE_DRAFT"
    first_sentence = re.split(r"(?<=[.!?])\s+", text)[0] if text else ""
    json_ld_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": f"What is the core takeaway on {args.topic or 'this leadership thesis'}?",
            "acceptedAnswer": {"@type": "Answer", "text": first_sentence[:260]},
        }],
    }
    return {
        "status": "PASS" if gate == "READY_TO_PUBLISH" else "WARN",
        "gate": gate,
        "authority_score": score,
        "rigor_checks": rigor,
        "char_count": len(text),
        "hook_preview_210": hook,
        "slop_hits": slop_hits,
        "engagement_bait_hits": bait_hits,
        "geo_citable": has_number and has_source_hint,
        "geo_faq_jsonld": json_ld_faq,
        "issues": issues,
        "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
    }


def cmd_newsletter_repurpose(args: argparse.Namespace) -> Dict[str, Any]:
    """Turn 1 essay/thesis into a 4-channel pack: LinkedIn + Newsletter A/B + GEO JSON-LD + Social thread."""
    topic = args.topic.strip()
    thesis = args.thesis.strip()
    audience = args.audience.strip()
    proof = (args.proof or "Add 1 verified stat + primary source link before publishing.").strip()
    return {
        "status": "OK",
        "gate": "REPURPOSE_PACK_READY",
        "topic": topic,
        "audience": audience,
        "channels": {
            "linkedin_post": {
                "hook_210": f"{thesis} Most leaders in {audience} miss the second-order shift.",
                "structure": [
                    "1) Hook (<=210 chars): sharp contrarian claim or question",
                    f"2) Evidence anchor: {proof}",
                    "3) Counterclaim / nuance line (what could prove this wrong?)",
                    "4) 3 scannable implications (1 line each)",
                    "5) Substantive peer question (no 'agree?' bait)",
                ],
            },
            "newsletter_edition": {
                "subject_a": f"{topic}: what actually changes in 2027",
                "subject_b": f"The quiet shift behind {topic}",
                "tldr": thesis,
                "sections": ["Opening Signal", "Evidence & Counter-Argument", "Playbook for Monday Morning"],
            },
            "geo_citable_block": {
                "definition": f"{topic} — {thesis}",
                "evidence_slot": proof,
                "faq_pair": f"Q: Why does {topic} matter for {audience}? A: {thesis}",
                "schema_jsonld": {
                    "@context": "https://schema.org",
                    "@type": "FAQPage",
                    "mainEntity": [{
                        "@type": "Question",
                        "name": f"Why does {topic} matter for {audience}?",
                        "acceptedAnswer": {"@type": "Answer", "text": f"{thesis} Evidence: {proof}"},
                    }],
                },
            },
            "social_thread": [
                f"1/ {thesis}",
                f"2/ Evidence check: {proof}",
                f"3/ Practical takeaway for {audience}: test small, measure trust & business lift, disclose AI transparently.",
            ],
        },
        "dedication": "from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!",
    }


def cmd_advise_intake(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    intake_path = state_dir / "advisory_intake.json"
    record = {
        "question": args.question.strip(),
        "context_summary": (args.context or "").strip(),
        "constraints": [c.strip() for c in (args.constraint or []) if c.strip()],
        "non_goals": [n.strip() for n in (args.non_goal or []) if n.strip()],
        "mode": args.mode,
        "reversibility": args.reversibility,
        "requires_repo_inspection": bool(args.requires_repo_inspection),
        "created_at": utc_now_iso(),
    }
    if not record["question"]:
        raise WorkbenchError("EMPTY_QUESTION", "Advisory question cannot be empty.")
    save_json(intake_path, record)
    followups: List[Dict[str, str]] = []
    if record["mode"] == "consult" or record["reversibility"] in {"R2", "R3"}:
        followups.append({
            "skill": "as-local-advisor consult mode",
            "why": "the decision is expensive to reverse or the user asked for depth",
            "first": "references/consult-loop.md",
        })
    if record["mode"] in {"tradeoff", "architecture"}:
        followups.append({
            "skill": "as-decision-review",
            "why": "real options are on the table — score them and write an ADR if the decision is real",
            "first": "decision-score --spec-file decision.json",
        })
    if record["mode"] == "hypothesis":
        followups.append({
            "skill": "advise-run-check",
            "why": "run the deciding-evidence commands yourself instead of handing them back",
            "first": "advise-run-check --command \"ls -la .next\"",
        })
    followups.append({
        "skill": "advise-check",
        "why": "lint the drafted answer against answer-standards.md before delivering it",
        "first": "advise-check --draft answer.md",
    })
    recalled = _recalled_hypotheses(
        Path(args.state_dir), record["question"], record["context_summary"]
    )
    return {
        "status": "OK",
        "artifact": str(intake_path),
        "policy": (
            "CONVERSATION_FIRST: Do not scan local files unless requires_repo_inspection=true "
            "and the user named a target path or error."
        ),
        "suggested_next": followups,
        "recalled_hypotheses": recalled,
        "intake": record,
    }


def _recalled_hypotheses(state_dir: Path, question: str, context: str, limit: int = 3) -> List[Dict[str, Any]]:
    """Surface past user hypotheses (kb entries tagged 'hypothesis') that rhyme with
    this question — the senior colleague who remembers you were wrong about X before."""
    kb_path = state_dir / KB_LEDGER_NAME
    if not kb_path.exists():
        return []
    ledger = load_json(kb_path, {})
    q_tokens = set(_kb_tokens(question + " " + context))
    if not q_tokens:
        return []
    hits: List[Dict[str, Any]] = []
    for e in ledger.get("entries", []):
        if "hypothesis" not in e.get("tags", []):
            continue
        e_tokens = set(_kb_tokens(e.get("question", "") + " " + e.get("answer", "")))
        score = len(q_tokens & e_tokens)
        if score:
            hits.append({
                "id": e["id"], "score": score,
                "question": e.get("question", ""),
                "answer": (e.get("answer", "") or "")[:300],
                "assumed": bool(e.get("assumed")),
            })
    hits.sort(key=lambda h: (-h["score"], h["id"]))
    return hits[:limit]


ADVISORY_VERDICT_RE = re.compile(
    r"\b(partly|partially)\s+(right|wrong)\b|\b(right|wrong)\b", re.IGNORECASE
)
ADVISORY_CONFIDENCE_RE = re.compile(
    r"(?i)(confidence|güven)\*{0,2}\s*[:=\-–]?\s*\**\s*(high|medium|low)\b"
)
ADVISORY_GENERIC_ANCHORS = {"source", "link", "here", "url", "website", "article", "click here"}
ADVISORY_MODES = [
    "architecture", "tradeoff", "code-review", "planning", "hypothesis", "consult", "general",
]


def audit_advisory_draft(md: str, mode: str) -> List[Dict[str, Any]]:
    """Deterministic lint of an advisory answer against answer-standards.md.

    Every issue carries a line number (when line-bound), a severity
    (blocking / warning) and the fix the standard demands. Heuristic by
    design: it checks the shape of the answer, never its truth.
    """
    lines = md.splitlines()
    issues: List[Dict[str, Any]] = []

    def add(kind: str, severity: str, fix: str, line_no: int = 0, text: str = "") -> None:
        item: Dict[str, Any] = {"type": kind, "severity": severity, "fix": fix}
        if line_no:
            item["line"] = line_no
        if text:
            item["text"] = text[:200]
        issues.append(item)

    has_verdict = bool(ADVISORY_VERDICT_RE.search(md))
    has_confidence = bool(ADVISORY_CONFIDENCE_RE.search(md))
    has_fence = "```" in md
    question_lines = [i + 1 for i, ln in enumerate(lines) if ln.rstrip().endswith("?")]
    has_verified_note = bool(re.search(r"(?i)\b(verified|unverified|doğrulan|teyit)", md))
    has_recommendation = bool(
        re.search(r"(?i)\b(recommend|suggest|öner|tavsiye|yapmalısın|yapılması)\b", md)
    )

    if mode == "hypothesis":
        if not has_verdict:
            add(
                "MISSING_VERDICT", "blocking",
                "Open with the verdict — right / partly right / wrong — in one sentence, with a confidence label.",
            )
        if not has_fence:
            add(
                "NO_COMMAND_EVIDENCE", "warning",
                "Give the deciding evidence as a command the user can run (fenced code block), not as a question.",
            )
        if not has_verified_note:
            add(
                "MISSING_VERIFIED_NOTE", "warning",
                "Close with what was verified (sources opened) and what was not.",
            )
    else:
        if not has_recommendation:
            add(
                "MISSING_RECOMMENDATION", "warning",
                "Lead with the recommendation — one unambiguous 'do X, because Y, unless Z' paragraph.",
            )

    if not has_confidence:
        add(
            "MISSING_CONFIDENCE", "blocking",
            "End with a confidence label (High / Medium / Low) and what evidence would move it.",
        )

    if len(question_lines) > 2:
        add(
            "QUESTION_HEAVY", "warning",
            "Prefer a check over a question: give the command to run and what each result means; "
            "ask at most one precise question per round.",
            line_no=question_lines[2],
            text=lines[question_lines[2] - 1].strip(),
        )

    for i, ln in enumerate(lines, start=1):
        m = OVERCLAIM_RE.search(ln)
        if m:
            add(
                "OVERCLAIM_LANGUAGE", "warning",
                "Remove the absolute wording or back it with verified evidence.",
                line_no=i, text=ln.strip(),
            )
        for anchor, url in LINK_RE.findall(ln):
            if anchor.strip().lower() in ADVISORY_GENERIC_ANCHORS or anchor.strip().lower().startswith("http"):
                add(
                    "GENERIC_OR_RAW_ANCHOR", "warning",
                    "Name the source in the anchor text — never 'source', 'link', 'here' or a raw URL.",
                    line_no=i, text=ln.strip()[:200],
                )

    return issues


def cmd_advise_check(args: argparse.Namespace) -> Dict[str, Any]:
    draft_path = Path(args.draft)
    if not draft_path.exists():
        raise WorkbenchError("FILE_NOT_FOUND", f"Draft file not found: {draft_path}")
    md = draft_path.read_text(encoding="utf-8", errors="replace")

    mode = args.mode
    if not mode:
        intake_path = Path(args.state_dir) / "advisory_intake.json"
        if intake_path.exists():
            try:
                mode = json.loads(intake_path.read_text(encoding="utf-8")).get("mode") or "general"
            except (json.JSONDecodeError, OSError):
                mode = "general"
        else:
            mode = "general"

    issues = audit_advisory_draft(md, mode)
    blocking = [i for i in issues if i["severity"] == "blocking"]
    warnings = [i for i in issues if i["severity"] == "warning"]
    passed = not blocking and not (args.strict and warnings)
    return {
        "status": "PASS" if passed else "FAIL",
        "draft": str(draft_path),
        "mode": mode,
        "blocking_count": len(blocking),
        "warning_count": len(warnings),
        "issues": issues,
        "checked_at": utc_now_iso(),
        "note": "Shape lint only — it checks the answer's structure against answer-standards.md, never its truth.",
    }


# Read-only inspection commands an advisory answer may run to settle a hypothesis.
# Anything that can write, execute code, reach the network off-box, or dump the
# environment is deliberately absent — the whitelist is the security boundary.
ADVISE_CHECK_EXES = {
    "ls", "cat", "head", "tail", "stat", "df", "du", "ps", "wc", "file",
    "uname", "uptime", "date", "pwd", "which", "grep", "rg", "tree", "ss",
    "pm2", "docker", "kubectl", "curl",
}
ADVISE_CHECK_SUBCOMMANDS = {
    "pm2": {"list", "ls", "info", "logs", "describe", "prettylist", "conf"},
    "docker": {"ps", "logs", "images", "inspect", "version", "info", "stats"},
    "kubectl": {"get", "logs", "describe", "top", "version"},
}
ADVISE_CHECK_FORBIDDEN_FLAGS = {"-delete", "-exec", "-execdir", "-ok", "-okdir", "-fprint", "-fprintf", "-fls"}
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1", "0.0.0.0"}
ADVISE_CHECK_MAX_OUTPUT = 8000


def _validate_advice_check_command(raw: str, argv: List[str]) -> str:
    """Return a normalized command string or raise CHECK_NOT_ALLOWED."""
    if not argv:
        raise WorkbenchError("EMPTY_COMMAND", "Give a command to run, e.g. --command \"ls -la .next\".")
    if re.search(r"[|;&<>`$(){}]", raw):
        raise WorkbenchError(
            "CHECK_NOT_ALLOWED",
            "Shell operators are not allowed — run one simple command per call "
            "(no pipes, redirects, substitutions or chaining).",
        )
    exe = argv[0]
    if "/" in exe or "\\" in exe:
        raise WorkbenchError("CHECK_NOT_ALLOWED", "Use the bare command name (ls, pm2, docker), not a path.")
    if exe not in ADVISE_CHECK_EXES:
        raise WorkbenchError(
            "CHECK_NOT_ALLOWED",
            f"'{exe}' is not on the read-only check whitelist: {sorted(ADVISE_CHECK_EXES)}. "
            "The advisor may inspect; it may not write, install, or execute arbitrary code.",
        )
    if exe in ADVISE_CHECK_SUBCOMMANDS:
        if len(argv) < 2 or argv[1].lstrip("-") not in ADVISE_CHECK_SUBCOMMANDS[exe]:
            raise WorkbenchError(
                "CHECK_NOT_ALLOWED",
                f"{exe} is limited to read-only subcommands: {sorted(ADVISE_CHECK_SUBCOMMANDS[exe])}.",
            )
    if exe == "find":
        bad = [a for a in argv[1:] if a.split("=", 1)[0] in ADVISE_CHECK_FORBIDDEN_FLAGS or a in ADVISE_CHECK_FORBIDDEN_FLAGS]
        if bad:
            raise WorkbenchError("CHECK_NOT_ALLOWED", f"find flags that write or execute are not allowed: {bad}")
    if exe == "curl":
        urls = [a for a in argv[1:] if re.match(r"^https?://", a)]
        if not urls:
            raise WorkbenchError("CHECK_NOT_ALLOWED", "curl checks must target a URL.")
        for u in urls:
            host = (urllib.parse.urlsplit(u).hostname or "").lower()
            if host not in LOCAL_HOSTS:
                raise WorkbenchError(
                    "CHECK_NOT_ALLOWED",
                    f"curl may only reach localhost services during advisory checks (got host '{host}'). "
                    "For public pages use fetch-url --allow-network instead.",
                )
    return " ".join(argv)


def cmd_advise_run_check(args: argparse.Namespace) -> Dict[str, Any]:
    try:
        argv = shlex.split(args.command)
    except ValueError as exc:
        raise WorkbenchError("BAD_COMMAND", f"Could not parse command: {exc}") from exc
    normalized = _validate_advice_check_command(args.command, argv)
    cwd = Path(args.cwd).expanduser()
    if not cwd.is_dir():
        raise WorkbenchError("BAD_CWD", f"--cwd is not a directory: {cwd}")

    timeout = max(1, min(int(args.timeout), 60))
    start = dt.datetime.now()
    try:
        proc = subprocess.run(
            argv, shell=False, capture_output=True, text=True,
            timeout=timeout, cwd=str(cwd),
        )
        code, timed_out = proc.returncode, False
        out, err = proc.stdout, proc.stderr
    except subprocess.TimeoutExpired as exc:
        dec = lambda b: b.decode("utf-8", "replace") if isinstance(b, bytes) else (b or "")
        code, timed_out = 124, True
        out, err = dec(exc.stdout), dec(exc.stderr) + f"\nTIMEOUT after {timeout}s"
    except FileNotFoundError as exc:
        raise WorkbenchError("COMMAND_NOT_FOUND", f"Executable not found: {argv[0]}") from exc

    record = {
        "command": normalized,
        "argv": argv,
        "cwd": str(cwd),
        "exit_code": code,
        "timed_out": timed_out,
        "duration_seconds": round((dt.datetime.now() - start).total_seconds(), 2),
        "ran_at": utc_now_iso(),
    }
    state_dir = ensure_state_dir(Path(args.state_dir))
    log_path = state_dir / "advisory_checks.json"
    log = load_json(log_path, {"checks": []})
    log.setdefault("checks", []).append(record)
    save_json(log_path, log)

    return {
        "status": "OK",
        "command": normalized,
        "exit_code": code,
        "timed_out": timed_out,
        "stdout": out[-ADVISE_CHECK_MAX_OUTPUT:],
        "stderr": err[-ADVISE_CHECK_MAX_OUTPUT:],
        "stdout_truncated": len(out) > ADVISE_CHECK_MAX_OUTPUT,
        "stderr_truncated": len(err) > ADVISE_CHECK_MAX_OUTPUT,
        "logged_to": str(log_path),
        "note": "Read-only whitelist run. Cite this output as verified evidence; it proves the command ran, not that the conclusion is right.",
    }


def cmd_decision_score(args: argparse.Namespace) -> Dict[str, Any]:
    spec_path = Path(args.spec_file)
    if not spec_path.exists():
        raise WorkbenchError("FILE_NOT_FOUND", f"Decision spec file not found: {spec_path}")
    spec = load_json(spec_path, {})
    criteria = spec.get("criteria", [])
    options = spec.get("options", [])
    if not criteria or not options:
        raise WorkbenchError(
            "INVALID_DECISION_SPEC",
            "Decision spec must include non-empty 'criteria' and 'options' lists.",
        )

    total_weight = sum(float(c.get("weight", 0)) for c in criteria)
    if total_weight <= 0:
        raise WorkbenchError("INVALID_WEIGHTS", "Sum of criterion weights must be > 0.")

    scored_options = []
    for opt in options:
        opt_name = opt.get("name", "Unnamed")
        scores = opt.get("scores", {})
        hard_fails = []
        weighted_sum = 0.0
        unknown_criteria = []
        breakdown = {}

        for crit in criteria:
            c_id = crit["id"]
            weight = float(crit.get("weight", 0)) / total_weight
            min_pass = crit.get("min_score")
            raw_val = scores.get(c_id)
            if raw_val is None or raw_val == "unknown":
                unknown_criteria.append(c_id)
                # Conservative neutral score for unknown (5.0 on 0-10 scale)
                numeric_val = 5.0
            else:
                numeric_val = float(raw_val)
                if min_pass is not None and numeric_val < float(min_pass):
                    hard_fails.append(f"{c_id} ({numeric_val} < min {min_pass})")

            weighted_sum += weight * numeric_val
            breakdown[c_id] = {
                "raw": raw_val if raw_val is not None else "unknown",
                "normalized_weight": round(weight, 4),
                "weighted_contribution": round(weight * numeric_val, 4),
            }

        scored_options.append(
            {
                "name": opt_name,
                "weighted_score": round(weighted_sum, 3),
                "disqualified": len(hard_fails) > 0,
                "disqualification_reasons": hard_fails,
                "unknown_criteria": unknown_criteria,
                "breakdown": breakdown,
                "risks": opt.get("risks", []),
            }
        )

    scored_options.sort(key=lambda x: (not x["disqualified"], x["weighted_score"]), reverse=True)
    eligible = [o for o in scored_options if not o["disqualified"]]
    recommended = eligible[0]["name"] if eligible else None

    result = {
        "status": "OK",
        "title": spec.get("title", "Decision Evaluation"),
        "recommended_option": recommended,
        "ranked_options": scored_options,
        "evaluated_at": utc_now_iso(),
    }
    result["sensitivity"] = decision_sensitivity(spec)
    if args.output:
        save_json(Path(args.output), result)
    return result


def cmd_scope_read(args: argparse.Namespace) -> Dict[str, Any]:
    project_root = Path(args.project_root)
    if not project_root.exists() or not project_root.is_dir():
        raise WorkbenchError("INVALID_PROJECT_ROOT", f"Project root does not exist: {project_root}")

    resolved = validate_scoped_path(project_root, Path(args.file))
    if args.debug_scope:
        enforce_debug_target(Path(args.state_dir), project_root, resolved)
    if not resolved.exists() or not resolved.is_file():
        raise WorkbenchError("FILE_NOT_FOUND", f"File not found inside project scope: {args.file}")

    size = resolved.stat().st_size
    if size > MAX_FILE_BYTES:
        raise WorkbenchError(
            "FILE_TOO_LARGE",
            f"File exceeds {MAX_FILE_BYTES} bytes ({size} bytes). Use narrow line ranges.",
            {"size": size, "max_bytes": MAX_FILE_BYTES},
        )

    raw_bytes = resolved.read_bytes()
    if is_binary_bytes(raw_bytes[:4096]):
        raise WorkbenchError("BINARY_FILE_BLOCKED", f"Refusing to read binary file: {args.file}")

    text = raw_bytes.decode("utf-8", errors="replace")
    all_lines = text.splitlines()
    start_line = max(1, int(args.start_line or 1))
    end_line = min(len(all_lines), int(args.end_line or len(all_lines)))
    if start_line > end_line and len(all_lines) > 0:
        raise WorkbenchError("INVALID_LINE_RANGE", f"start_line ({start_line}) > end_line ({end_line})")

    selected = all_lines[start_line - 1 : end_line]
    numbered = [f"{idx}: {line}" for idx, line in enumerate(selected, start=start_line)]
    return {
        "status": "OK",
        "project_root": str(project_root.resolve()),
        "file": str(resolved.relative_to(project_root.resolve())),
        "start_line": start_line,
        "end_line": end_line,
        "total_lines": len(all_lines),
        "sha256": sha256_text(text),
        "content": "\n".join(numbered),
    }


def cmd_scope_scan(args: argparse.Namespace) -> Dict[str, Any]:
    project_root = Path(args.project_root)
    if not project_root.exists() or not project_root.is_dir():
        raise WorkbenchError("INVALID_PROJECT_ROOT", f"Project root does not exist: {project_root}")
    root_resolved = project_root.resolve(strict=True)

    subpath = validate_scoped_path(root_resolved, Path(args.subpath or "."))
    if not subpath.exists() or not subpath.is_dir():
        raise WorkbenchError("SUBPATH_NOT_FOUND", f"Directory not found in scope: {args.subpath}")

    pattern = args.pattern
    regex = re.compile(pattern, re.IGNORECASE if args.ignore_case else 0) if pattern else None
    glob_filter = args.glob or "*"

    cap = max(1, min(int(getattr(args, "max_files", None) or MAX_SCAN_FILES), MAX_SCAN_FILES))
    matched_files: List[Dict[str, Any]] = []
    scanned_count = 0

    for dirpath, dirnames, filenames in os.walk(subpath, followlinks=False):
        if scanned_count >= cap:
            break
        # Prune forbidden directories in-place
        dirnames[:] = [
            d for d in sorted(dirnames) if d not in FORBIDDEN_DIR_NAMES and not d.startswith(".git")
        ]
        for fname in sorted(filenames):
            if scanned_count >= cap:
                break
            fpath = Path(dirpath) / fname
            if fpath.is_symlink():
                continue
            if not fpath.match(glob_filter):
                continue
            try:
                validate_scoped_path(root_resolved, fpath)
            except WorkbenchError:
                continue

            scanned_count += 1
            rel_str = str(fpath.relative_to(root_resolved))
            if regex is None:
                matched_files.append({"file": rel_str, "size": fpath.stat().st_size})
            else:
                if fpath.stat().st_size > MAX_FILE_BYTES:
                    continue
                raw = fpath.read_bytes()
                if is_binary_bytes(raw[:2048]):
                    continue
                lines = raw.decode("utf-8", errors="replace").splitlines()
                hits = []
                for idx, line in enumerate(lines, start=1):
                    if regex.search(line):
                        hits.append({"line": idx, "text": line[:200]})
                        if len(hits) >= 10:
                            break
                if hits:
                    matched_files.append({"file": rel_str, "matches": hits})

    return {
        "status": "OK",
        "project_root": str(root_resolved),
        "subpath": str(subpath.relative_to(root_resolved)),
        "scanned_files": scanned_count,
        "scan_cap": cap,
        "cap_reached": scanned_count >= cap,
        "results": matched_files,
    }


def cmd_debug_hypothesis(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    ledger_path = state_dir / "debug_ledger.json"
    ledger = load_json(
        ledger_path,
        {
            "symptom": "",
            "failed_attempts": 0,
            "circuit_breaker_tripped": False,
            "hypotheses": [],
        },
    )

    if args.symptom:
        ledger["symptom"] = args.symptom.strip()
    if args.target_file:
        ledger["target_files"] = sorted(set(ledger.get("target_files", [])) | {t.strip() for t in args.target_file if t.strip()})
    if args.repro:
        ledger["repro_command"] = args.repro.strip()

    if ledger["circuit_breaker_tripped"] and args.status == "PENDING":
        raise WorkbenchError(
            "CIRCUIT_BREAKER_TRIPPED",
            "Two hypotheses have already been falsified. Stop guessing, summarize the evidence, and escalate or request missing telemetry.",
            {"failed_attempts": ledger["failed_attempts"], "hypotheses": ledger["hypotheses"]},
        )

    if args.status is None:
        if not (args.symptom or args.target_file or args.repro):
            raise WorkbenchError("NOTHING_TO_RECORD", "Pass --status with a hypothesis, or --symptom/--target-file/--repro to record the case.")
        save_json(ledger_path, ledger)
        return {"status": "OK", "ledger_path": str(ledger_path), "case_recorded": True,
                "symptom": ledger.get("symptom", ""), "target_files": ledger.get("target_files", []),
                "repro_command": ledger.get("repro_command", ""),
                "next_action": "Run the repro, read the target with scope-read --debug-scope, then log H1 with --status PENDING.",
                "failed_attempts": ledger["failed_attempts"], "circuit_breaker_tripped": ledger["circuit_breaker_tripped"]}
    if not args.statement and not any(h["id"] == args.id for h in ledger["hypotheses"]):
        raise WorkbenchError("STATEMENT_REQUIRED", "A new hypothesis needs --statement (and --prediction).")

    hyp_id = args.id or f"H{len(ledger['hypotheses']) + 1}"
    existing = next((h for h in ledger["hypotheses"] if h["id"] == hyp_id), None)
    entry = {
        "id": hyp_id,
        "statement": args.statement or (existing["statement"] if existing else ""),
        "prediction": args.prediction or (existing["prediction"] if existing else ""),
        "test_command": args.test_command or (existing["test_command"] if existing else ""),
        "status": args.status,
        "evidence": args.evidence or (existing.get("evidence", "") if existing else ""),
        "updated_at": utc_now_iso(),
    }
    if existing:
        idx = ledger["hypotheses"].index(existing)
        ledger["hypotheses"][idx] = entry
    else:
        ledger["hypotheses"].append(entry)

    failed_count = sum(1 for h in ledger["hypotheses"] if h["status"] == "FALSIFIED")
    ledger["failed_attempts"] = failed_count
    ledger["circuit_breaker_tripped"] = failed_count >= 2

    save_json(ledger_path, ledger)
    return {
        "status": "OK",
        "ledger_path": str(ledger_path),
        "target_files": ledger.get("target_files", []),
        "next_action": (
            "STOP: run `debug-report` and hand the escalation brief to the user."
            if ledger["circuit_breaker_tripped"]
            else "Run the test command, then record CONFIRMED or FALSIFIED with --evidence."
        ),
        "failed_attempts": ledger["failed_attempts"],
        "circuit_breaker_tripped": ledger["circuit_breaker_tripped"],
        "active_hypothesis": entry,
    }


# ============================================================================
# Local Deep Research & Evidence Ledger Commands
# ============================================================================


def _load_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    ensure_state_dir(state_dir)
    path = state_dir / "research_ledger.json"
    ledger = load_json(
        path,
        {
            "topic": "",
            "mode": "deep-research",
            "max_queries": 12,
            "queries_executed": 0,
            "sub_questions": [],
            "entities": [],
            "query_log": [],
            "sources": {},
            "claims": [],
            "gaps": [],
            "created_at": utc_now_iso(),
            "updated_at": utc_now_iso(),
        },
    )
    return path, ledger


def cmd_research_init(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = Path(args.state_dir)
    path, _ = _load_ledger(state_dir)
    sub_questions = [
        {"id": f"Q{i+1}", "question": q.strip(), "status": "OPEN"}
        for i, q in enumerate(args.sub_question or [])
        if q.strip()
    ]
    entities = [e.strip() for e in (args.entity or []) if e.strip()]
    ledger = {
        "topic": args.topic.strip(),
        "mode": args.mode,
        "max_queries": int(args.max_queries),
        "queries_executed": 0,
        "sub_questions": sub_questions,
        "entities": entities,
        "fields": [f.strip() for f in (args.field or []) if f.strip()],
        "time_sensitive": bool(args.time_sensitive),
        "query_log": [],
        "sources": {},
        "claims": [],
        "gaps": [],
        "resolutions": {},
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    if not ledger["topic"]:
        raise WorkbenchError("EMPTY_TOPIC", "Research topic cannot be empty.")
    save_json(path, ledger)
    return {
        "status": "OK",
        "ledger_path": str(path),
        "topic": ledger["topic"],
        "max_queries": ledger["max_queries"],
        "sub_questions": sub_questions,
        "entities": entities,
    }


def cmd_research_log_query(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ledger(Path(args.state_dir))
    if ledger["queries_executed"] >= ledger["max_queries"]:
        raise WorkbenchError(
            "QUERY_BUDGET_EXHAUSTED",
            f"Query budget reached ({ledger['queries_executed']}/{ledger['max_queries']}). Stop searching and synthesize findings or record remaining gaps.",
            {
                "queries_executed": ledger["queries_executed"],
                "max_queries": ledger["max_queries"],
            },
        )

    q_norm = " ".join(args.query.strip().lower().split())
    duplicate = any(
        " ".join(item["query"].lower().split()) == q_norm for item in ledger["query_log"]
    )
    if duplicate and not args.allow_duplicate:
        raise WorkbenchError(
            "DUPLICATE_QUERY",
            f"Query '{args.query}' was already executed in this session. Reformulate with distinct terms or facet filters.",
        )

    entry = {
        "id": f"QRY-{len(ledger['query_log']) + 1}",
        "query": args.query.strip(),
        "sub_question_id": args.sub_question_id or "",
        "tool_used": args.tool_used or "host-native-search",
        "executed_at": utc_now_iso(),
    }
    ledger["query_log"].append(entry)
    ledger["queries_executed"] = len(ledger["query_log"])
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "query_entry": entry,
        "queries_executed": ledger["queries_executed"],
        "queries_remaining": ledger["max_queries"] - ledger["queries_executed"],
    }


RESEARCH_SOURCE_VIA = (
    "host-fetch", "tinyfish-fetch", "firecrawl-scrape", "fetch-url", "local-file", "user-provided",
    "tinyfish-deep-research", "firecrawl-agent",
    "host-search", "tinyfish-search", "firecrawl-search",
)
# Search results are pointers, never pages: register the page after fetching it.
RESEARCH_VIA_SNIPPET_ONLY = ("host-search", "tinyfish-search", "firecrawl-search")
# Synthesized reports are leads: the claim must be re-verified on the page they cite.
RESEARCH_VIA_SYNTHESIZED = ("tinyfish-deep-research", "firecrawl-agent")


def cmd_research_add_source(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ledger(Path(args.state_dir))
    raw_url = args.url.strip()
    if not raw_url:
        raise WorkbenchError("EMPTY_URL", "Source URL or URI cannot be empty.")

    canonical = canonicalize_url(raw_url) if raw_url.startswith(("http://", "https://")) else raw_url

    content_text = ""
    if args.content_file:
        cf = Path(args.content_file)
        if not cf.exists():
            raise WorkbenchError("FILE_NOT_FOUND", f"Content file not found: {cf}")
        content_text = cf.read_text(encoding="utf-8", errors="replace")
    elif args.excerpt:
        content_text = args.excerpt.strip()

    if not content_text:
        raise WorkbenchError(
            "EMPTY_SOURCE_CONTENT",
            "Source registration requires either --excerpt or --content-file from a fetched page. Search snippets alone are not authoritative.",
        )

    via = (getattr(args, "via", "") or "").strip()
    if via in RESEARCH_VIA_SNIPPET_ONLY:
        raise WorkbenchError(
            "SNIPPET_ONLY_VIA",
            f"--via {via} is a search result, not a page. Fetch the page first (host fetch, tinyfish-fetch, firecrawl-scrape or fetch-url) and register that.",
        )
    if via in RESEARCH_VIA_SYNTHESIZED and args.tier == "PRIMARY":
        raise WorkbenchError(
            "SYNTHESIZED_NOT_PRIMARY",
            f"--via {via} is a machine-written synthesis. Register it as SECONDARY or TERTIARY, or open the page it cites and register that page as PRIMARY.",
        )

    # Deduplicate by canonical URL if already present
    existing_id = None
    for sid, sdata in ledger["sources"].items():
        if sdata.get("canonical_url") == canonical:
            existing_id = sid
            break

    excerpt_limit = max(1000, min(int(getattr(args, "excerpt_limit", 16000) or 16000), 100000))
    source_id = args.source_id or existing_id or f"S{len(ledger['sources']) + 1}"
    source_record = {
        "id": source_id,
        "url": raw_url,
        "canonical_url": canonical,
        "title": args.title.strip(),
        "publisher": (args.publisher or "").strip(),
        "published_date": (args.published_date or "unknown").strip(),
        "source_tier": args.tier,
        "via": via or "unspecified",
        "content_sha256": sha256_text(content_text),
        "excerpt": content_text[:excerpt_limit],
        "excerpt_truncated": len(content_text) > excerpt_limit,
        "fetched_at": utc_now_iso(),
    }
    ledger["sources"][source_id] = source_record
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "source_id": source_id,
        "deduplicated": existing_id is not None,
        "canonical_url": canonical,
        "content_sha256": source_record["content_sha256"],
    }


def cmd_research_add_claim(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ledger(Path(args.state_dir))
    source_ids = [s.strip() for s in (args.source_id or []) if s.strip()]
    if not source_ids:
        raise WorkbenchError("MISSING_SOURCE_ID", "Every claim must reference at least one registered --source-id.")

    missing = [sid for sid in source_ids if sid not in ledger["sources"]]
    if missing:
        raise WorkbenchError(
            "UNKNOWN_SOURCE_ID",
            f"Claim references unregistered source IDs: {missing}. Register fetched sources first.",
            {"missing_source_ids": missing},
        )

    quote = (args.quote or "").strip()
    if len(quote) < 10:
        raise WorkbenchError(
            "QUOTE_TOO_SHORT",
            "Every claim requires a verbatim supporting quote (--quote) of at least 10 characters from the fetched source.",
        )

    # Check if quote appears in at least one referenced source excerpt (unless overridden)
    quote_norm = " ".join(quote.lower().split())
    quote_verified_in_excerpt = any(
        quote_norm in " ".join(ledger["sources"][sid].get("excerpt", "").lower().split())
        for sid in source_ids
    )

    if not quote_verified_in_excerpt and not args.allow_unverified_quote:
        raise WorkbenchError(
            "QUOTE_NOT_IN_SOURCE",
            "The quote does not appear verbatim in the stored excerpt of any referenced source. "
            "Copy the exact sentence from the fetched page, re-register the source with a longer excerpt, "
            "or pass --allow-unverified-quote (the claim is then forced to LOW / PROVISIONAL).",
            {"source_ids": source_ids, "quote": quote},
        )
    confidence = args.confidence
    claim_status = args.status
    if not quote_verified_in_excerpt:
        confidence, claim_status = "LOW", "PROVISIONAL"

    claim_id = args.claim_id or f"C{len(ledger['claims']) + 1}"
    claim_record = {
        "id": claim_id,
        "sub_question_id": args.sub_question_id or "",
        "entity": (args.entity or "").strip(),
        "field": (args.field or "").strip(),
        "statement": args.statement.strip(),
        "value": (args.value or "").strip(),
        "source_ids": source_ids,
        "quote": quote,
        "quote_verified_in_excerpt": quote_verified_in_excerpt,
        "confidence": confidence,
        "status": claim_status,
        "created_at": utc_now_iso(),
    }
    ledger["claims"].append(claim_record)

    # Mark sub-question as ANSWERED if specified
    if args.sub_question_id:
        for sq in ledger["sub_questions"]:
            if sq["id"] == args.sub_question_id:
                sq["status"] = "ANSWERED"

    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "claim_id": claim_id,
        "quote_verified_in_excerpt": quote_verified_in_excerpt,
        "claim": claim_record,
    }


def cmd_research_add_gap(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ledger(Path(args.state_dir))
    gap_id = args.gap_id or f"G{len(ledger['gaps']) + 1}"
    gap_record = {
        "id": gap_id,
        "sub_question_id": args.sub_question_id or "",
        "entity": (args.entity or "").strip(),
        "field": (args.field or "").strip(),
        "description": args.description.strip(),
        "queries_tried": [q.strip() for q in (args.query_tried or []) if q.strip()],
        "reason": args.reason,
        "created_at": utc_now_iso(),
    }
    ledger["gaps"].append(gap_record)
    if args.sub_question_id:
        for sq in ledger["sub_questions"]:
            if sq["id"] == args.sub_question_id and sq["status"] == "OPEN":
                sq["status"] = "GAP_RECORDED"
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "OK", "gap_id": gap_id, "gap": gap_record}


def cmd_research_status(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ledger(Path(args.state_dir))
    sources = ledger["sources"]
    claims = ledger["claims"]
    gaps = ledger["gaps"]
    sub_questions = ledger["sub_questions"]

    # Detect contradictions: same (entity, field) with non-empty distinct values
    by_entity_field: Dict[Tuple[str, str], List[Dict[str, Any]]] = {}
    for c in claims:
        ent = c.get("entity", "")
        fld = c.get("field", "")
        if ent and fld:
            by_entity_field.setdefault((ent, fld), []).append(c)

    contradictions = []
    for (ent, fld), group in by_entity_field.items():
        if f"{ent}::{fld}" in ledger.get("resolutions", {}):
            continue
        active = [g for g in group if not g.get("superseded_by")]
        distinct_vals = {}
        for g in active:
            if g.get("value", ""):
                distinct_vals.setdefault(normalize_value(g["value"]), g["value"])
        if len(distinct_vals) > 1:
            distinct_vals = set(distinct_vals.values())
            contradictions.append(
                {
                    "entity": ent,
                    "field": fld,
                    "values": sorted(distinct_vals),
                    "claim_ids": [g["id"] for g in group],
                }
            )

    unresolved_sq = [
        sq["id"] for sq in sub_questions if sq["status"] not in {"ANSWERED", "GAP_RECORDED"}
    ]
    ready_to_synthesize = (
        len(unresolved_sq) == 0 and (len(claims) > 0 or len(gaps) > 0) and not contradictions
    )
    coverage = compute_coverage(ledger)

    return {
        "status": "OK",
        "ledger_path": str(path),
        "topic": ledger["topic"],
        "queries_executed": ledger["queries_executed"],
        "max_queries": ledger["max_queries"],
        "sources_count": len(sources),
        "claims_count": len(claims),
        "gaps_count": len(gaps),
        "unresolved_sub_questions": unresolved_sq,
        "contradictions": contradictions,
        "resolved_contradictions": sorted(ledger.get("resolutions", {}).keys()),
        "weak_sub_questions": [c["id"] for c in coverage if c["coverage"] in {"WEAK", "OPEN"}],
        "ready_to_synthesize": ready_to_synthesize,
    }


def cmd_fetch_url(args: argparse.Namespace) -> Dict[str, Any]:
    if not args.allow_network:
        raise WorkbenchError(
            "NETWORK_NOT_APPROVED",
            "Network fetch requires explicit --allow-network flag. Prefer host-native fetch tools first.",
        )

    raw_url = args.url.strip()
    parsed = urllib.parse.urlsplit(raw_url)
    if parsed.scheme.lower() != "https":
        raise WorkbenchError("HTTPS_REQUIRED", f"Only https:// URLs are permitted (got '{parsed.scheme}').")
    if not parsed.hostname:
        raise WorkbenchError("INVALID_URL", f"Missing hostname in URL: {raw_url}")

    check_public_ip(parsed.hostname)

    state_dir = ensure_state_dir(Path(args.state_dir))
    cache_dir = state_dir / "fetch_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    canonical = canonicalize_url(raw_url)
    cache_key = sha256_text(canonical)[:24]
    cache_file = cache_dir / f"{cache_key}.json"

    if cache_file.exists() and not args.no_cache:
        cached = load_json(cache_file, {})
        cached["from_cache"] = True
        return cached

    req = urllib.request.Request(
        raw_url,
        headers={
            "User-Agent": "LocalAdvisorWorkbench/2.0 (+https://localhost; research-ledger)",
            "Accept": "text/html,application/xhtml+xml,text/plain,application/json;q=0.9,*/*;q=0.5",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=float(args.timeout)) as resp:
            content_type = resp.headers.get("Content-Type", "")
            raw_bytes = resp.read(MAX_FETCH_BYTES + 1)
            if len(raw_bytes) > MAX_FETCH_BYTES:
                raise WorkbenchError("RESPONSE_TOO_LARGE", f"Response exceeded {MAX_FETCH_BYTES} bytes.")
            charset = resp.headers.get_content_charset() or "utf-8"
            body = raw_bytes.decode(charset, errors="replace")
    except urllib.error.URLError as exc:
        raise WorkbenchError("FETCH_FAILED", f"Failed to fetch {raw_url}: {exc}") from exc

    title = parsed.hostname
    if "html" in content_type.lower() or "<html" in body[:500].lower():
        parser = HTMLTextExtractor()
        parser.feed(body)
        cleaned = parser.get_text()
        if parser.title:
            title = parser.title
    else:
        cleaned = body.strip()

    payload = {
        "status": "OK",
        "url": raw_url,
        "canonical_url": canonical,
        "title": title,
        "content_type": content_type,
        "content_sha256": sha256_text(cleaned),
        "text_length": len(cleaned),
        "excerpt": cleaned[: int(args.max_chars)],
        "fetched_at": utc_now_iso(),
        "from_cache": False,
    }
    save_json(cache_file, payload)
    return payload


def cmd_audit_report(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ledger(Path(args.state_dir))
    sources = ledger.get("sources", {})
    claims = ledger.get("claims", [])

    issues: List[Dict[str, Any]] = []

    # 1. Check ledger internal integrity
    for c in claims:
        cid = c.get("id", "?")
        sids = c.get("source_ids", [])
        if not sids:
            issues.append({"type": "CLAIM_WITHOUT_SOURCE", "claim_id": cid})
        for sid in sids:
            if sid not in sources:
                issues.append({"type": "DANGLING_SOURCE_REF", "claim_id": cid, "source_id": sid})
        if not c.get("quote") or len(c.get("quote", "").strip()) < 10:
            issues.append({"type": "MISSING_OR_WEAK_QUOTE", "claim_id": cid})
        if c.get("confidence") == "HIGH" and not c.get("quote_verified_in_excerpt"):
            issues.append(
                {
                    "type": "HIGH_CONFIDENCE_UNVERIFIED_QUOTE",
                    "claim_id": cid,
                    "detail": "Quote was not matched verbatim in stored source excerpt.",
                }
            )

    # 2. If a markdown report is provided, audit inline links and prohibited generic anchors
    report_findings: Dict[str, Any] = {}
    if args.report_file:
        rp = Path(args.report_file)
        if not rp.exists():
            raise WorkbenchError("FILE_NOT_FOUND", f"Report file not found: {rp}")
        md = rp.read_text(encoding="utf-8", errors="replace")
        link_pattern = re.compile(r"\[([^\]]+)\]\((https?://[^\)\s]+)\)")
        matches = link_pattern.findall(md)

        registered_canonicals = {
            sdata.get("canonical_url") for sdata in sources.values() if sdata.get("canonical_url")
        }
        generic_anchors = {"source", "link", "here", "url", "website", "article", "click here"}

        unregistered_urls = []
        bad_anchors = []
        for anchor, url in matches:
            a_clean = anchor.strip().lower()
            if a_clean in generic_anchors or a_clean.startswith("http"):
                bad_anchors.append({"anchor": anchor, "url": url})
            c_url = canonicalize_url(url)
            if c_url not in registered_canonicals:
                unregistered_urls.append({"anchor": anchor, "url": url, "canonical": c_url})

        for item in bad_anchors:
            issues.append({"type": "GENERIC_OR_RAW_ANCHOR", **item})
        for item in unregistered_urls:
            issues.append({"type": "UNREGISTERED_REPORT_URL", **item})

        content_issues = audit_report_content(md, ledger, int(args.max_age_days))
        issues.extend(content_issues)
        report_findings = {
            "report_file": str(rp),
            "inline_citations_count": len(matches),
            "generic_anchor_violations": len(bad_anchors),
            "unregistered_url_violations": len(unregistered_urls),
            "content_issues": len(content_issues),
        }

    for item in issues:
        item.setdefault("severity", "warning" if item["type"] in AUDIT_WARNING_TYPES else "blocking")
    blocking = [i for i in issues if i["severity"] == "blocking"]
    warnings = [i for i in issues if i["severity"] == "warning"]
    passed = not blocking and not (args.strict and warnings)
    return {
        "status": "PASS" if passed else "FAIL",
        "blocking_count": len(blocking),
        "warning_count": len(warnings),
        "ledger_path": str(path),
        "sources_checked": len(sources),
        "claims_checked": len(claims),
        "report_audit": report_findings,
        "issues_count": len(issues),
        "issues": issues,
        "audited_at": utc_now_iso(),
    }


def cmd_verify_delivery(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    artifacts_status = []
    all_passed = True

    for art in args.artifact or []:
        p = Path(art)
        exists = p.exists() and p.is_file()
        size = p.stat().st_size if exists else 0
        ok = exists and size > 0
        if not ok:
            all_passed = False
        artifacts_status.append(
            {
                "artifact": str(p),
                "exists": exists,
                "size_bytes": size,
                "level": "L1_ARTIFACT_PRESENT" if ok else "MISSING_OR_EMPTY",
            }
        )

    checks: List[Tuple[str, str]] = [("L3", c) for c in (args.command or [])]
    for spec in args.check or []:
        level, sep, cmd_str = spec.partition(":")
        level = level.strip().upper()
        if not sep or level not in VERIFY_LEVELS[1:] or level == "L1" or not cmd_str.strip():
            raise WorkbenchError(
                "INVALID_CHECK",
                f"--check must look like 'L2:<command>', 'L3:<command>' or 'L4:<command>' (got {spec!r}). "
                "Use --artifact for L1.",
            )
        checks.append((level, cmd_str.strip()))
    if not artifacts_status and not checks:
        raise WorkbenchError(
            "NOTHING_TO_VERIFY",
            "Declare at least one --artifact, --command or --check. A delivery with no observable check is L0 (claimed only).",
        )

    cmd_results = []
    for level, cmd_str in sorted(checks, key=lambda x: x[0]):
        res = run_observed(cmd_str, int(args.timeout), args.cwd)
        res["level"] = level
        if not res["passed"]:
            all_passed = False
        cmd_results.append(res)

    achieved, not_checked = ladder_level(artifacts_status, cmd_results)
    if not all_passed:
        overall_level = "VERIFICATION_FAILED"
    else:
        overall_level = {
            "L4": "L4_ACCEPTANCE_VERIFIED",
            "L3": "L3_EXECUTION_VERIFIED",
            "L2": "L2_STATIC_VERIFIED",
            "L1": "L1_ARTIFACT_EXISTENCE_ONLY",
        }.get(achieved, "L0_UNVERIFIED")
    status_ok = all_passed
    if args.require and VERIFY_LEVELS.index(achieved) < VERIFY_LEVELS.index(args.require):
        status_ok = False

    record = {
        "status": "PASS" if status_ok else "FAIL",
        "verification_level": overall_level,
        "achieved_level": achieved,
        "required_level": args.require or "",
        "levels_not_checked": not_checked,
        "git": git_snapshot(args.cwd),
        "artifacts": artifacts_status,
        "commands": cmd_results,
        "not_run": args.not_run or [],
        "verified_at": utc_now_iso(),
    }
    save_json(state_dir / "delivery_verification.json", record)
    return record


def cmd_handoff_pack(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    handoff_file = Path(args.output or (state_dir / "HANDOFF.md"))

    _, research = _load_ledger(state_dir)
    debug_ledger = load_json(state_dir / "debug_ledger.json", {})
    delivery = load_json(state_dir / "delivery_verification.json", {})

    completed = [c.strip() for c in (args.completed or []) if c.strip()]
    next_steps = [n.strip() for n in (args.next_step or []) if n.strip()]
    blockers = [b.strip() for b in (args.blocker or []) if b.strip()]

    lines = [
        f"# Session Handoff: {args.title}",
        "",
        f"- **Generated At**: `{utc_now_iso()}`",
        f"- **Current Status**: `{args.session_status}`",
        f"- **State Directory**: `{state_dir}`",
        f"- **Git HEAD**: `{(git_snapshot(None).get('head') or 'none')[:12]}`"
        + (" (uncommitted changes)" if git_snapshot(None).get("dirty") else ""),
        "",
        "## 1. Objective & Current State",
        "",
        args.summary.strip(),
        "",
        "## 2. Completed Work",
        "",
    ]
    if completed:
        lines.extend(f"- [x] {item}" for item in completed)
    else:
        lines.append("- None recorded.")

    lines.extend(["", "## 3. Pending Next Steps", ""])
    if next_steps:
        lines.extend(f"- [ ] {item}" for item in next_steps)
    else:
        lines.append("- None remaining.")

    lines.extend(["", "## 4. Active Blockers & Constraints", ""])
    if blockers:
        lines.extend(f"- **BLOCKER**: {item}" for item in blockers)
    else:
        lines.append("- No active blockers.")

    lines.extend(
        [
            "",
            "## 5. Evidence & Verification Snapshot",
            "",
            f"- **Research Topic**: {research.get('topic') or 'N/A'}",
            f"- **Queries Executed**: {research.get('queries_executed', 0)} / {research.get('max_queries', 0)}",
            f"- **Registered Sources**: {len(research.get('sources', {}))}",
            f"- **Extracted Claims**: {len(research.get('claims', []))}",
            f"- **Recorded Knowledge Gaps**: {len(research.get('gaps', []))}",
            f"- **Debug Failed Hypotheses**: {debug_ledger.get('failed_attempts', 0)} (Circuit Breaker: {debug_ledger.get('circuit_breaker_tripped', False)})",
            f"- **Last Delivery Verification Level**: {delivery.get('verification_level', 'NOT_RUN')}"
            + (f" (achieved `{delivery['achieved_level']}`)" if delivery.get("achieved_level") else ""),
            "",
            "## 6. Decisions & Open Questions",
            "",
        ]
    )
    decisions = [d.strip() for d in (args.decision or []) if d.strip()]
    questions = [q.strip() for q in (args.open_question or []) if q.strip()]
    lines.extend(f"- **DECISION**: {d}" for d in decisions)
    lines.extend(f"- **OPEN**: {q}" for q in questions)
    if not decisions and not questions:
        lines.append("- None recorded.")
    lines.extend(
        [
            "",
            "## 7. Resume Instructions",
            "",
            "1. Read this file completely before touching anything.",
            f"2. Run `python3 <skill>/scripts/workbench.py --state-dir {state_dir} handoff-check --file {handoff_file}`.",
            "3. Trust completed work only up to the verification level shown in section 5.",
            "4. Start with the first unchecked item in section 3. Do not redo section 2.",
            "",
        ]
    )

    handoff_file.parent.mkdir(parents=True, exist_ok=True)
    handoff_file.write_text("\n".join(lines), encoding="utf-8")
    return {
        "status": "OK",
        "handoff_file": str(handoff_file),
        "session_status": args.session_status,
    }


# ============================================================================
# v2.1 extensions. Same contract as the core: offline, deterministic, JSON out.
# ============================================================================

VERIFY_LEVELS = ["L0", "L1", "L2", "L3", "L4"]
VERIFY_LEVEL_MEANING = {
    "L0": "claimed only - nothing observable was checked",
    "L1": "artifact exists and is non-empty",
    "L2": "static checks pass (syntax, lint, type-check, build)",
    "L3": "execution verified (tests or real commands exit 0)",
    "L4": "acceptance verified (end-to-end / target environment / acceptance criteria)",
}
AUDIT_WARNING_TYPES = {"OVERCLAIM_LANGUAGE", "STALE_CURRENTNESS_CLAIM", "UNDATED_EVIDENCE", "SINGLE_SOURCE_RELIANCE"}

_SLD = {"co", "com", "org", "net", "gov", "edu", "ac", "bel", "k12", "gen", "web", "av", "biz", "info", "tv", "ne", "or"}
_HIGH_TRUST_SUFFIX = (".gov", ".gov.tr", ".gov.uk", ".edu", ".edu.tr", ".ac.uk", ".int", ".mil", "europa.eu")
_STANDARD_HOSTS = ("ietf.org", "rfc-editor.org", "w3.org", "iso.org", "ecma-international.org", "unicode.org",
                   "whatwg.org", "oecd.org", "worldbank.org", "imf.org", "who.int")
_LOW_TRUST_HOSTS = ("reddit.com", "quora.com", "news.ycombinator.com", "stackexchange.com", "stackoverflow.com",
                    "x.com", "twitter.com", "facebook.com", "linkedin.com", "tiktok.com", "youtube.com",
                    "pinterest.com", "medium.com", "substack.com", "dev.to", "blogspot.com", "wordpress.com")
_TIER_BASE = {"PRIMARY": 4.0, "SECONDARY": 3.0, "TERTIARY": 2.0}

OVERCLAIM_RE = re.compile(
    r"\b(always|never|guarantee[sd]?|proven|proves|definitive(?:ly)?|certainly|undoubtedly|unquestionably|"
    r"the (?:best|fastest|cheapest|only|safest|most secure)|everyone|nobody|no one|zero risk|risk[- ]free|"
    r"impossible|all (?:users|companies|cases|teams)|will (?:definitely|certainly|surely)|100 ?%)",
    re.IGNORECASE,
)
CURRENTNESS_RE = re.compile(r"\b(currently|current|latest|as of|today|now|newest|most recent|this year|right now)\b", re.I)
YEAR_RE = re.compile(r"\b(19[5-9]\d|20\d\d|2100)\b")
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^\)\s]+)\)")
EXEMPT_SECTION_RE = re.compile(r"(method|scope|knowledge gaps?|gap register|appendix|metadata|verification|changelog)", re.I)


def normalize_value(value: Any) -> str:
    s = " ".join(str(value or "").casefold().split())
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)
    return s.strip(" .;:")


def registrable_domain(url: str) -> str:
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    if re.fullmatch(r"[\d.]+", host):
        return host
    parts = host.split(".")
    if len(parts) >= 3 and parts[-2] in _SLD and len(parts[-1]) == 2:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


def parse_loose_date(value: str) -> Optional[dt.date]:
    value = (value or "").strip()
    for fmt, n in (("%Y-%m-%d", 10), ("%Y-%m", 7), ("%Y", 4)):
        try:
            return dt.datetime.strptime(value[:n], fmt).date()
        except ValueError:
            continue
    return None


def score_source(src: Dict[str, Any], time_sensitive: bool, today: Optional[dt.date] = None) -> Tuple[float, List[str]]:
    """Deterministic 0-5 quality score. Rules are documented in as-deep-research/references/source-quality.md."""
    today = today or dt.date.today()
    tier = src.get("source_tier", "SECONDARY")
    score = _TIER_BASE.get(tier, 2.0)
    reasons = [f"tier {tier} base {score:g}"]
    url = src.get("canonical_url") or src.get("url") or ""
    host = (urllib.parse.urlsplit(url).hostname or "").lower() if url.startswith("http") else ""
    if host:
        if host.endswith(_HIGH_TRUST_SUFFIX) or any(host == h or host.endswith("." + h) for h in _STANDARD_HOSTS):
            score += 1.0
            reasons.append("government/academic/standards domain +1")
        elif host.startswith(("docs.", "developer.", "developers.")) and tier == "PRIMARY":
            score += 0.5
            reasons.append("official documentation host +0.5")
        if any(host == h or host.endswith("." + h) for h in _LOW_TRUST_HOSTS):
            score -= 1.5
            reasons.append("forum/social/self-publishing host -1.5")
    else:
        reasons.append("local document (no domain adjustment)")
    excerpt = (src.get("excerpt") or "").strip()
    if len(excerpt) < 80:
        score -= 0.5
        reasons.append("excerpt shorter than 80 chars -0.5")
    published = parse_loose_date(src.get("published_date", ""))
    if time_sensitive:
        if not published:
            score -= 0.5
            reasons.append("undated on a time-sensitive topic -0.5")
        else:
            age = (today - published).days
            if age > 730:
                score -= 1.0
                reasons.append(f"{age} days old on a time-sensitive topic -1")
            elif age > 365:
                score -= 0.5
                reasons.append(f"{age} days old on a time-sensitive topic -0.5")
    score = max(0.0, min(5.0, score))
    return round(score, 2), reasons


def compute_coverage(ledger: Dict[str, Any], min_sources: int = 2) -> List[Dict[str, Any]]:
    sources = ledger.get("sources", {})
    out = []
    for sq in ledger.get("sub_questions", []):
        claims = [c for c in ledger.get("claims", []) if c.get("sub_question_id") == sq["id"] and not c.get("superseded_by")]
        sids = sorted({sid for c in claims for sid in c.get("source_ids", []) if sid in sources})
        domains = sorted({registrable_domain(sources[s]["canonical_url"]) or sources[s]["canonical_url"] for s in sids})
        verified = [c for c in claims if c.get("quote_verified_in_excerpt") and c.get("status") == "VERIFIED"]
        tiers = {sources[s].get("source_tier") for s in sids}
        best = max((sources[s].get("quality_score", score_source(sources[s], ledger.get("time_sensitive", False))[0]) for s in sids), default=0)
        gaps = [g["id"] for g in ledger.get("gaps", []) if g.get("sub_question_id") == sq["id"]]
        reasons, actions = [], []
        if not claims and gaps:
            cov = "GAP_RECORDED"
        elif not claims:
            cov = "OPEN"
            reasons.append("no claims")
            actions.append("search, fetch, register the source, then research-add-claim")
        else:
            cov = "STRONG"
            if len(domains) < min_sources:
                cov = "WEAK"
                reasons.append(f"{len(domains)}/{min_sources} independent domains")
                actions.append("find an independent source from a different organisation")
            if "PRIMARY" not in tiers and best < 4:
                cov = "WEAK"
                reasons.append("no primary source and best quality < 4")
                actions.append("look for the official document, dataset, filing, changelog or standard")
            if not verified:
                cov = "WEAK"
                reasons.append("no VERIFIED claim with a quote matched in the excerpt")
                actions.append("re-register the source with a longer excerpt that contains the quote")
        out.append({
            "id": sq["id"], "question": sq["question"], "coverage": cov, "claims": len(claims),
            "verified_claims": len(verified), "sources": sids, "independent_domains": domains,
            "best_quality": best, "gaps": gaps, "reasons": reasons, "next_actions": actions,
        })
    return out


def cmd_research_score(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ledger(Path(args.state_dir))
    ts = bool(args.time_sensitive or ledger.get("time_sensitive"))
    rows = []
    for sid, src in ledger["sources"].items():
        score, reasons = score_source(src, ts)
        src["quality_score"], src["quality_reasons"] = score, reasons
        rows.append({"source_id": sid, "domain": registrable_domain(src.get("canonical_url", "")), "tier": src.get("source_tier"),
                     "published_date": src.get("published_date"), "quality_score": score, "reasons": reasons})
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    rows.sort(key=lambda r: -r["quality_score"])
    return {"status": "OK", "time_sensitive": ts, "sources": rows,
            "low_quality": [r["source_id"] for r in rows if r["quality_score"] < 2.5]}


def cmd_research_gaps(args: argparse.Namespace) -> Dict[str, Any]:
    _, ledger = _load_ledger(Path(args.state_dir))
    cov = compute_coverage(ledger, int(args.min_sources))
    weak = [c["id"] for c in cov if c["coverage"] in {"WEAK", "OPEN"}]
    budget_left = ledger.get("max_queries", 0) - ledger.get("queries_executed", 0)
    if weak and budget_left <= 0:
        advice = "Query budget exhausted: record remaining weak/open sub-questions with research-add-gap (reason BUDGET_REACHED) and synthesize."
    elif weak:
        advice = f"{len(weak)} sub-question(s) need more evidence; {budget_left} queries left."
    else:
        advice = "Coverage sufficient: resolve contradictions (research-status), build the evidence pack, synthesize, then audit-report."
    status = "FAIL" if (args.strict and weak) else "OK"
    return {"status": status, "min_independent_sources": int(args.min_sources), "queries_remaining": budget_left,
            "weak_or_open": weak, "coverage": cov, "advice": advice}


def cmd_research_resolve(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ledger(Path(args.state_dir))
    claims = {c["id"]: c for c in ledger["claims"]}
    win = claims.get(args.winner_claim)
    if not win:
        raise WorkbenchError("UNKNOWN_CLAIM", f"Claim {args.winner_claim} is not in the ledger.")
    if win.get("entity") != args.entity or win.get("field") != args.field:
        raise WorkbenchError("CLAIM_MISMATCH", f"{args.winner_claim} is ({win.get('entity')}, {win.get('field')}), not ({args.entity}, {args.field}).")
    if len(args.reason.strip()) < 15:
        raise WorkbenchError("REASON_TOO_SHORT", "Explain the resolution (scope, date, edition, primary vs secondary) in at least 15 characters.")
    losers = []
    for c in ledger["claims"]:
        if c["id"] != win["id"] and c.get("entity") == args.entity and c.get("field") == args.field \
                and normalize_value(c.get("value")) != normalize_value(win.get("value")):
            c["status"], c["superseded_by"] = "CONTESTED", win["id"]
            losers.append(c["id"])
    ledger.setdefault("resolutions", {})[f"{args.entity}::{args.field}"] = {
        "winner_claim": win["id"], "value": win.get("value"), "losing_claims": losers,
        "reason": args.reason.strip(), "resolved_at": utc_now_iso()}
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "OK", "entity": args.entity, "field": args.field, "winner_claim": win["id"],
            "value": win.get("value"), "superseded_claims": losers}


def _anchor(src: Dict[str, Any]) -> str:
    name = (src.get("publisher") or src.get("title") or registrable_domain(src.get("url", "")) or src.get("id", "")).strip()
    return name.replace("[", "(").replace("]", ")").replace("|", "/")


def cmd_research_pack(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = Path(args.state_dir)
    _, ledger = _load_ledger(state_dir)
    src = ledger["sources"]
    out = Path(args.output or state_dir / "evidence_pack.md")
    L = [f"# Evidence Pack: {ledger.get('topic') or 'untitled'}", "",
         f"- Generated: `{utc_now_iso()}` | sources {len(src)} | claims {len(ledger['claims'])} | gaps {len(ledger['gaps'])}",
         "- Use only these claims in the synthesis. Cite with the anchor and URL shown. Quotes are verbatim.", ""]
    groups: Dict[str, List[Dict[str, Any]]] = {}
    for c in ledger["claims"]:
        groups.setdefault(c.get("sub_question_id") or "-", []).append(c)
    order = [sq["id"] for sq in ledger["sub_questions"]] + [k for k in groups if k not in {sq["id"] for sq in ledger["sub_questions"]}]
    sq_text = {sq["id"]: sq["question"] for sq in ledger["sub_questions"]}
    for sid in order:
        L.append(f"## {sid}: {sq_text.get(sid, '(unassigned)')}")
        items = groups.get(sid, [])
        if not items:
            L.append("- No claims. Treat as a gap.")
        for c in items:
            cites = ", ".join(f"[{_anchor(src[s])}]({src[s]['url']})" for s in c["source_ids"] if s in src)
            flag = "" if c.get("status") == "VERIFIED" and c.get("quote_verified_in_excerpt") else f" **[{c.get('status')}/{c.get('confidence')}]**"
            if c.get("superseded_by"):
                flag = f" **[SUPERSEDED by {c['superseded_by']} - do not use]**"
            L.append(f"- **{c['id']}**{flag} {c['statement']} {cites}")
            L.append(f"  > {c['quote']}")
        for g in [g for g in ledger["gaps"] if (g.get("sub_question_id") or "-") == sid]:
            L.append(f"- **{g['id']} GAP** ({g['reason']}): {g['description']}")
        L.append("")
    if ledger.get("resolutions"):
        L.append("## Resolved contradictions")
        for k, r in ledger["resolutions"].items():
            L.append(f"- `{k}` -> {r['winner_claim']} = {r['value']!r}: {r['reason']}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return {"status": "OK", "evidence_pack": str(out), "claims": len(ledger["claims"]), "gaps": len(ledger["gaps"])}


def cmd_wide_table(args: argparse.Namespace) -> Dict[str, Any]:
    _, ledger = _load_ledger(Path(args.state_dir))
    src = ledger["sources"]
    entities = [e for e in (args.entity or ledger.get("entities") or []) if e]
    fields = [f for f in (args.field or ledger.get("fields") or []) if f]
    if not fields:
        fields = sorted({c["field"] for c in ledger["claims"] if c.get("field")})
    if not entities or not fields:
        raise WorkbenchError("EMPTY_MATRIX", "Provide entities/fields via research-init --entity/--field or wide-table --entity/--field.")
    counts = {"verified": 0, "unverified": 0, "conflict": 0, "na": 0, "missing": 0}
    rows_md, rows_csv, problems = [], [], []
    for e in entities:
        cells = []
        for f in fields:
            claims = [c for c in ledger["claims"] if c.get("entity") == e and c.get("field") == f and not c.get("superseded_by")]
            gaps = [g for g in ledger["gaps"] if g.get("entity") == e and g.get("field") == f]
            good = [c for c in claims if c.get("status") == "VERIFIED" and c.get("quote_verified_in_excerpt")]
            values = {normalize_value(c.get("value") or c["statement"]) for c in good}
            if good and len(values) == 1:
                c = good[0]
                links = ", ".join(f"[{_anchor(src[s])}]({src[s]['url']})" for s in c["source_ids"] if s in src)
                text, state = f"{c.get('value') or c['statement']} ({links})", "verified"
            elif good:
                text, state = "CONFLICT: " + " / ".join(sorted({c.get("value") or c["statement"] for c in good})), "conflict"
                problems.append(f"{e} / {f}: conflicting values - run research-resolve")
            elif claims:
                c = claims[0]
                text, state = f"{c.get('value') or c['statement']} (unverified)", "unverified"
                problems.append(f"{e} / {f}: only unverified claims")
            elif gaps:
                text, state = "n.a.", "na"
            else:
                text, state = "?", "missing"
                problems.append(f"{e} / {f}: no claim and no recorded gap")
            counts[state] += 1
            cells.append(text.replace("|", "/"))
            rows_csv.append([e, f, text, state])
        rows_md.append(f"| **{e}** | " + " | ".join(cells) + " |")
    md = ["| Entity | " + " | ".join(fields) + " |", "|---|" + "---|" * len(fields)] + rows_md
    gaps = [g for g in ledger["gaps"] if g.get("entity") in entities and g.get("field") in fields]
    if gaps:
        md += ["", "**Gap register (`n.a.`)**", ""]
        md += [f"- {g['entity']} / {g['field']}: {g['description']} (tried: {', '.join(g['queries_tried']) or 'not recorded'}; {g['reason']})" for g in gaps]
    total = sum(counts.values())
    md += ["", f"Cells: {total} | verified {counts['verified']} | unverified {counts['unverified']} | conflict {counts['conflict']} | n.a. {counts['na']} | missing {counts['missing']}"]
    text = "\n".join(md) + "\n"
    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(text, encoding="utf-8")
    if args.csv:
        import csv as _csv
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = _csv.writer(fh)
            w.writerow(["entity", "field", "cell", "state"])
            w.writerows(rows_csv)
    bad = counts["unverified"] + counts["conflict"] + counts["missing"]
    return {"status": "FAIL" if (args.strict and bad) else "OK", "counts": counts,
            "verified_ratio": round(counts["verified"] / total, 3) if total else 0.0,
            "problems": problems, "output": args.output or "", "markdown": text}


# ---------------------------------------------------------------- report content audit
def _report_units(md: str) -> List[Tuple[int, str, str]]:
    """(line, text, section) for prose sentences, list items and table rows. Skips code and headings."""
    units, in_code, section = [], False, ""
    for i, raw in enumerate(md.splitlines(), 1):
        line = raw.strip()
        if line.startswith(("```", "~~~")):
            in_code = not in_code
            continue
        if in_code or not line:
            continue
        if line.startswith("#"):
            section = line.lstrip("#").strip()
            continue
        if line.startswith((">", "<!--")) or re.fullmatch(r"\|?[\s:|-]+\|?", line):
            continue
        line = re.sub(r"^([-*+]|\d+[.)])\s+", "", line)
        if line.startswith("|"):
            units.append((i, line, section))
            continue
        dot = "\u2024"
        protected = re.sub(r"(\d)\.(\d)", lambda m: m.group(1) + dot + m.group(2), line)
        protected = re.sub(r"\b(e\.g|i\.e|vs|etc|approx|Inc|Ltd)\.", lambda m: m.group(0).replace(".", dot), protected)
        for part in re.split(r"(?<=[.!?])\s+(?=[A-Z\[(*`\"])", protected):
            if part.strip():
                units.append((i, part.replace("\u2024", ".").strip(), section))
    return units


def _numbers(text: str) -> List[str]:
    text = LINK_RE.sub(" ", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text)
    return [m.group(0) for m in re.finditer(r"(?<![\w.])\d+(?:\.\d+)?(?![\w])", text) if not YEAR_RE.fullmatch(m.group(0))]


def audit_report_content(md: str, ledger: Dict[str, Any], max_age_days: int) -> List[Dict[str, Any]]:
    sources = ledger.get("sources", {})
    by_canon = {s.get("canonical_url"): s for s in sources.values()}
    claims_by_src: Dict[str, List[Dict[str, Any]]] = {}
    for c in ledger.get("claims", []):
        for sid in c.get("source_ids", []):
            claims_by_src.setdefault(sid, []).append(c)
    today = dt.date.today()
    issues: List[Dict[str, Any]] = []
    cited_domains: List[str] = []
    for line, text, section in _report_units(md):
        exempt = bool(EXEMPT_SECTION_RE.search(section))
        cited = [by_canon[canonicalize_url(u)] for _, u in LINK_RE.findall(text) if canonicalize_url(u) in by_canon]
        cited_domains += [registrable_domain(s["canonical_url"]) for s in cited]
        has_link = bool(LINK_RE.search(text))
        nums = _numbers(text)
        years = sorted({int(y) for y in YEAR_RE.findall(LINK_RE.sub(" ", text))})
        if not has_link:
            if (nums or years) and not exempt and "n.a." not in text:
                issues.append({"type": "UNCITED_NUMERIC_CLAIM", "line": line, "text": text[:200],
                               "fix": "Cite the registered source that states this number/date, or remove it."})
            m = OVERCLAIM_RE.search(text)
            if m and not exempt:
                issues.append({"type": "OVERCLAIM_LANGUAGE", "line": line, "text": text[:200], "term": m.group(0),
                               "fix": "Remove the absolute wording or back it with independent primary sources."})
            continue
        if not cited:
            # Unregistered URLs are reported by the link check, but the sentence itself is still
            # unsupported: run the uncited-content checks so registering a junk source later is
            # not the only thing standing between an overclaim and delivery.
            if not exempt:
                plain = LINK_RE.sub(lambda x: x.group(1), text)
                if (nums or years) and "n.a." not in text:
                    issues.append({"type": "UNCITED_NUMERIC_CLAIM", "line": line, "text": text[:200],
                                   "fix": "Cite the registered source that states this number/date, or remove it."})
                m = OVERCLAIM_RE.search(plain)
                if m:
                    issues.append({"type": "OVERCLAIM_LANGUAGE", "line": line, "text": text[:200], "term": m.group(0),
                                   "fix": "Remove the absolute wording or back it with independent primary sources."})
            continue
        evidence = " ".join(
            [s.get("excerpt", "") for s in cited]
            + [f"{c.get('statement', '')} {c.get('value', '')} {c.get('quote', '')}" for s in cited for c in claims_by_src.get(s["id"], [])]
        )
        evidence = re.sub(r"(?<=\d),(?=\d{3}\b)", "", evidence)
        ev_nums = set(re.findall(r"\d+(?:\.\d+)?", evidence))
        for n in nums:
            variants = {n, n.rstrip("0").rstrip(".") if "." in n else n}
            if not variants & ev_nums:
                issues.append({"type": "UNSUPPORTED_NUMBER", "line": line, "text": text[:200], "number": n,
                               "fix": "Use the number exactly as the cited source states it, or cite the source that contains it."})
        dates = [d for d in (parse_loose_date(s.get("published_date", "")) for s in cited) if d]
        newest = max(dates) if dates else None
        ev_years = {int(y) for y in YEAR_RE.findall(evidence)}
        for y in years:
            if y in ev_years:
                continue
            if newest and y > newest.year:
                issues.append({"type": "DATE_AHEAD_OF_EVIDENCE", "line": line, "text": text[:200], "year": y,
                               "newest_evidence": newest.isoformat(),
                               "fix": "Find evidence published in or after that year, or restate 'as of <evidence date>'."})
            elif not newest:
                issues.append({"type": "UNDATED_EVIDENCE", "line": line, "text": text[:200], "year": y,
                               "fix": "Record --published-date for the cited source."})
        if CURRENTNESS_RE.search(text):
            if not newest:
                issues.append({"type": "UNDATED_EVIDENCE", "line": line, "text": text[:200],
                               "fix": "A 'current/latest' claim needs a dated source, or write 'as of <access date>'."})
            elif (today - newest).days > max_age_days:
                issues.append({"type": "STALE_CURRENTNESS_CLAIM", "line": line, "text": text[:200],
                               "newest_evidence": newest.isoformat(),
                               "fix": "Search for a newer source or qualify the sentence with the evidence date."})
        m = OVERCLAIM_RE.search(LINK_RE.sub(lambda x: x.group(1), text))
        if m:
            doms = {registrable_domain(s["canonical_url"]) for s in cited}
            prim = any(s.get("source_tier") == "PRIMARY" for s in cited)
            if len(doms) < 2 or not prim:
                issues.append({"type": "OVERCLAIM_LANGUAGE", "line": line, "text": text[:200], "term": m.group(0),
                               "fix": "Calibrate the wording ('according to X', 'in the cited benchmark') or add independent primary evidence."})
    if len(cited_domains) >= 5:
        top = max(set(cited_domains), key=cited_domains.count)
        if cited_domains.count(top) / len(cited_domains) > 0.5:
            issues.append({"type": "SINGLE_SOURCE_RELIANCE", "line": 0, "text": top,
                           "fix": f"{cited_domains.count(top)}/{len(cited_domains)} citations use {top}; corroborate key claims independently."})
    return issues


# ---------------------------------------------------------------- decision sensitivity
def _rank(criteria: List[Dict[str, Any]], options: List[Dict[str, Any]], weights: Dict[str, float],
          overrides: Optional[Dict[Tuple[str, str], float]] = None) -> Tuple[Optional[str], Dict[str, Optional[float]]]:
    total_w = sum(weights.values()) or 1.0
    totals: Dict[str, Optional[float]] = {}
    for opt in options:
        name = opt.get("name", "Unnamed")
        s, dq = 0.0, False
        for c in criteria:
            raw = (overrides or {}).get((name, c["id"]), opt.get("scores", {}).get(c["id"]))
            val = 5.0 if raw in (None, "unknown") else float(raw)
            if c.get("min_score") is not None and raw not in (None, "unknown") and val < float(c["min_score"]):
                dq = True
            s += weights[c["id"]] / total_w * val
        totals[name] = None if dq else s
    ok = {k: v for k, v in totals.items() if v is not None}
    return (max(ok, key=ok.get) if ok else None), totals


def decision_sensitivity(spec: Dict[str, Any]) -> Dict[str, Any]:
    criteria, options = spec["criteria"], spec["options"]
    w0 = {c["id"]: float(c.get("weight", 0)) for c in criteria}
    winner, totals = _rank(criteria, options, w0)
    ranked = sorted([k for k, v in totals.items() if v is not None], key=lambda k: -totals[k])
    margin = round(totals[ranked[0]] - totals[ranked[1]], 3) if len(ranked) > 1 else None
    weight_flips, score_flips = [], []
    for c in criteria:
        for step in range(0, 51):
            w = dict(w0)
            w[c["id"]] = (w0[c["id"]] or 1.0) * step / 10
            if sum(w.values()) <= 0:
                continue
            new, _ = _rank(criteria, options, w)
            if new and new != winner:
                weight_flips.append({"criterion": c["id"], "from": w0[c["id"]], "flip_at": round(w[c["id"]], 2), "new_winner": new})
                break
    for opt in options:
        for c in criteria:
            raw = opt.get("scores", {}).get(c["id"])
            if raw in (None, "unknown"):
                continue
            for d in (-1, 1):
                nv = min(10.0, max(0.0, float(raw) + d))
                if nv == float(raw):
                    continue
                new, _ = _rank(criteria, options, w0, {(opt.get("name", "Unnamed"), c["id"]): nv})
                if new and new != winner:
                    score_flips.append({"option": opt.get("name"), "criterion": c["id"], "from": raw, "to": nv, "new_winner": new})
    robustness = "fragile" if (margin is not None and margin < 0.5) or len(score_flips) >= 3 else \
        "moderate" if (score_flips or weight_flips) else "robust"
    warnings = []
    if margin is not None and margin < 0.5:
        warnings.append("Margin < 0.5 on a 0-10 scale: the recommendation depends on assumptions more than on scores. Confirm the flip points with the user.")
    unknown = sorted({c["id"] for o in options for c in criteria if o.get("scores", {}).get(c["id"]) in (None, "unknown")})
    if unknown:
        warnings.append(f"Unknown scores were treated as neutral 5.0 for: {', '.join(unknown)}. Research them before committing.")
    return {"winner": winner, "margin": margin, "robustness": robustness, "weight_flips": weight_flips,
            "score_flips": score_flips[:20], "warnings": warnings}


# ---------------------------------------------------------------- templates / ADR
def find_template(name: str, skill: Optional[str] = None) -> Optional[Path]:
    here = Path(__file__).resolve().parent
    candidates = [here.parent / "templates" / name]
    if skill:
        candidates += [here.parent.parent / skill / "templates" / name, here / "skills" / skill / "templates" / name]
    candidates += [here / "templates" / name, here.parent.parent.parent / "templates" / name]
    for c in candidates:
        if c.is_file():
            return c
    return None


ADR_REQUIRED_SECTIONS = ["Context & Problem Statement", "Hard Constraints & Non-Goals", "Evaluated Options", "Decision",
                         "Steelman Counter-Argument", "Reversibility", "Pre-mortem", "Operational Consequences & Rollback Trigger"]


def cmd_adr_new(args: argparse.Namespace) -> Dict[str, Any]:
    tpl = find_template("adr.md", "as-decision-review") or find_template("adr-template.md")
    if not tpl:
        raise WorkbenchError("TEMPLATE_NOT_FOUND", "ADR template not found (as-decision-review/templates/adr.md).")
    d = Path(args.dir)
    d.mkdir(parents=True, exist_ok=True)
    nums = [int(m.group(1)) for f in d.glob("*.md") for m in [re.match(r"(\d{4})-", f.name)] if m]
    number = f"{(max(nums) + 1) if nums else 1:04d}"
    slug = re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")[:60] or "decision"
    text = tpl.read_text(encoding="utf-8")
    fill = {"NUMBER": number, "TITLE": args.title.strip(), "DATE": dt.date.today().isoformat(),
            "OWNER": args.owner or "{{OWNER}}", "PROPOSED_ACCEPTED_SUPERSEDED": "Proposed"}
    if args.decision_result:
        res = load_json(Path(args.decision_result), {})
        ranked = res.get("ranked_options", [])
        rows = "\n".join(
            f"| {o['name']} | {o['weighted_score']} | {'yes: ' + '; '.join(o['disqualification_reasons']) if o['disqualified'] else 'no'} "
            f"| {{{{STRENGTH}}}} | {('; '.join(o.get('risks', [])) or '{{RISK}}')} |" for o in ranked)
        text = re.sub(r"(\| Option \| Weighted Score.*\n\|[-:| ]+\|\n)(?:\|.*\{\{OPTION_[AB]\}\}.*\n)+", lambda m: m.group(1) + rows + "\n", text)
        if res.get("recommended_option"):
            fill["SELECTED_OPTION"] = res["recommended_option"]
        sens = res.get("sensitivity")
        if sens:
            text += ("\n## Sensitivity (from decision-score)\n"
                     f"- Margin: {sens.get('margin')} | robustness: **{sens.get('robustness')}**\n"
                     + "".join(f"- Weight flip: {f['criterion']} {f['from']} -> {f['flip_at']} makes {f['new_winner']} win\n" for f in sens.get("weight_flips", []))
                     + "".join(f"- Warning: {w}\n" for w in sens.get("warnings", [])))
    for k, v in fill.items():
        text = text.replace("{{" + k + "}}", v)
    out = d / f"{number}-{slug}.md"
    out.write_text(text, encoding="utf-8")
    return {"status": "OK", "adr": str(out), "number": number,
            "placeholders_left": sorted(set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", text)))}


def cmd_adr_check(args: argparse.Namespace) -> Dict[str, Any]:
    text = Path(args.file).read_text(encoding="utf-8")
    heads = [h.strip() for h in re.findall(r"^##\s+(.+?)\s*$", text, re.M)]
    problems = []
    for s in ADR_REQUIRED_SECTIONS:
        match = next((h for h in heads if h.lower().startswith(s.lower())), None)
        if not match:
            problems.append(f"missing section: {s}")
            continue
        body = re.search(rf"^##\s+{re.escape(match)}\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
        if not body or len(re.sub(r"[\s|*:-]+", "", body.group(1))) < 10:
            problems.append(f"empty section: {s}")
    left = sorted(set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", text)))
    if left:
        problems.append("unfilled placeholders: " + ", ".join(left))
    if not re.search(r"\bR[0-3]\b", text):
        problems.append("Reversibility must state a class R0-R3")
    opts = re.search(r"^##\s+Evaluated Options\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    if opts and len([l for l in opts.group(1).splitlines() if l.strip().startswith("|") and not re.fullmatch(r"\|[\s:|-]+\|?", l.strip())]) < 3:
        problems.append("Evaluated Options needs at least two option rows")
    return {"status": "PASS" if not problems else "FAIL", "file": args.file, "problems": problems}


# ---------------------------------------------------------------- debug report / scope
def enforce_debug_target(state_dir: Path, project_root: Path, resolved: Path) -> None:
    dbg = load_json(state_dir / "debug_ledger.json", {})
    targets = dbg.get("target_files") or []
    if not targets:
        raise WorkbenchError("NO_DEBUG_TARGET", "No target file recorded. Use debug-hypothesis --target-file <file the user named>.")
    root = project_root.resolve()
    allowed = {(root / t).resolve() if not Path(t).is_absolute() else Path(t).resolve() for t in targets}
    if resolved not in allowed:
        raise WorkbenchError("OUT_OF_DEBUG_SCOPE",
                             f"{resolved} is not a debug target. Ask the user before reading other files.",
                             {"targets": sorted(str(a) for a in allowed)})


def cmd_debug_report(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = Path(args.state_dir)
    dbg = load_json(state_dir / "debug_ledger.json", None)
    if not dbg:
        raise WorkbenchError("NO_DEBUG_LEDGER", "No debug ledger. Start with debug-hypothesis --symptom ... --target-file ...")
    hyps = dbg.get("hypotheses", [])
    confirmed = [h for h in hyps if h["status"] == "CONFIRMED"]
    tripped = dbg.get("circuit_breaker_tripped", False)
    L = [f"# {'Diagnostic Escalation Brief' if not confirmed else 'Root-Cause Report'}: {dbg.get('symptom') or 'unnamed symptom'}", "",
         f"- **Generated At**: `{utc_now_iso()}`",
         f"- **Target Files**: {', '.join(f'`{t}`' for t in dbg.get('target_files', [])) or 'not recorded'}",
         f"- **Circuit Breaker**: `{'TRIPPED' if tripped else 'not tripped'}` ({dbg.get('failed_attempts', 0)} falsified)", "",
         "## Observed Symptom & Reproduction", f"- **Symptom**: {dbg.get('symptom') or 'not recorded'}",
         f"- **Repro**: `{dbg.get('repro_command') or 'not recorded'}`", "",
         "## Hypotheses Ledger", "| ID | Statement | Prediction | Test | Status | Evidence |", "|---|---|---|---|---|---|"]
    for h in hyps:
        cell = lambda x: (x or "-").replace("|", "/").replace("\n", " ")
        L.append(f"| `{h['id']}` | {cell(h['statement'])} | {cell(h['prediction'])} | `{cell(h['test_command'])}` | {h['status']} | {cell(h.get('evidence'))} |")
    L += ["", "## Root Cause", (f"{confirmed[-1]['statement']} (confirmed by `{confirmed[-1]['id']}`: {confirmed[-1].get('evidence') or 'see ledger'})"
                                 if confirmed else "Not established within the hypothesis budget."), "",
          "## Fix Applied", args.fix or "None.", "", "## Not Checked / Open Risks", args.open_risk or "List what was not verified.", "",
          "## What Is Needed to Unblock" if not confirmed else "## Verification",
          args.needed or ("Missing telemetry, a decision from the user, or permission to widen scope." if not confirmed
                          else "Re-run the repro command and record the result with verify-delivery."), ""]
    text = "\n".join(L)
    out = Path(args.output or state_dir / "DEBUG_REPORT.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return {"status": "OK", "report": str(out), "root_cause_confirmed": bool(confirmed), "circuit_breaker_tripped": tripped}


# ---------------------------------------------------------------- verify helpers
def run_observed(cmd_str: str, timeout: int, cwd: Optional[str]) -> Dict[str, Any]:
    start = dt.datetime.now()
    try:
        proc = subprocess.run(cmd_str, shell=True, capture_output=True, text=True, timeout=timeout, cwd=cwd or None)
        code, out, err, timed_out = proc.returncode, proc.stdout, proc.stderr, False
    except subprocess.TimeoutExpired as exc:
        dec = lambda b: b.decode("utf-8", "replace") if isinstance(b, bytes) else (b or "")
        code, out, err, timed_out = 124, dec(exc.stdout), dec(exc.stderr) + f"\nTIMEOUT after {timeout}s", True
    return {"command": cmd_str, "exit_code": code, "passed": code == 0, "timed_out": timed_out,
            "duration_seconds": round((dt.datetime.now() - start).total_seconds(), 2),
            "stdout_preview": out[-1000:], "stderr_preview": err[-1000:]}


def ladder_level(artifacts: List[Dict[str, Any]], results: List[Dict[str, Any]]) -> Tuple[str, List[str]]:
    achieved, not_checked = "L0", []
    for lv in VERIFY_LEVELS[1:]:
        if lv == "L1":
            checks = [a["level"] != "MISSING_OR_EMPTY" for a in artifacts]
        else:
            checks = [r["passed"] for r in results if r.get("level") == lv]
        if not checks:
            not_checked.append(lv)
            continue
        if all(checks):
            achieved = lv
        else:
            break
    return achieved, not_checked


def git_snapshot(cwd: Optional[str]) -> Dict[str, Any]:
    def g(*a: str) -> str:
        try:
            return subprocess.run(["git", *a], cwd=cwd or None, capture_output=True, text=True, timeout=10).stdout.strip()
        except (OSError, subprocess.TimeoutExpired):
            return ""
    head = g("rev-parse", "HEAD")
    return {"head": head or None, "dirty": bool(g("status", "--porcelain")) if head else None}


# ---------------------------------------------------------------- handoff check
HANDOFF_REQUIRED = ["Objective & Current State", "Completed Work", "Pending Next Steps", "Active Blockers",
                    "Evidence & Verification Snapshot", "Decisions & Open Questions", "Resume Instructions"]


def cmd_handoff_check(args: argparse.Namespace) -> Dict[str, Any]:
    path = Path(args.file or Path(args.state_dir) / "HANDOFF.md")
    if not path.exists():
        raise WorkbenchError("FILE_NOT_FOUND", f"Handoff file not found: {path}")
    text = path.read_text(encoding="utf-8")
    problems, warnings = [], []
    for s in HANDOFF_REQUIRED:
        m = re.search(rf"^##\s+(?:\d+\.\s+)?{re.escape(s)}[^\n]*\n(.*?)(?=^##\s|\Z)", text, re.M | re.S)
        if not m:
            problems.append(f"missing section: {s}")
        elif len(m.group(1).strip()) < 3:
            problems.append(f"empty section: {s}")
    if re.search(r"^- None remaining\.", text, re.M) and re.search(r"`(PARTIAL|BLOCKED)`", text):
        problems.append("status is PARTIAL/BLOCKED but no next steps are listed")
    m = re.search(r"Generated At\*\*: `([^`]+)`", text)
    if m:
        try:
            age_h = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(m.group(1))).total_seconds() / 3600
            if age_h > float(args.max_age_hours):
                warnings.append(f"handoff is {age_h:.0f}h old: re-verify state before acting")
        except ValueError:
            warnings.append("unparseable Generated At timestamp")
    m = re.search(r"Git HEAD\*\*: `([0-9a-f]{7,40}|none)`", text)
    if m and m.group(1) != "none":
        cur = git_snapshot(None).get("head")
        if cur and not cur.startswith(m.group(1)):
            warnings.append(f"git HEAD moved since handoff ({m.group(1)} -> {cur[:12]}): read the diff first")
    return {"status": "PASS" if not problems else "FAIL", "file": str(path), "problems": problems, "warnings": warnings}


# ---------------------------------------------------------------- artifacts
def _artifact_dir() -> Optional[Path]:
    t = find_template("technical-report.md", "as-artifact-studio")
    return t.parent if t else None


def cmd_artifact_list(args: argparse.Namespace) -> Dict[str, Any]:
    d = _artifact_dir()
    if not d:
        raise WorkbenchError("TEMPLATE_NOT_FOUND", "as-artifact-studio/templates not found next to this workbench copy.")
    items = []
    for f in sorted(d.iterdir()):
        if f.is_file():
            first = next((l for l in f.read_text(encoding="utf-8").splitlines() if l.startswith("<!--")), "")
            items.append({"type": f.stem, "file": str(f), "purpose": first.strip("<!-> ")})
    return {"status": "OK", "templates": items}


def cmd_artifact_new(args: argparse.Namespace) -> Dict[str, Any]:
    d = _artifact_dir()
    if not d:
        raise WorkbenchError("TEMPLATE_NOT_FOUND", "as-artifact-studio/templates not found next to this workbench copy.")
    match = [f for f in d.iterdir() if f.is_file() and (f.stem == args.type or f.name == args.type)]
    if not match:
        raise WorkbenchError("UNKNOWN_ARTIFACT_TYPE", f"Unknown type {args.type!r}.", {"available": sorted(f.stem for f in d.iterdir() if f.is_file())})
    out = Path(args.output)
    if out.exists() and not args.force:
        raise WorkbenchError("FILE_EXISTS", f"{out} exists (use --force).")
    text = match[0].read_text(encoding="utf-8").replace("{{TITLE}}", args.title).replace("{{DATE}}", dt.date.today().isoformat())
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return {"status": "OK", "artifact": str(out), "type": match[0].stem,
            "placeholders_left": sorted(set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", text)))}


# ---------------------------------------------------------------- provider neutrality
_BANNED_HEX = ("706572706c6578697479", "70706c78", "736f6e6172")


def scan_vendor_references(base: Path) -> List[Dict[str, Any]]:
    """Return hits of banned research-vendor references under base (used by selfcheck and doctor)."""
    words = [bytes.fromhex(h).decode() for h in _BANNED_HEX]
    pat = re.compile(rf"({re.escape(words[0])}|{re.escape(words[1])}[-_]|\b{words[2]}\b)", re.IGNORECASE)
    hits = []
    for f in sorted(base.rglob("*")):
        if not f.is_file() or any(p in {".git", "__pycache__", ".local-workbench"} for p in f.parts) or f.suffix in {".pyc", ".zip"}:
            continue
        try:
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if pat.search(line):
                    hits.append({"file": str(f.relative_to(base)), "line": i, "text": line.strip()[:120]})
        except OSError:
            continue
    return hits


def cmd_selfcheck(args: argparse.Namespace) -> Dict[str, Any]:
    base = Path(args.path or Path(__file__).resolve().parent)
    hits = scan_vendor_references(base)
    return {"status": "PASS" if not hits else "FAIL", "scanned_root": str(base), "violations": hits[:100]}


# ============================================================================
# v3.0 additions: doctor, as-spec-builder, as-code-review, knowledge base
# ============================================================================

SPEC_LEDGER_NAME = "spec_ledger.json"
REVIEW_LEDGER_NAME = "review_ledger.json"
KB_LEDGER_NAME = "kb_ledger.json"
DATA_LEDGER_NAME = "data_ledger.json"
MAX_DATASET_BYTES = 64 * 1024 * 1024  # 64 MB cap for dataset hashing
DEVIL_LEDGER_NAME = "devil_ledger.json"
QC_LEDGER_NAME = "qc_ledger.json"
JOURNAL_LEDGER_NAME = "journal_ledger.json"
JOURNAL_OUTCOMES = ("HIT", "MISS", "PARTIAL")
JOURNAL_BANDS = ((50, 69), (70, 84), (85, 100))

# Vague terms: the words that make an answer unjudgeable. Each maps to the
# clarifying question it demands (v3.6 as-question-contract).
QC_VAGUE_TERMS: Dict[str, str] = {
    "better": "better by which measure (speed, cost, maintainability, ...)?",
    "best": "best by which measure, and for whom?",
    "optimal": "optimal against which constraints?",
    "improve": "improve which metric, from what to what?",
    "faster": "faster by how much, measured where?",
    "cheaper": "cheaper on which cost line (license, ops, engineering time)?",
    "modernize": "modernize which property — the stack, the interface, the ops?",
    "efficient": "efficient in which resource — time, money, tokens, attention?",
    "scalable": "scale to what load, measured how?",
    "robust": "robust against which failure class?",
    "user-friendly": "friendly for which user doing which task?",
    "clean": "clean by which rule — style guide, architecture boundary, dead code?",
    "simple": "simple for whom — the writer or the next reader?",
    "production-ready": "ready by whose definition — traffic, on-call, compliance?",
    "daha iyi": "hangi ölçüte göre daha iyi (hız, maliyet, bakım, ...)?",
    "en iyi": "hangi ölçüte ve kime göre en iyi?",
    "verimli": "hangi kaynakta verimli — zaman, para, emek, dikkat?",
    "hızlı": "ne kadar hızlı, nerede ve nasıl ölçülecek?",
    "temiz": "hangi kurala göre temiz — stil, mimari sınırı, ölü kod?",
    "basit": "kimin için basit — yazan için mi, okuyan için mi?",
    "kullanışlı": "hangi kullanıcı, hangi iş için kullanışlı bulacak?",
    "ölçeklenebilir": "hangi yüke kadar, nasıl ölçülecek?",
}

DEVIL_SEVERITIES = ("FATAL", "SERIOUS", "MINOR")
DEVIL_CATEGORIES = (
    "unfounded-assumption",      # the plan rests on a belief nobody verified
    "missing-evidence",          # a load-bearing claim has no source or measurement
    "second-order-effect",       # the immediate effect is fine; the follow-on is not
    "alternative-explanation",   # the same observations support a different conclusion
    "cost-complexity",           # the plan is possible but costs more than claimed
    "reversibility",             # once done, undoing it is slow, expensive or impossible
    "timing",                    # right plan, wrong moment (too early / too late)
    "external-risk",             # success depends on a party or event outside your control
)

# Attack plans per plan archetype (v3.5): which assumptions to attack first,
# which premortem questions prime real divergence, what reference class the
# outside view should reach for, and which kill signals fit the archetype.
DEVIL_ARCHETYPES: Dict[str, Dict[str, Any]] = {
    "build": {
        "label": "Build a system, feature or tool",
        "attack_order": [
            "complexity-budget — the plan's true scope vs the time and skill actually available; "
            "the last 20% of scope eats the first 80% of the calendar",
            "hidden-workload — edge cases, error paths, migrations, docs, ops: the unglamorous "
            "majority that the pitch slide never shows",
            "dependency-risk — every external piece: what breaks, who fixes it, when it dies",
            "skill-assumption — the plan assumes abilities nobody in the room has demonstrated",
            "integration-seam — where the new thing meets the old thing is where it fails first",
            "abandonment-risk — who maintains this in month six, and does that person exist",
        ],
        "premortem_prompts": [
            "It shipped late and over budget — which underestimated part ate the calendar?",
            "It works in the demo and fails in production — which seam broke?",
            "Six months on, nobody touches it — why did it stop being maintained?",
        ],
        "base_rate_hint": "software projects of similar scope: delivered on time and complete",
        "kill_signals": [
            "two consecutive weeks with the same blocking defect unresolved",
            "scope grows past the agreed non-goals without a new decision",
        ],
    },
    "launch": {
        "label": "Launch a product, feature, campaign or public release",
        "attack_order": [
            "demand-evidence — is there evidence anyone wants this, or only enthusiasm",
            "timing-window — too early (no market) vs too late (entrenched winner)",
            "single-point-failure — the one review, approval or dependency that can stall it",
            "reversibility — what is permanently on the record the day after launch",
            "success-capacity — if it works, can you serve/fulfill/support the volume",
            "narrative-risk — how the worst plausible misreading spreads, and the response",
        ],
        "premortem_prompts": [
            "The launch landed and nobody came — where did the audience assumption break?",
            "It worked too well and buckled — which capacity assumption failed?",
            "Day three: the one screenshot everyone is quoting — what is it?",
        ],
        "base_rate_hint": "launches of this type: they moved their target metric",
        "kill_signals": [
            "pre-committed adoption/engagement threshold not hit by the review date",
            "top user complaint becomes the product's public identity",
        ],
    },
    "migrate": {
        "label": "Migrate: platform, database, cloud, provider or rewrite",
        "attack_order": [
            "rollback-path — can you actually get back, and has anyone tested that path",
            "data-loss-surface — every transformation, encoding and edge record that can silently break",
            "parallel-run-cost — running both systems at once: money, sanity, drift",
            "freeze-fallacy — 'we will not touch the old system during the migration' never holds",
            "estimation-anchor — migrations average several times their first estimate; what is yours",
            "exit-trigger — the observable point where the right move is to stop and undo",
        ],
        "premortem_prompts": [
            "Cutover week: what specifically broke that 'just needed a script'?",
            "Six months later you are back on the old system — what dragged you back?",
            "The data checked out and the business numbers didn't — which transformation lied?",
        ],
        "base_rate_hint": "comparable migrations: completed without material incident",
        "kill_signals": [
            "parallel-run discrepancy above the agreed threshold after two checks",
            "rollback rehearsal (not the plan — the rehearsal) fails",
        ],
    },
    "hire": {
        "label": "Add people: hire, partner, co-founder or outsource",
        "attack_order": [
            "problem-fit — is the actual bottleneck a missing person, or something a person cannot fix",
            "key-person-risk — the plan works only if this specific human performs",
            "ramp-reality — the months before contribution exceeds cost",
            "incentive-alignment — what this person is optimizing for, honestly",
            "chemistry-evidence — the specific past collaboration that proves it works with this team",
            "unmake-decision — how expensive is it to undo this in 90 days",
        ],
        "premortem_prompts": [
            "90 days in and it is not working — what did the interviews never test?",
            "It worked, then they left — what made the role a launchpad instead of a home?",
            "The output is fine and the team is worse — what broke below the surface?",
        ],
        "base_rate_hint": "similar hires/partnerships: still delivering value at the one-year mark",
        "kill_signals": [
            "agreed 90-day deliverables missed with no credible recovery plan",
            "alignment conversation happened twice and changed nothing",
        ],
    },
    "buy": {
        "label": "Buy or adopt a tool, service or vendor",
        "attack_order": [
            "problem-existence — the workflow this tool fixes: does it actually cost what you think",
            "lock-in-surface — data, formats, integrations: the cost of leaving in 18 months",
            "tco-honesty — licenses are the small number; setup, training, ops, drift are the big one",
            "vendor-mortality — what happens to you if they are acquired, pivot or die",
            "integration-reality — the promised connector vs your actual edge cases",
            "adoption-risk — the tool works and nobody uses it: the default failure mode",
        ],
        "premortem_prompts": [
            "Twelve months in, the old tool is still the real one — why did adoption fail?",
            "The renewal price tripled and you paid it — what made leaving unthinkable?",
            "The vendor's roadmap diverged from your needs — which promised feature never came?",
        ],
        "base_rate_hint": "tool adoptions of this kind: still the primary tool two years later",
        "kill_signals": [
            "adoption below the agreed usage threshold at the 90-day review",
            "migration-out cost estimate exceeds the value the tool has delivered",
        ],
    },
    "process": {
        "label": "Change how the team works: methodology, reorg or policy",
        "attack_order": [
            "problem-evidence — the pain this process fixes: measured, or remembered inaccurately",
            "adoption-friction — every extra step is a tax; who pays it and will they revolt",
            "ceremony-vs-value — the parts that feel productive and change nothing",
            "metric-gaming — what this process rewards people for optimizing, and how they will",
            "transition-trough — the productivity dip before the gain; can the team survive it",
            "reversal-plan — how you admit it failed and go back without losing face",
        ],
        "premortem_prompts": [
            "Everyone signed up and nobody changed — where did the daily reality win?",
            "The numbers improved because the numbers were redefined — what was gamed?",
            "The good parts survived and the meetings doubled — what calcified?",
        ],
        "base_rate_hint": "process changes of this type: still in force, unmodified, a year later",
        "kill_signals": [
            "the named problem the process fixes is still occurring at review date",
            "two consecutive retros call out the same part of the process as net-negative",
        ],
    },
    "idea": {
        "label": "Test a raw product, business, research or creative idea before investing",
        "attack_order": [
            "premise-validity — is the pain real and urgent, or an invented vitamin problem",
            "distribution-blindspot — even if the product is great, how do the first 100 people find it",
            "switching-inertia — why would someone leave their current messy workaround today",
            "differentiation-durability — if an incumbent copies this in 90 days, what remains yours",
            "unit-reality — does the rough effort/cost vs value math survive a napkin check",
            "founder-bias — are you building for yourself instead of a named buyer segment",
        ],
        "premortem_prompts": [
            "You built it, showed it to 50 target users, and everyone said 'cool' and left — why?",
            "Six months in, you spent 80% of your time on something nobody paid for — which assumption lied?",
            "A boring existing tool solved 90% of the job for free — what did the idea ignore?",
        ],
        "base_rate_hint": "unvalidated new product/feature ideas: reach sustained organic usage",
        "kill_signals": [
            "fewer than 3 of 10 target users commit time, data or money in the validation probe",
            "users praise the concept but cannot name a recent concrete week they needed it",
        ],
    },
    "strategy": {
        "label": "Stress-test a multi-quarter strategy, positioning or strategic bet",
        "attack_order": [
            "false-kernel — is there a real diagnosis + guiding policy + coherent actions, or just a goal list",
            "competitor-reaction — assume rivals are smart and awake; how do they counter your move",
            "resource-dispersion — what are you explicitly NOT doing so this bet actually gets enough fuel",
            "moat-decay — does this strategy compound an advantage or burn runway on a commodity race",
            "second-order-incentives — how will your own team/partners game the metrics this creates",
            "execution-chain — which single weak link in the coherent actions collapses the whole bet",
        ],
        "premortem_prompts": [
            "A year later the strategy deck still looks smart and market share dropped — what failed in reality?",
            "Your strongest competitor responded in week 6 with a move you never modeled — what was it?",
            "Everything was marked 'priority 1', so nothing actually shifted — where did focus leak?",
        ],
        "base_rate_hint": "major strategic pivots/bets in this category: hit their 12-month target",
        "kill_signals": [
            "leading indicator misses threshold for two consecutive review cycles with no causal explanation",
            "core trade-off is violated (resources quietly split back across abandoned initiatives)",
        ],
    },
    "pricing": {
        "label": "Change pricing, packaging, tiers or monetization model",
        "attack_order": [
            "wtp-anchor — is willingness-to-pay backed by real purchase friction or survey optimism",
            "churn-cliff — which specific high-value cohort sits right at the breaking point of this raise",
            "tier-cannibalization — can buyers downgrade or game the value metric to pay less",
            "value-metric-mismatch — does price scale with the value the customer actually feels",
            "grandfathering-backlash — how will existing vocal accounts react publicly on day one",
            "sales-friction — does the new structure add approval cycles that stall conversion",
        ],
        "premortem_prompts": [
            "ARPA rose 15% and net revenue retention dropped 25% — which cohort left and why?",
            "Support and sales spent two months granting manual exceptions — why didn't the new tiers hold?",
            "A competitor ran a switching campaign quoting your pricing page — what line did they screenshot?",
        ],
        "base_rate_hint": "pricing restructures without prior cohort canary tests: net-positive after 2 renewal cycles",
        "kill_signals": [
            "canary cohort churn or downgrade rate exceeds the pre-set ceiling in the first 30 days",
            "sales cycle length or discount-override requests double after rollout",
        ],
    },
    "pitch": {
        "label": "Stress-test an executive, investor, customer or board pitch",
        "attack_order": [
            "denominator-check — are the headline percentages hiding tiny bases or cherry-picked windows",
            "narrative-jump — where does the slide deck jump from correlation/vision to unproven inevitability",
            "unstated-risk — what is the elephant in the room the audience will ask in Q&A minute one",
            "ask-to-proof-gap — does the evidence earned so far justify the size of the ask",
            "alternative-use-of-capital — why fund/approve THIS instead of the boring safe alternative",
        ],
        "premortem_prompts": [
            "Slide 4 triggered a skeptical question that derailed the rest of the meeting — what was it?",
            "Everyone nodded politely and then passed over email — what unspoken doubt killed the deal?",
            "Due diligence surfaced one contradiction with the pitch narrative — which claim broke?",
        ],
        "base_rate_hint": "pitches of this stage and ask size: convert on first pass without major rework",
        "kill_signals": [
            "the hardest Q&A objection still has no evidence-backed answer before stepping into the room",
            "headline claim cannot survive a 60-second check against raw source numbers",
        ],
    },
    "research-claim": {
        "label": "Challenge a research conclusion, benchmark claim or analytical thesis",
        "attack_order": [
            "selection-bias — how were the samples/benchmarks chosen, and what was left out",
            "confounding-variable — what alternative mechanism explains the same data equally well",
            "external-validity — does this result hold outside the lab/prompt/dataset where it was measured",
            "proxy-misalignment — is the metric actually measuring what the headline claims",
            "stale-baseline — is the comparison against an outdated or weak baseline",
            "multiple-testing — how many variants were tried before picking the reported winner",
        ],
        "premortem_prompts": [
            "An independent replication failed to reproduce the headline gain — what artifact caused the original lift?",
            "Six months in production, the benchmark winner underperformed the simple baseline — why?",
            "A peer reviewer invalidated the conclusion with one question about the dataset — what did they spot?",
        ],
        "base_rate_hint": "author-reported benchmark wins without independent replication: hold up out-of-distribution",
        "kill_signals": [
            "effect disappears when tested on a held-out or entity-disjoint split",
            "key claim relies solely on unverified secondary summaries rather than primary data",
        ],
    },
    "campaign": {
        "label": "Stress-test an integrated ATL / digital / social / AI creative campaign before client sign-off or production",
        "attack_order": [
            "sea-of-sameness — if we swapped the client logo for their #1 rival, would anyone notice",
            "insight-hollowness — is the consumer tension real human behavior, or agency deck jargon",
            "cultural-backlash — how does the worst Twitter/Instagram screenshot read out of context on day one",
            "rok-and-ip-trap — comparative claims, substantiation, regulated categories, AI likeness/copyright clearance",
            "production-craft-gap — does the chosen shoot/hybrid-AI/full-AI tier actually hold the craft bar",
            "commercial-disconnect — will this move actual brand consideration/sales, or only win jury applause",
        ],
        "premortem_prompts": [
            "The campaign aired across TV and social and became a meme for the wrong reason — what frame backfired?",
            "The client loved the deck, production finished, and sales/brand-lift stayed completely flat — what broke?",
            "RÖK or legal flagged the hero claim 48 hours before media booking — which line wasn't substantiated?",
        ],
        "base_rate_hint": "integrated brand campaigns in crowded FMCG/telecom/auto categories: achieve measurable brand lift",
        "kill_signals": [
            "concept fails the logo-swap test with two independent creative reviewers",
            "blocking RÖK substantiation or AI IP/likeness clearance remains unresolved before shoot/generation lock",
        ],
    },
    "agency-pitch": {
        "label": "Stress-test an agency new-business pitch commitment before spending Brand Team capacity",
        "attack_order": [
            "fake-tender-bias — is the procurement tender genuinely open, or a price-benchmarking exercise for the incumbent",
            "spec-work-trap — how many Brand Team hours are burned unpaid vs the realistic probability-weighted fee",
            "scope-bloat-promise — are we over-promising deliverables to win that will bleed margin in month three",
            "chemistry-red-flag — did the brief Q&A show a partner mindset or a transactional vendor squeeze",
            "pitch-vs-delivery-gap — do we actually have an unassigned Marka Takımı to run this brand if we win",
        ],
        "premortem_prompts": [
            "We won the pitch and six months later it is our most unprofitable, high-burnout account — what did we miss?",
            "We burned 400 senior hours and lost to an agency that undercut our retainer by 35% — what early signal screamed no-go?",
            "The CMO who championed us left in month two and procurement froze every creative concept — what wasn't protected?",
        ],
        "base_rate_hint": "competitive multi-agency pitches with 5+ invited agencies and no pitch fee: convert profitably",
        "kill_signals": [
            "client refuses brief Q&A access to real decision-makers (CMO/brand lead)",
            "expected probability-weighted annual fee fails to clear 4x pitch burn cost with no strategic halo",
        ],
    },
}

DEVIL_BIASES = (
    "sunk-cost",
    "confirmation-bias",
    "planning-fallacy",
    "survivorship-bias",
    "narrative-fallacy",
    "local-maximum",
    "authority-bias",
    "scope-neglect",
    "optimism-bias",
    "status-quo-bias",
)

REVIEW_SEVERITIES = ("BLOCKING", "MAJOR", "MINOR", "INFO")
REVIEW_CATEGORIES = ("correctness", "security", "performance", "maintainability", "tests", "style")
KB_STOPWORDS = {
    "the", "a", "an", "of", "to", "in", "and", "or", "is", "are", "for", "how", "what",
    "does", "do", "with", "on", "can", "i", "we", "you", "it", "be", "was", "when", "which",
}


def _load_named_ledger(state_dir: Path, name: str, error_code: str, hint: str) -> Tuple[Path, Dict[str, Any]]:
    ensure_state_dir(state_dir)
    path = state_dir / name
    if not path.exists():
        raise WorkbenchError(error_code, f"No {name} at {path}. {hint}")
    return path, load_json(path, {})


# ---------------------------------------------------------------- spec builder


def cmd_spec_new(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / SPEC_LEDGER_NAME
    goal = args.goal.strip()
    if len(goal) < 20:
        raise WorkbenchError(
            "GOAL_TOO_SHORT",
            "State the goal in at least 20 characters so success is later testable.",
            {"current_length": len(goal)},
        )
    if path.exists() and not args.force:
        raise WorkbenchError("SPEC_EXISTS", f"{path} already exists. Pass --force to restart the spec from scratch.")
    stories = [
        {"id": f"US{i + 1}", "text": s.strip(), "criteria": [], "status": "DRAFT"}
        for i, s in enumerate(args.story or [])
        if s.strip()
    ]
    ledger = {
        "title": (args.title or goal[:80]).strip(),
        "goal": goal,
        "non_goals": [n.strip() for n in (args.non_goal or []) if n.strip()],
        "stories": stories,
        "tasks": [],
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "spec_path": str(path),
        "title": ledger["title"],
        "stories": [s["id"] for s in stories],
        "next_action": "Add testable acceptance criteria: spec-criterion --story-id US1 --given ... --when ... --then ...",
    }


def cmd_spec_criterion(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_named_ledger(
        Path(args.state_dir), SPEC_LEDGER_NAME, "NO_SPEC",
        "Start with spec-new --goal ... --story ... --non-goal ...",
    )
    story = next((s for s in ledger.get("stories", []) if s.get("id") == args.story_id), None)
    if not story:
        raise WorkbenchError(
            "UNKNOWN_STORY",
            f"Story {args.story_id} not found in this spec.",
            {"known_stories": [s.get("id") for s in ledger.get("stories", [])]},
        )
    for label, val in (("given", args.given), ("when", args.when), ("then", args.then)):
        if not val or len(val.strip()) < 5:
            raise WorkbenchError(
                f"INVALID_{label.upper()}",
                f"--{label} is required for a testable criterion (at least 5 characters).",
            )
    n = sum(len(s.get("criteria", [])) for s in ledger.get("stories", [])) + 1
    crit = {
        "id": f"AC{n}",
        "story_id": story["id"],
        "given": args.given.strip(),
        "when": args.when.strip(),
        "then": args.then.strip(),
    }
    story.setdefault("criteria", []).append(crit)
    if story.get("status") == "DRAFT":
        story["status"] = "SPECIFIED"
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "criterion": crit,
        "story": story["id"],
        "criteria_in_story": len(story["criteria"]),
        "next_action": "Keep adding criteria, then break the work down with spec-task --task ... --verifies AC1.",
    }


def cmd_spec_task(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_named_ledger(
        Path(args.state_dir), SPEC_LEDGER_NAME, "NO_SPEC",
        "Start with spec-new --goal ... --story ... --non-goal ...",
    )
    task_text = args.task.strip()
    if len(task_text) < 10:
        raise WorkbenchError("TASK_TOO_SHORT", "Describe the task in at least 10 characters.")
    verifies = [v.strip() for v in (args.verifies or []) if v.strip()]
    if not verifies:
        raise WorkbenchError(
            "TASK_NOT_VERIFIABLE",
            "Every task must --verifies at least one acceptance criterion ID (e.g. --verifies AC1). "
            "Work that verifies nothing does not belong in the plan.",
        )
    known_crits = {c["id"] for s in ledger.get("stories", []) for c in s.get("criteria", [])}
    missing = [v for v in verifies if v not in known_crits]
    if missing:
        raise WorkbenchError(
            "UNKNOWN_CRITERION",
            f"Task references unknown criterion IDs: {missing}.",
            {"known_criteria": sorted(known_crits)},
        )
    deps = [d.strip() for d in (args.depends_on or []) if d.strip()]
    known_tasks = {t["id"] for t in ledger.get("tasks", [])}
    missing_deps = [d for d in deps if d not in known_tasks]
    if missing_deps:
        raise WorkbenchError(
            "UNKNOWN_TASK",
            f"--depends-on references unknown task IDs: {missing_deps} (dependencies must already exist).",
            {"known_tasks": sorted(known_tasks)},
        )
    tid = f"T{len(ledger.get('tasks', [])) + 1}"
    entry = {"id": tid, "task": task_text, "verifies": verifies, "depends_on": deps, "created_at": utc_now_iso()}
    ledger.setdefault("tasks", []).append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "task": entry,
        "next_action": "After implementing each task, prove it with verify-delivery and reference the criterion ID in the summary.",
    }


def _spec_cycle_exists(tasks: List[Dict[str, Any]]) -> bool:
    graph = {t["id"]: list(t.get("depends_on", [])) for t in tasks}
    visiting: set = set()
    done: set = set()

    def visit(node: str) -> bool:
        if node in done:
            return False
        if node in visiting:
            return True
        visiting.add(node)
        for dep in graph.get(node, []):
            if visit(dep):
                return True
        visiting.discard(node)
        done.add(node)
        return False

    return any(visit(t) for t in graph)


def cmd_spec_check(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_named_ledger(
        Path(args.state_dir), SPEC_LEDGER_NAME, "NO_SPEC",
        "Start with spec-new --goal ... --story ... --non-goal ...",
    )
    problems: List[str] = []
    warnings: List[str] = []
    if len(ledger.get("goal", "").strip()) < 20:
        problems.append("goal is shorter than 20 characters")
    stories = ledger.get("stories", [])
    if not stories:
        problems.append("no user stories recorded")
    for s in stories:
        if not s.get("text", "").strip():
            problems.append(f"{s['id']}: empty story text")
        if not s.get("criteria"):
            problems.append(f"{s['id']}: no acceptance criteria (spec-criterion --story-id {s['id']})")
        for c in s.get("criteria", []):
            for part in ("given", "when", "then"):
                if len(c.get(part, "").strip()) < 5:
                    problems.append(f"{c['id']} ({s['id']}): incomplete '{part}' clause")
    if not ledger.get("non_goals"):
        warnings.append("no non-goals recorded: state what is explicitly out of scope")
    tasks = ledger.get("tasks", [])
    known_crits = {c["id"] for s in stories for c in s.get("criteria", [])}
    covered = {v for t in tasks for v in t.get("verifies", [])}
    crits_without_tasks = sorted(known_crits - covered)
    if known_crits and crits_without_tasks:
        warnings.append(f"criteria with no implementing task: {', '.join(crits_without_tasks)}")
    if tasks and not crits_without_tasks and known_crits:
        pass
    if _spec_cycle_exists(tasks):
        problems.append("task dependency cycle detected")
    status = "PASS" if not problems else "FAIL"
    return {
        "status": status,
        "spec_path": str(path),
        "problems": problems,
        "warnings": warnings,
        "coverage": {
            "stories": len(stories),
            "criteria": len(known_crits),
            "tasks": len(tasks),
            "covered_criteria": sorted(covered),
            "criteria_without_tasks": crits_without_tasks,
        },
        "checked_at": utc_now_iso(),
    }


# ---------------------------------------------------------------- code review


def cmd_review_init(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / REVIEW_LEDGER_NAME
    if len(args.title.strip()) < 5:
        raise WorkbenchError("TITLE_TOO_SHORT", "Give the review a title of at least 5 characters.")
    if not args.target.strip():
        raise WorkbenchError("EMPTY_TARGET", "State what is being reviewed (file, PR, diff range, module).")
    if path.exists() and not args.force:
        raise WorkbenchError("REVIEW_EXISTS", f"{path} already exists. Pass --force to restart the review.")
    ledger = {
        "title": args.title.strip(),
        "target": args.target.strip(),
        "focus": [f.strip() for f in (args.focus or []) if f.strip()],
        "findings": [],
        "started_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "review_path": str(path),
        "target": ledger["target"],
        "next_action": "Inspect only the declared target. Record findings with review-finding --file ... --description ...",
    }


def cmd_review_finding(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_named_ledger(
        Path(args.state_dir), REVIEW_LEDGER_NAME, "NO_REVIEW",
        "Start with review-init --title ... --target ...",
    )
    if not args.file.strip():
        raise WorkbenchError("EMPTY_FILE", "--file is required so every finding is locatable.")
    description = args.description.strip()
    if len(description) < 10:
        raise WorkbenchError("DESCRIPTION_TOO_SHORT", "Describe the finding in at least 10 characters.")
    line = int(args.line) if args.line is not None else None
    if line is not None and line < 1:
        raise WorkbenchError("INVALID_LINE", "--line must be >= 1.")
    duplicate = any(
        f.get("file") == args.file.strip()
        and f.get("line") == line
        and f.get("description") == description
        for f in ledger.get("findings", [])
    )
    if duplicate and not args.allow_duplicate:
        raise WorkbenchError("DUPLICATE_FINDING", "This exact finding (file, line, description) is already recorded.")
    fid = f"F{len(ledger.get('findings', [])) + 1}"
    entry = {
        "id": fid,
        "file": args.file.strip(),
        "line": line,
        "severity": args.severity,
        "category": args.category,
        "description": description,
        "suggestion": (args.suggestion or "").strip(),
        "created_at": utc_now_iso(),
    }
    ledger.setdefault("findings", []).append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    counts = _review_counts(ledger)
    return {
        "status": "OK",
        "finding": entry,
        "open_blocking": counts["BLOCKING"],
        "next_action": ("Fix BLOCKING findings before any delivery claim." if counts["BLOCKING"]
                        else "Continue the review or render it with review-report."),
    }


def _review_counts(ledger: Dict[str, Any]) -> Dict[str, int]:
    counts = {sev: 0 for sev in REVIEW_SEVERITIES}
    for f in ledger.get("findings", []):
        counts[f.get("severity", "INFO")] = counts.get(f.get("severity", "INFO"), 0) + 1
    return counts


def cmd_review_report(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_named_ledger(
        Path(args.state_dir), REVIEW_LEDGER_NAME, "NO_REVIEW",
        "Start with review-init --title ... --target ...",
    )
    findings = ledger.get("findings", [])
    counts = _review_counts(ledger)
    verdict = (
        "FAIL" if counts["BLOCKING"]
        else "PASS_WITH_FINDINGS" if (counts["MAJOR"] or counts["MINOR"])
        else "PASS"
    )
    sev_rank = {sev: i for i, sev in enumerate(REVIEW_SEVERITIES)}
    ordered = sorted(findings, key=lambda f: (sev_rank.get(f.get("severity"), 99), f.get("file", ""), f.get("line") or 0))
    lines = [
        f"# Code Review: {ledger.get('title', 'untitled')}",
        "",
        f"- **Generated At**: `{utc_now_iso()}`",
        f"- **Target**: `{ledger.get('target', 'not recorded')}`",
        f"- **Focus**: {', '.join(ledger.get('focus', [])) or 'not recorded'}",
        f"- **Verdict**: **{verdict}** (blocking {counts['BLOCKING']}, major {counts['MAJOR']}, minor {counts['MINOR']}, info {counts['INFO']})",
        "",
        "## Findings",
        "",
    ]
    if not ordered:
        lines.append("- No findings recorded.")
    for f in ordered:
        loc = f"`{f['file']}`" + (f":{f['line']}" if f.get("line") else "")
        lines.append(f"- **{f['id']} [{f['severity']}/{f['category']}]** {loc} — {f['description']}")
        if f.get("suggestion"):
            lines.append(f"  - Suggestion: {f['suggestion']}")
    lines += [
        "",
        "## Severity Model",
        "",
        "- BLOCKING: incorrect, insecure, or loses data. Must be fixed before merge; verdict is FAIL while any is open.",
        "- MAJOR: correct code that will bite soon (missing test on changed behavior, unclear API contract).",
        "- MINOR: worth fixing in passing (naming, small duplication, stale comment).",
        "- INFO: observation, no change requested.",
        "",
        "## Not Reviewed",
        "",
        args.not_reviewed or "Declare what was not inspected so the reader can judge the verdict.",
        "",
    ]
    text = "\n".join(lines)
    out = Path(args.output or Path(args.state_dir) / "REVIEW.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return {
        "status": "FAIL" if verdict == "FAIL" else "OK",
        "verdict": verdict,
        "counts": counts,
        "findings_count": len(findings),
        "report": str(out),
    }


# ---------------------------------------------------------------- knowledge base


def _load_kb(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    """Load the knowledge base; create an empty ledger on first kb-add."""
    ensure_state_dir(state_dir)
    path = state_dir / KB_LEDGER_NAME
    if not path.exists():
        ledger = {"entries": [], "created_at": utc_now_iso(), "updated_at": utc_now_iso()}
        save_json(path, ledger)
        return path, ledger
    ledger = load_json(path, {})
    ledger.setdefault("entries", [])
    return path, ledger


def _kb_tokens(text: str) -> List[str]:
    return [t for t in re.split(r"[^a-z0-9]+", (text or "").lower()) if len(t) > 1 and t not in KB_STOPWORDS]


def cmd_kb_add(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_kb(Path(args.state_dir))
    question = args.question.strip()
    answer = args.answer.strip()
    if len(question) < 10:
        raise WorkbenchError("QUESTION_TOO_SHORT", "State the question in at least 10 characters.")
    if len(answer) < 20:
        raise WorkbenchError("ANSWER_TOO_SHORT", "Answers must carry their reasoning: at least 20 characters.")
    if not (args.source_url or args.source_id or args.assumed):
        raise WorkbenchError(
            "UNSOURCED_ENTRY",
            "Every knowledge entry needs --source-url, --source-id (a registered research source), or --assumed "
            "to record an explicit assumption.",
        )
    if args.source_id:
        _, research = _load_ledger(Path(args.state_dir))
        if args.source_id not in research.get("sources", {}):
            raise WorkbenchError(
                "UNKNOWN_SOURCE_ID",
                f"--source-id {args.source_id} is not registered in the research ledger.",
                {"known_source_ids": sorted(research.get("sources", {}).keys())},
            )
    dup = any(" ".join(e.get("question", "").lower().split()) == " ".join(question.lower().split()) for e in ledger["entries"])
    if dup and not args.force:
        raise WorkbenchError("DUPLICATE_QUESTION", "This question is already in the knowledge base (pass --force to add anyway).")
    eid = f"K{len(ledger['entries']) + 1}"
    entry = {
        "id": eid,
        "question": question,
        "answer": answer,
        "source_url": (args.source_url or "").strip(),
        "source_id": (args.source_id or "").strip(),
        "tags": sorted({t.strip().lower() for t in (args.tag or []) if t.strip()}),
        "assumed": bool(args.assumed),
        "confidence": "LOW" if args.assumed else "MEDIUM",
        "created_at": utc_now_iso(),
    }
    ledger["entries"].append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "entry": entry,
        "entries_count": len(ledger["entries"]),
        "warning": ("Recorded as an explicit assumption (LOW confidence). Revisit with evidence before relying on it."
                    if args.assumed else ""),
    }


def cmd_kb_search(args: argparse.Namespace) -> Dict[str, Any]:
    _, ledger = _load_kb(Path(args.state_dir))
    q_tokens = _kb_tokens(args.query)
    if not q_tokens:
        raise WorkbenchError("EMPTY_QUERY", "The query has no searchable tokens after stop-word removal.")
    results = []
    for e in ledger["entries"]:
        if args.tag and args.tag.lower() not in e.get("tags", []):
            continue
        q_hit = set(_kb_tokens(e.get("question", "")))
        a_hit = set(_kb_tokens(e.get("answer", "")))
        t_hit = set(_kb_tokens(" ".join(e.get("tags", []))))
        score = 3 * len(t_hit & set(q_tokens)) + 2 * len(q_hit & set(q_tokens)) + len(a_hit & set(q_tokens))
        if score > 0:
            results.append({
                "id": e["id"], "score": score, "question": e["question"], "answer": e["answer"],
                "tags": e.get("tags", []), "source_url": e.get("source_url", ""),
                "source_id": e.get("source_id", ""), "assumed": e.get("assumed", False),
            })
    results.sort(key=lambda r: (-r["score"], r["id"]))
    return {
        "status": "OK",
        "query": args.query,
        "matched": len(results),
        "results": results[:20],
        "note": "Deterministic offline keyword match. Open the cited source before quoting an entry in a deliverable.",
    }


def cmd_kb_export(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = Path(args.state_dir)
    _, ledger = _load_kb(state_dir)
    entries = ledger.get("entries", [])
    out = Path(args.output or state_dir / "KNOWLEDGE_BASE.md")
    groups: Dict[str, List[Dict[str, Any]]] = {}
    for e in entries:
        key = e.get("tags", [])[0] if e.get("tags") else "general"
        groups.setdefault(key, []).append(e)
    lines = [
        f"# Knowledge Base: {ledger.get('topic', 'project knowledge') if ledger.get('topic') else 'project knowledge'}",
        "",
        f"- Generated: `{utc_now_iso()}` | entries {len(entries)} | assumptions {sum(1 for e in entries if e.get('assumed'))}",
        "- Entries marked ASSUMPTION have no source. Verify before relying on them.",
        "",
    ]
    for key in sorted(groups):
        lines.append(f"## {key}")
        lines.append("")
        for e in groups[key]:
            lines.append(f"### {e['id']}: {e['question']}")
            lines.append("")
            lines.append(e["answer"])
            if e.get("source_url"):
                lines.append(f"- Source: {e['source_url']}")
            elif e.get("source_id"):
                lines.append(f"- Source: research ledger `{e['source_id']}`")
            else:
                lines.append("- **ASSUMPTION** (unverified)")
            lines.append(f"- Recorded: {e.get('created_at', 'unknown')} | confidence {e.get('confidence', 'MEDIUM')}")
            lines.append("")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    return {"status": "OK", "knowledge_base": str(out), "entries": len(entries)}


# ---------------------------------------------------------------- data analysis
# Grounded analysis of a user-provided data file. The ledger pins the dataset
# identity (path, size, SHA-256); every number in the final report must come
# from a logged finding that carries the exact command or formula which
# produced it. A number without a method is a guess, and guesses become gaps.


def _load_data_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    """Load the data analysis ledger; create an empty one on first register."""
    ensure_state_dir(state_dir)
    path = state_dir / DATA_LEDGER_NAME
    if not path.exists():
        ledger = {"dataset": None, "question": "", "findings": [], "gaps": [],
                  "created_at": utc_now_iso(), "updated_at": utc_now_iso()}
        save_json(path, ledger)
        return path, ledger
    ledger = load_json(path, {})
    ledger.setdefault("dataset", None)
    ledger.setdefault("question", "")
    ledger.setdefault("findings", [])
    ledger.setdefault("gaps", [])
    return path, ledger


def _dataset_drifted(ledger: Dict[str, Any]) -> bool:
    """True when the registered file is gone or no longer matches its hash."""
    ds = ledger.get("dataset") or {}
    p = Path(ds.get("path", ""))
    try:
        return (not p.is_file()) or sha256_file(p) != ds.get("sha256")
    except OSError:
        return True


def cmd_data_register(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_data_ledger(Path(args.state_dir))
    question = (args.question or "").strip() or ledger.get("question", "").strip()
    if len(question) < 15:
        raise WorkbenchError("QUESTION_TOO_SHORT",
                             "State the analytical question in at least 15 characters.")
    file_path = Path(args.path).expanduser()
    if not file_path.is_file():
        raise WorkbenchError("FILE_NOT_FOUND", f"{args.path} is not a file.")
    size = file_path.stat().st_size
    if size > MAX_DATASET_BYTES:
        raise WorkbenchError("FILE_TOO_LARGE",
                             f"{file_path.name} is {size} bytes; the cap is {MAX_DATASET_BYTES}. "
                             "Register a representative sample instead and say so in the report.")
    digest = sha256_file(file_path)
    same_path = bool(ledger["dataset"]) and ledger["dataset"].get("path") == str(file_path)
    if ledger["dataset"] and not same_path and not args.force:
        raise WorkbenchError("DATASET_MISMATCH",
                             f"This ledger already tracks {ledger['dataset'].get('path')}. "
                             "Registering a different dataset resets findings and gaps; pass --force.",
                             {"registered_path": ledger["dataset"].get("path")})
    reset = bool(ledger["dataset"]) and not same_path
    if reset:
        ledger["findings"] = []
        ledger["gaps"] = []
    drift = same_path and ledger["dataset"].get("sha256") != digest
    ledger["dataset"] = {
        "path": str(file_path),
        "bytes": size,
        "sha256": digest,
        "registered_at": utc_now_iso(),
    }
    ledger["question"] = question
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "dataset": ledger["dataset"],
        "question": question,
        "findings_reset": reset,
        "content_drift": drift,
        "findings_count": len(ledger["findings"]),
        "warning": ("Dataset content changed since the last registration; earlier findings may no "
                    "longer hold — re-run their methods or drop them." if drift else ""),
    }


def cmd_data_finding(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_data_ledger(Path(args.state_dir))
    if not ledger["dataset"]:
        raise WorkbenchError("NO_DATASET", "Register the dataset first: data-register --path FILE --question ...")
    statement = args.statement.strip()
    method = args.method.strip()
    result = args.result.strip()
    if len(statement) < 10:
        raise WorkbenchError("STATEMENT_TOO_SHORT", "State the finding in at least 10 characters.")
    if len(method) < 10:
        raise WorkbenchError("METHOD_TOO_SHORT",
                             "Every finding needs its method: the exact command, query or formula that "
                             "produced the number (min 10 characters).")
    if not result:
        raise WorkbenchError("EMPTY_RESULT", "Record the observed result — the value you measured.")
    if _dataset_drifted(ledger):
        raise WorkbenchError("DATASET_DRIFT",
                             "The dataset no longer matches its registered SHA-256. Re-run data-register "
                             "(same path refreshes the hash) and redo the affected findings.")
    fid = f"F{len(ledger['findings']) + 1}"
    finding = {
        "id": fid,
        "statement": statement,
        "method": method,
        "result": result,
        "created_at": utc_now_iso(),
    }
    ledger["findings"].append(finding)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "OK", "finding": finding, "findings_count": len(ledger["findings"])}


def cmd_data_gap(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_data_ledger(Path(args.state_dir))
    if not ledger["dataset"]:
        raise WorkbenchError("NO_DATASET", "Register the dataset first: data-register --path FILE --question ...")
    description = args.description.strip()
    if len(description) < 15:
        raise WorkbenchError("GAP_TOO_SHORT", "Describe what could not be computed and why (min 15 characters).")
    gid = f"G{len(ledger['gaps']) + 1}"
    gap = {"id": gid, "description": description, "reason": (args.reason or "").strip(),
           "created_at": utc_now_iso()}
    ledger["gaps"].append(gap)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "OK", "gap": gap, "gaps_count": len(ledger["gaps"])}


def _md_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def cmd_data_report(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_data_ledger(Path(args.state_dir))
    if not ledger["dataset"]:
        raise WorkbenchError("NO_DATASET", "Register the dataset first: data-register --path FILE --question ...")
    if not ledger["findings"]:
        raise WorkbenchError("NO_FINDINGS",
                             "An analysis report needs at least one logged finding: "
                             "data-finding --statement ... --method ... --result ...")
    answer = (args.answer or "").strip()
    if len(answer) < 20:
        raise WorkbenchError("ANSWER_TOO_SHORT",
                             "Answer the registered question in at least 20 characters, or the report "
                             "has no synthesis.")
    ledger_numbers: set = set()
    for f in ledger["findings"]:
        ledger_numbers.update(_numbers(f["statement"]))
        ledger_numbers.update(_numbers(f["result"]))
    unledgered = sorted(set(_numbers(answer)) - ledger_numbers)
    if unledgered and not args.allow_unverified_numbers:
        raise WorkbenchError("UNLEDGERED_NUMBERS",
                             f"Numbers in the answer that no finding supports: {', '.join(unledgered)}. "
                             "Log the finding that produces each number, or pass --allow-unverified-numbers "
                             "to publish them marked UNVERIFIED.",
                             {"unledgered": unledgered})
    drift = _dataset_drifted(ledger)
    ds = ledger["dataset"]
    lines: List[str] = [
        "# Data Analysis Report",
        "",
        f"**Question**: {ledger['question']}",
        f"**Dataset**: `{ds['path']}` ({ds['bytes']} bytes, SHA-256 `{ds['sha256'][:16]}...`)",
        f"**Findings**: {len(ledger['findings'])} | **Gaps**: {len(ledger['gaps'])}",
    ]
    if drift:
        lines += ["", "> **WARNING**: the dataset file no longer matches its registered hash; "
                  "the numbers below were computed on the earlier content."]
    if unledgered:
        lines += ["", f"> **WARNING**: {len(unledgered)} number(s) in the answer are not backed by a "
                  "logged finding and are marked UNVERIFIED."]
    lines += ["", "## Answer", "", answer, "", "## Findings", "",
              "| ID | Finding | Method (re-runnable) | Result |",
              "|---|---|---|---|"]
    for f in ledger["findings"]:
        lines.append(f"| {f['id']} | {_md_cell(f['statement'])} | `{_md_cell(f['method'])}` | {_md_cell(f['result'])} |")
    if ledger["gaps"]:
        lines += ["", "## Declared gaps", "", "| ID | What could not be computed | Reason |", "|---|---|---|"]
        for g in ledger["gaps"]:
            lines.append(f"| {g['id']} | {_md_cell(g['description'])} | {_md_cell(g['reason'] or '-')} |")
    lines.append("")
    out = Path(args.output) if args.output else path.parent / "ANALYSIS.md"
    if out.exists() and not args.force:
        raise WorkbenchError("FILE_EXISTS", f"{out} exists (use --force).")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    return {
        "status": "WARN" if (drift or unledgered) else "OK",
        "report": str(out),
        "findings_count": len(ledger["findings"]),
        "gaps_count": len(ledger["gaps"]),
        "dataset_drift": drift,
        "contains_unverified_numbers": bool(unledgered),
        "unverified_numbers": unledgered,
    }


# ------------------------------------------------------------ as-devil-advocate
# The adversarial second opinion: steelman the plan fairly, attack its
# load-bearing assumptions with severities, answer what can be answered,
# and let the unanswered attacks decide the verdict mechanically.
# BLOCK while a FATAL challenge stands — overconfidence has no exit hatch.


def _load_devil_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    ensure_state_dir(state_dir)
    path = state_dir / DEVIL_LEDGER_NAME
    if not path.exists():
        raise WorkbenchError(
            "NO_DEVIL_SESSION",
            "No devil's advocate session is open. Start one: devil-open --claim \"the plan in "
            "one sentence\" --steelman \"its best case, stated honestly\".",
        )
    return path, load_json(path, {})


def cmd_devil_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / DEVIL_LEDGER_NAME
    claim = args.claim.strip()
    steelman = args.steelman.strip()
    if len(claim) < 20:
        raise WorkbenchError("CLAIM_TOO_SHORT",
                             "State the claim under attack in at least 20 characters.")
    if len(steelman) < 30:
        raise WorkbenchError(
            "STEELMAN_TOO_SHORT",
            "State the plan's best case honestly in at least 30 characters — an attack on a "
            "strawman is worthless, and the steelman is what makes this challenge fair.",
        )
    if path.exists() and not args.force:
        raise WorkbenchError(
            "DEVIL_SESSION_EXISTS",
            f"{path} already holds an open session. Pass --force to start over (challenges "
            "and verdict are wiped).",
        )
    ledger = {
        "claim": claim,
        "steelman": steelman,
        "status": "OPEN",
        "challenges": [],
        "verdict": None,
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "claim": claim,
        "steelman": steelman,
        "next": "devil-challenge --assumption ... --attack ... --defeater ...",
    }


def cmd_devil_challenge(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_devil_ledger(Path(args.state_dir))
    assumption = args.assumption.strip()
    attack = args.attack.strip()
    defeater = args.defeater.strip()
    if len(assumption) < 10:
        raise WorkbenchError(
            "ASSUMPTION_TOO_SHORT",
            "Name the load-bearing assumption you are attacking in at least 10 characters.",
        )
    if len(attack) < 20:
        raise WorkbenchError(
            "ATTACK_TOO_SHORT",
            "An attack shorter than 20 characters is a quibble, not a challenge — say what "
            "specifically breaks and why.",
        )
    if len(defeater) < 10:
        raise WorkbenchError(
            "DEFEATER_TOO_SHORT",
            "Every attack must name its defeater: the observation or argument that would "
            "prove it wrong (min 10 characters). An attack with no possible defeater is "
            "dogma, not criticism.",
        )
    cid = f"C{len(ledger['challenges']) + 1}"
    challenge = {
        "id": cid,
        "assumption": assumption,
        "attack": attack,
        "category": args.category,
        "severity": args.severity,
        "defeater": defeater,
        "status": "OPEN",
        "rebuttal": None,
        "rebuttal_basis": None,
        "created_at": utc_now_iso(),
    }
    ledger["challenges"].append(challenge)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "challenge": challenge,
        "open_counts": _devil_open_counts(ledger),
        "answered_count": sum(1 for c in ledger["challenges"] if c["status"] == "ANSWERED"),
    }


def _devil_open_counts(ledger: Dict[str, Any]) -> Dict[str, int]:
    counts = {s: 0 for s in DEVIL_SEVERITIES}
    for c in ledger["challenges"]:
        if c.get("status") == "OPEN":
            counts[c.get("severity", "MINOR")] = counts.get(c.get("severity", "MINOR"), 0) + 1
    return counts


def cmd_devil_rebuttal(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_devil_ledger(Path(args.state_dir))
    rebuttal = args.rebuttal.strip()
    if len(rebuttal) < 20:
        raise WorkbenchError(
            "REBUTTAL_TOO_SHORT",
            "Answer the attack in at least 20 characters — a rebuttal must engage the "
            "argument, not wave it away.",
        )
    target = None
    for c in ledger["challenges"]:
        if c["id"] == args.id:
            target = c
            break
    if target is None:
        raise WorkbenchError(
            "UNKNOWN_CHALLENGE",
            f"No challenge with id {args.id}.",
            {"known": [c["id"] for c in ledger["challenges"]]},
        )
    if target["status"] == "ANSWERED":
        raise WorkbenchError(
            "CHALLENGE_ANSWERED",
            f"{args.id} is already answered by: {target.get('rebuttal', '')[:80]}",
        )
    target["status"] = "ANSWERED"
    target["rebuttal"] = rebuttal
    target["rebuttal_basis"] = (args.basis or "reasoning").strip()
    target["answered_at"] = utc_now_iso()
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "challenge": target,
        "open_counts": _devil_open_counts(ledger),
        "answered_count": sum(1 for c in ledger["challenges"] if c["status"] == "ANSWERED"),
    }


def cmd_devil_verdict(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_devil_ledger(Path(args.state_dir))
    if not ledger["challenges"]:
        raise WorkbenchError(
            "CHALLENGE_FIRST",
            "An unexamined plan gets no verdict — log at least one challenge first "
            "(devil-challenge), or this is approval theater.",
        )
    kill_criteria = [k.strip() for k in (args.kill_criterion or []) if k.strip()]
    if not kill_criteria:
        raise WorkbenchError(
            "KILL_CRITERIA_REQUIRED",
            "Committing to a plan requires at least one kill criterion: the observable, "
            "pre-committed signal that would falsify it later (--kill-criterion, repeatable).",
        )
    for k in kill_criteria:
        if len(k) < 10:
            raise WorkbenchError("KILL_CRITERION_TOO_SHORT",
                                 f"Kill criteria must be observable signals, not vibes: '{k}' "
                                 "is under 10 characters.")
    counts = _devil_open_counts(ledger)
    open_challenges = [c for c in ledger["challenges"] if c["status"] == "OPEN"]
    if counts["FATAL"] > 0:
        verdict = "BLOCK"
    elif counts["SERIOUS"] > 0:
        verdict = "PROCEED_WITH_GUARDS"
    else:
        verdict = "PROCEED"
    guards = [
        {"challenge": c["id"], "guard": c["assumption"], "watch": c["defeater"]}
        for c in open_challenges if c["severity"] == "SERIOUS"
    ]
    ledger["verdict"] = {
        "verdict": verdict,
        "open_counts": counts,
        "answered_count": sum(1 for c in ledger["challenges"] if c["status"] == "ANSWERED"),
        "guards": guards,
        "kill_criteria": kill_criteria,
        "decided_at": utc_now_iso(),
    }
    ledger["status"] = "DECIDED"
    ledger["updated_at"] = utc_now_iso()

    out = Path(args.output) if args.output else path.parent / "CHALLENGE.md"
    if out.exists() and not args.force:
        raise WorkbenchError("FILE_EXISTS", f"{out} exists (use --force).")
    lines: List[str] = [
        "# Devil's Advocate Verdict",
        "",
        f"**Claim under attack**: {ledger['claim']}",
        "",
    ]
    if ledger.get("archetype"):
        arch = DEVIL_ARCHETYPES.get(ledger["archetype"], {})
        lines += [f"**Plan archetype**: {ledger['archetype']}"
                  + (f" — {arch.get('label', '')}" if arch else ""), ""]
    lines += [
        "## The steelman (the plan's best case, stated honestly)",
        "",
        ledger["steelman"],
        "",
    ]
    premortem = ledger.get("premortem")
    if premortem:
        lines += ["## Premortem (it is 12 months later and the plan failed)", "",
                  premortem["failure_story"], "", "Named causes:", ""]
        for c in premortem["causes"]:
            lines.append(f"- {c}")
        lines.append("")
    outside = ledger.get("outside_view")
    if outside:
        lines += ["## Outside view (the reference class, before the plan's own story)", "",
                  f"Reference class: {outside['reference_class']} — "
                  f"~{outside['base_rate']}% of them succeed.", "",
                  f"Inside-view adjustment: {outside['adjustment']}", ""]
    consequences = ledger.get("consequences") or []
    if consequences:
        lines += ["## Second-order effects (and then what?)", ""]
        for i, cq in enumerate(consequences, 1):
            chain = f"L1 {cq['l1']} -> L2 {cq['l2']}"
            if cq.get("l3"):
                chain += f" -> L3 {cq['l3']}"
            lines.append(f"{i}. {chain}")
        lines.append("")
    biases = ledger.get("biases") or []
    if biases:
        lines += ["## Cognitive bias audit", "",
                  "| ID | Bias | Severity | Evidence in plan | Debiasing test |",
                  "|---|---|---|---|---|"]
        for b in biases:
            lines.append(
                f"| {b['id']} | {b['bias']} | {b['severity']} "
                f"| {_md_cell(b['evidence'])} | {_md_cell(b['debias_test'])} |"
            )
        lines.append("")
    counter_theses = ledger.get("counter_theses") or []
    if counter_theses:
        lines += ["## Red-team rival counter-thesis", ""]
        for ct in counter_theses:
            lines += [
                f"### {ct['id']}: {ct['rival_strategy']}",
                "",
                f"- **Rival advantage**: {ct['advantage']}",
                f"- **Vulnerability exposed**: {ct['vulnerability_exposed']}",
                "",
            ]
    protocols_used = {
        "premortem": bool(premortem),
        "outside_view": bool(outside),
        "second_order": bool(consequences),
        "bias_audit": bool(biases),
        "counter_thesis": bool(counter_theses),
    }
    lines += [f"## Verdict: {verdict}", ""]
    if verdict == "BLOCK":
        lines.append(f"BLOCKED — {counts['FATAL']} FATAL challenge(s) stand unanswered. "
                     "Answer them or change the plan; do not proceed and do not soften them.")
    elif verdict == "PROCEED_WITH_GUARDS":
        lines.append(f"Proceed, but under guard — {counts['SERIOUS']} SERIOUS challenge(s) "
                     "remain open. Watch the guard signals below; the first one that fires "
                     "stops the plan.")
    else:
        lines.append("Proceed — every challenge stands answered. The kill criteria below "
                     "remain armed regardless.")
    lines += ["", "## Challenges", "",
              "| ID | Assumption attacked | Attack | Category | Severity | Status |",
              "|---|---|---|---|---|---|"]
    for c in ledger["challenges"]:
        lines.append(
            f"| {c['id']} | {_md_cell(c['assumption'])} | {_md_cell(c['attack'])} "
            f"| {c['category']} | {c['severity']} | {c['status']} |"
        )
    answered = [c for c in ledger["challenges"] if c["status"] == "ANSWERED"]
    if answered:
        lines += ["", "## Answered challenges", ""]
        for c in answered:
            lines += [f"### {c['id']} — answered on the basis of {c.get('rebuttal_basis') or 'reasoning'}",
                      "",
                      f"> Attack: {c['attack']}", "",
                      f"Rebuttal: {c['rebuttal']}", "",
                      f"(Defeater on record: {c['defeater']})", ""]
    if guards:
        lines += ["## Guards (open SERIOUS challenges)", "",
                  "| Challenge | Guard: assumption to watch | Signal: what defeats the attack |",
                  "|---|---|---|"]
        for g in guards:
            lines.append(f"| {g['challenge']} | {_md_cell(g['guard'])} | {_md_cell(g['watch'])} |")
    lines += ["", "## Kill criteria (pre-committed, observable)", ""]
    for i, k in enumerate(kill_criteria, 1):
        lines.append(f"{i}. {k}")
    lines.append("")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    save_json(path, ledger)
    status = {"BLOCK": "FAIL", "PROCEED_WITH_GUARDS": "WARN", "PROCEED": "PASS"}[verdict]
    result = {
        "status": status,
        "verdict": verdict,
        "report": str(out),
        "open_counts": counts,
        "answered_count": ledger["verdict"]["answered_count"],
        "guards": guards,
        "kill_criteria": kill_criteria,
        "protocols_used": protocols_used,
    }
    if not premortem:
        # Not a gate (the v3.3 contract stands), but the record shows the
        # cheapest high-value protocol was skipped.
        result["premortem_missing"] = True
        result["premortem_note"] = ("No premortem on record — the failure story was never "
                                    "written. Next session, run devil-premortem before the "
                                    "challenges.")
    serious_biases = [b for b in biases if b.get("severity") == "SERIOUS"]
    if serious_biases:
        result["serious_biases"] = [
            {"id": b["id"], "bias": b["bias"], "debias_test": b["debias_test"]}
            for b in serious_biases
        ]
    return result


def cmd_devil_bias(args: argparse.Namespace) -> Dict[str, Any]:
    """Evidence-backed cognitive bias audit on the open devil-advocate session.
    Refuses generic accusations: every bias must cite concrete evidence from
    the plan and a debiasing test that checks whether it is active."""
    path, ledger = _load_devil_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("DEVIL_SESSION_CLOSED",
                             "This session already has a verdict. Re-open with devil-open --force.")
    bias = args.bias
    if bias not in DEVIL_BIASES:
        raise WorkbenchError("UNKNOWN_BIAS", f"Unknown cognitive bias '{bias}'.",
                             {"known": list(DEVIL_BIASES)})
    evidence = args.evidence.strip()
    debias_test = args.debias_test.strip()
    if len(evidence) < 20:
        raise WorkbenchError("BIAS_EVIDENCE_TOO_SHORT",
                             "Cite concrete evidence of this bias in the plan (min 20 chars) — "
                             "generic accusations without textual/behavioral evidence are refused.")
    if len(debias_test) < 15:
        raise WorkbenchError("DEBIAS_TEST_TOO_SHORT",
                             "Provide a concrete debiasing test (min 15 chars) that would confirm "
                             "or clear this bias.")
    biases = ledger.setdefault("biases", [])
    entry = {
        "id": f"B{len(biases) + 1}",
        "bias": bias,
        "severity": args.severity,
        "evidence": evidence,
        "debias_test": debias_test,
        "recorded_at": utc_now_iso(),
    }
    biases.append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "bias_entry": entry,
        "bias_count": len(biases),
        "next": "Run devil-counter to test a rival strategy, or convert serious biases into devil-challenge.",
    }


def cmd_devil_counter(args: argparse.Namespace) -> Dict[str, Any]:
    """Red-Team Rival Counter-Thesis: articulate how a smart competitor or a
    simpler alternative approach could beat this plan with less effort."""
    path, ledger = _load_devil_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("DEVIL_SESSION_CLOSED",
                             "This session already has a verdict. Re-open with devil-open --force.")
    rival = args.rival_strategy.strip()
    advantage = args.advantage.strip()
    vuln = args.vulnerability_exposed.strip()
    if len(rival) < 20:
        raise WorkbenchError("RIVAL_TOO_SHORT",
                             "Describe the rival strategy in at least 20 characters.")
    if len(advantage) < 15:
        raise WorkbenchError("ADVANTAGE_TOO_SHORT",
                             "Explain the rival's structural advantage in at least 15 characters.")
    if len(vuln) < 15:
        raise WorkbenchError("VULNERABILITY_TOO_SHORT",
                             "Name the vulnerability exposed in your plan (min 15 characters).")
    counters = ledger.setdefault("counter_theses", [])
    entry = {
        "id": f"RT{len(counters) + 1}",
        "rival_strategy": rival,
        "advantage": advantage,
        "vulnerability_exposed": vuln,
        "recorded_at": utc_now_iso(),
    }
    counters.append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "counter_thesis": entry,
        "counter_count": len(counters),
        "next": "Turn the exposed vulnerability into a devil-challenge or answer it before devil-verdict.",
    }


def cmd_devil_plan(args: argparse.Namespace) -> Dict[str, Any]:
    """The archetype attack plan: which assumptions to attack first for this kind
    of plan, which premortem questions prime real divergence, the reference class
    the outside view should reach for, and archetype-appropriate kill signals.
    Works without an open session (pure reference); records the archetype on an
    open session so the verdict can show which plan was attacked."""
    archetype = DEVIL_ARCHETYPES.get(args.archetype)
    if archetype is None:
        raise WorkbenchError("UNKNOWN_ARCHETYPE",
                             f"Unknown archetype '{args.archetype}'.",
                             {"known": sorted(DEVIL_ARCHETYPES)})
    result: Dict[str, Any] = {
        "status": "OK",
        "archetype": args.archetype,
        "label": archetype["label"],
        "attack_order": archetype["attack_order"],
        "premortem_prompts": archetype["premortem_prompts"],
        "base_rate_hint": archetype["base_rate_hint"],
        "kill_signal_candidates": archetype["kill_signals"],
        "workflow": [
            "devil-open --claim ... --steelman ...  (fair hearing first)",
            "devil-premortem --failure-story ... --cause ...  (it failed — write the story)",
            "devil-outside --reference-class ... --base-rate N  (what happens to most who try)",
            "devil-challenge ...  (attack in the order above; every attack names its defeater)",
            "devil-consequence --l1 ... --l2 ...  (and then what? for the top risks)",
            "devil-rebuttal --id Cn ...  (answer what can be answered)",
            "devil-verdict --kill-criterion ...  (the gate decides, not the mood)",
        ],
    }
    path = Path(args.state_dir) / DEVIL_LEDGER_NAME
    if path.exists():
        _, ledger = _load_devil_ledger(Path(args.state_dir))
        if ledger.get("status") == "OPEN":
            ledger["archetype"] = args.archetype
            ledger["updated_at"] = utc_now_iso()
            save_json(path, ledger)
            result["recorded_on_session"] = True
    return result


def cmd_devil_premortem(args: argparse.Namespace) -> Dict[str, Any]:
    """The premortem (Klein): it is 12 months later and the plan has failed —
    write the story. Run BEFORE the challenges: asking 'why did it fail' primes
    genuinely divergent thinking in a way 'what might go wrong' never does,
    because failure is already assumed and defending the plan is pointless."""
    path, ledger = _load_devil_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("SESSION_DECIDED",
                             "The session already has a verdict. Open a new session (devil-open "
                             "--force) before running another premortem.")
    if ledger.get("premortem"):
        raise WorkbenchError(
            "PREMORTEM_EXISTS",
            "This session already has a premortem. One per session — a second story is a "
            "rewrite of the first, not fresh divergence.",
        )
    story = args.failure_story.strip()
    if len(story) < 40:
        raise WorkbenchError(
            "FAILURE_STORY_TOO_SHORT",
            "Write the actual failure story in at least 40 characters — concrete, past tense, "
            "no hedging ('unforeseen difficulties' is not a cause, it is a placeholder).",
        )
    causes = [c.strip() for c in (args.cause or []) if c.strip()]
    if not causes:
        raise WorkbenchError(
            "CAUSES_REQUIRED",
            "A premortem story needs at least one named cause (--cause, repeatable) — specific "
            "enough that someone could go check whether it is already forming.",
        )
    for c in causes:
        if len(c) < 10:
            raise WorkbenchError("CAUSE_TOO_SHORT",
                                 f"Each cause must be at least 10 characters: '{c}' is not a cause.")
    ledger["premortem"] = {
        "failure_story": story,
        "causes": causes,
        "recorded_at": utc_now_iso(),
    }
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    suggestions = [
        f'devil-challenge --assumption "{c[:60]}..." --attack "the premortem cause: {c[:60]}..." '
        f'--category unfounded-assumption --severity SERIOUS --defeater "..."'
        for c in causes
    ]
    return {
        "status": "OK",
        "premortem": ledger["premortem"],
        "cause_count": len(causes),
        "next": "Turn each cause into a challenge (or answer it), then devil-outside. "
                "Suggested commands:",
        "suggested_challenges": suggestions,
    }


def cmd_devil_outside(args: argparse.Namespace) -> Dict[str, Any]:
    """The outside view (Kahneman): before trusting the plan's own story, find
    the reference class — everyone who has tried something like this — and its
    base rate. The inside view is where optimism lives; the base rate is where
    the truth usually is. A bad base rate with no adjustment is recorded as a
    SERIOUS challenge automatically: optimism bias must be argued, not assumed."""
    path, ledger = _load_devil_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("SESSION_DECIDED",
                             "The session already has a verdict. Open a new session (devil-open "
                             "--force) before recording another outside view.")
    reference_class = args.reference_class.strip()
    if len(reference_class) < 10:
        raise WorkbenchError(
            "REFERENCE_CLASS_TOO_SHORT",
            "Name the reference class in at least 10 characters — 'comparable tool adoptions of "
            "this kind', not 'everyone'.",
        )
    base_rate = args.base_rate
    if not 0 <= base_rate <= 100:
        raise WorkbenchError("BASE_RATE_RANGE", "Base rate is a percentage: 0-100.")
    adjustment = (args.adjustment or "none").strip()
    if base_rate <= 50 and adjustment.lower() in ("none", "", "-"):
        # Mechanical optimism-bias flag: the reference class says most fail, and
        # nobody argued why this case differs. That is a SERIOUS open challenge.
        cid = f"C{len(ledger['challenges']) + 1}"
        challenge = {
            "id": cid,
            "assumption": "this case beats the reference class",
            "attack": f"The outside view says only ~{base_rate}% of {reference_class} succeed, "
                      "and no adjustment was argued for why this attempt differs. The plan "
                      "proceeds on optimism, not evidence.",
            "category": "unfounded-assumption",
            "severity": "SERIOUS",
            "defeater": "a concrete, checkable reason this attempt differs from the class "
                        "(not 'we will try harder')",
            "status": "OPEN",
            "rebuttal": None,
            "rebuttal_basis": None,
            "auto": "outside-view",
            "created_at": utc_now_iso(),
        }
        ledger["challenges"].append(challenge)
    ledger["outside_view"] = {
        "reference_class": reference_class,
        "base_rate": base_rate,
        "adjustment": adjustment,
        "recorded_at": utc_now_iso(),
    }
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    result: Dict[str, Any] = {
        "status": "OK",
        "outside_view": ledger["outside_view"],
        "open_counts": _devil_open_counts(ledger),
        "optimism_bias_flagged": bool(
            base_rate <= 50 and adjustment.lower() in ("none", "", "-")),
    }
    if result["optimism_bias_flagged"]:
        result["note"] = ("Bad base rate + no adjustment → an auto SERIOUS challenge is now open: "
                          "the plan must beat the reference class, and that is now an assumption "
                          "under attack. Rebut it with the concrete reason this case differs, or "
                          "change the plan.")
    return result


def cmd_devil_consequence(args: argparse.Namespace) -> Dict[str, Any]:
    """Second-order effects: 'and then what?'. First-order thinking stops at the
    plan's intended effect; the interesting failures live one and two levels
    later — what the effect causes, and what that causes. Three levels, each a
    full sentence, forced before the verdict so 'we did not see it coming' is
    on record as a choice."""
    path, ledger = _load_devil_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("SESSION_DECIDED",
                             "The session already has a verdict. Open a new session (devil-open "
                             "--force) before mapping more consequences.")
    l1 = args.l1.strip()
    l2 = args.l2.strip()
    l3 = (args.l3 or "").strip()
    if len(l1) < 15 or len(l2) < 15:
        raise WorkbenchError(
            "LEVELS_TOO_SHORT",
            "Each consequence level is a full sentence (min 15 chars): what happens (L1), what "
            "that causes (L2), what that causes (L3). 'Chaos' is not a consequence.",
        )
    if l3 and len(l3) < 15:
        raise WorkbenchError("L3_TOO_SHORT",
                             "L3 is optional, but if present it is a full sentence (min 15 chars).")
    entry = {
        "l1": l1,
        "l2": l2,
        "l3": l3 or None,
        "recorded_at": utc_now_iso(),
    }
    ledger.setdefault("consequences", []).append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "consequence": entry,
        "consequence_count": len(ledger["consequences"]),
        "next": "Map the top risks this deep, then challenge any level with no owner: "
                "devil-challenge --category second-order-effect ...",
    }


# ------------------------------------------------------- as-decision-journal
# The feedback loop: log decisions with falsifiable predictions and
# confidences, resolve them against reality, and read the calibration
# report. Advice that is never scored is advice that cannot improve.

def _load_journal(state_dir: Path, required: bool = True) -> Tuple[Path, Dict[str, Any]]:
    ensure_state_dir(state_dir)
    path = state_dir / JOURNAL_LEDGER_NAME
    if required and not path.exists():
        raise WorkbenchError(
            "NO_JOURNAL",
            "No decision journal exists yet. Start one: journal-log --decision ... "
            "--prediction ... --confidence N --review-by YYYY-MM-DD.",
        )
    return path, (load_json(path, {"entries": []}) if path.exists() else {"entries": []})


def cmd_journal_log(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path, journal = _load_journal(state_dir, required=False)
    decision = args.decision.strip()
    prediction = args.prediction.strip()
    if len(decision) < 15:
        raise WorkbenchError(
            "DECISION_TOO_SHORT",
            "Name the decision in at least 15 characters — what was chosen, not that a choice happened.",
        )
    if len(prediction) < 15:
        raise WorkbenchError(
            "PREDICTION_TOO_SHORT",
            "State the falsifiable prediction in at least 15 characters — something reality can "
            "later grade, not an aspiration ('it will go well' cannot be graded).",
        )
    if not 0 <= args.confidence <= 100:
        raise WorkbenchError("CONFIDENCE_RANGE", "Confidence is a percentage: 0-100.")
    try:
        review_by = dt.date.fromisoformat(args.review_by.strip())
    except ValueError:
        raise WorkbenchError("BAD_DATE", "Review date must be YYYY-MM-DD.")
    entry = {
        "id": f"J{len(journal['entries']) + 1}",
        "decision": decision,
        "prediction": prediction,
        "confidence": args.confidence,
        "review_by": args.review_by.strip(),
        "mind_changer": (args.mind_changer or "").strip() or None,
        "context": (args.context or "").strip() or None,
        "status": "OPEN",
        "outcome": None,
        "lesson": None,
        "logged_at": utc_now_iso(),
        "resolved_at": None,
    }
    journal["entries"].append(entry)
    journal["updated_at"] = utc_now_iso()
    save_json(path, journal)
    return {
        "status": "OK",
        "entry": entry,
        "open_count": sum(1 for e in journal["entries"] if e["status"] == "OPEN"),
        "next": ("When the review date arrives (or reality answers first): "
                 f"journal-resolve --id {entry['id']} --outcome HIT|MISS|PARTIAL --lesson '...'"),
    }


def cmd_journal_resolve(args: argparse.Namespace) -> Dict[str, Any]:
    path, journal = _load_journal(Path(args.state_dir))
    target = None
    for e in journal["entries"]:
        if e["id"] == args.id:
            target = e
            break
    if target is None:
        raise WorkbenchError("UNKNOWN_ENTRY",
                             f"No journal entry with id {args.id}.",
                             {"known": [e["id"] for e in journal["entries"]]})
    if target["status"] == "RESOLVED":
        raise WorkbenchError(
            "ENTRY_RESOLVED",
            f"{args.id} is already resolved as {target['outcome']}: {target['lesson'][:80]}",
        )
    lesson = args.lesson.strip()
    if len(lesson) < 15:
        raise WorkbenchError(
            "LESSON_TOO_SHORT",
            "Write the lesson in at least 15 characters — what you would do differently, not "
            "what happened (the outcome field already records that).",
        )
    target["status"] = "RESOLVED"
    target["outcome"] = args.outcome
    target["lesson"] = lesson
    target["resolved_at"] = utc_now_iso()
    journal["updated_at"] = utc_now_iso()
    save_json(path, journal)
    return {
        "status": "OK",
        "entry": target,
        "open_count": sum(1 for e in journal["entries"] if e["status"] == "OPEN"),
    }


def cmd_journal_report(args: argparse.Namespace) -> Dict[str, Any]:
    path, journal = _load_journal(Path(args.state_dir), required=False)
    entries = journal["entries"]
    if not entries:
        raise WorkbenchError(
            "EMPTY_JOURNAL",
            "The journal has no entries. Log one: journal-log --decision ... --prediction ... "
            "--confidence N --review-by YYYY-MM-DD.",
        )
    resolved = [e for e in entries if e["status"] == "RESOLVED"]
    today = dt.date.today().isoformat()
    overdue = [e for e in entries
               if e["status"] == "OPEN" and e["review_by"] < today]

    def band_of(conf: int) -> Optional[Tuple[int, int]]:
        for band in JOURNAL_BANDS:
            if band[0] <= conf <= band[1]:
                return band
        return None

    bands: List[Dict[str, Any]] = []
    for lo, hi in JOURNAL_BANDS:
        members = [e for e in resolved if lo <= e["confidence"] <= hi]
        if not members:
            continue
        score = sum(1.0 if e["outcome"] == "HIT" else 0.5 if e["outcome"] == "PARTIAL" else 0.0
                    for e in members)
        hit_rate = round(score / len(members) * 100)
        avg_conf = round(sum(e["confidence"] for e in members) / len(members))
        bands.append({
            "band": f"{lo}-{hi}%",
            "resolved": len(members),
            "avg_confidence": avg_conf,
            "hit_rate": hit_rate,
            "gap": avg_conf - hit_rate,
            "overconfident": avg_conf - hit_rate > 15,
        })
    overall: Optional[Dict[str, Any]] = None
    overconfidence_flag = False
    if resolved:
        score = sum(1.0 if e["outcome"] == "HIT" else 0.5 if e["outcome"] == "PARTIAL" else 0.0
                    for e in resolved)
        hit_rate = round(score / len(resolved) * 100)
        avg_conf = round(sum(e["confidence"] for e in resolved) / len(resolved))
        overconfidence_flag = avg_conf - hit_rate > 15
        overall = {
            "resolved": len(resolved),
            "open": len(entries) - len(resolved),
            "avg_confidence": avg_conf,
            "hit_rate": hit_rate,
            "gap": avg_conf - hit_rate,
            "overconfident": overconfidence_flag,
        }
    return {
        "status": "OK",
        "entries_total": len(entries),
        "resolved": len(resolved),
        "open": len(entries) - len(resolved),
        "overdue": [{"id": e["id"], "decision": e["decision"], "review_by": e["review_by"]}
                    for e in overdue],
        "overdue_count": len(overdue),
        "bands": bands,
        "overall": overall,
        "verdict_note": (
            "Overconfident: when you say 85%+, be right 85 times out of 100. Widen your "
            "confidence spread or sharpen your predictions — the next decision is priced "
            "off these numbers."
        ) if overconfidence_flag else
        ("Calibration is honest within 15 points. Keep resolving on evidence, not on hope." if resolved
         else "No resolved entries yet — the calibration math starts after the first resolution."),
    }


# ---------------------------------------------------- as-get-more-perspective
# The virtual advisory panel. Five default seats — operator, skeptic,
# visionary, customer-advocate, finance — each speaking independently
# through its own lens with role-mandated fields. Evidence comes first
# for the seats that cannot run on vibes (skeptic, finance). The
# synthesis is mechanical and forbidden from manufacturing agreement:
# splits stay splits, dissents stay on the record, and a finance
# dissent is never buried under a majority.

PANEL_LEDGER_NAME = "panel_ledger.json"
PANEL_REPORT_NAME = "PANEL.md"

PANEL_STANCES = ("support", "oppose", "conditional")
PANEL_EVIDENCE_VIA = ("tinyfish-search", "tinyfish-fetch", "firecrawl-search", "firecrawl-scrape",
                      "fetch-url", "conversation", "local-file")
PANEL_EVIDENCE_URL_REQUIRED = ("tinyfish-search", "tinyfish-fetch", "firecrawl-search", "firecrawl-scrape", "fetch-url")

PANEL_PRESETS: Dict[str, List[str]] = {
    "board": ["operator", "skeptic", "visionary", "customer-advocate", "finance"],
    "strategy": ["competitor", "regulator", "operator", "customer-advocate", "skeptic"],
    "idea": ["first-principles", "contrarian", "end-user", "builder", "timing"],
    "temporal": ["horizon-30d", "horizon-1y", "horizon-5y", "historian", "skeptic"],
    "hats": ["facts-white", "risks-black", "upside-yellow", "creative-green", "process-blue"],
    "agency": ["client-cmo", "creative-director", "brand-strategist", "executive-producer", "consumer-voice"],
    "pitch": ["procurement-skeptic", "cmo-buyer", "rival-agency", "finance", "creative-director"],
}

PANEL_ROLE_LENS = {
    "operator": "execution and delivery — can this ship with the people, time and tooling that exist",
    "skeptic": "risk and failure modes — what breaks first, and which signal says so early",
    "visionary": "opportunity and upside — what this makes possible that nothing else on the table does",
    "customer-advocate": "user impact — whose life changes, in which direction, by how much",
    "finance": "the numbers — cost, revenue, payback; arithmetic needs an anchor",
    # Strategy preset seats
    "competitor": "smart rival response — how a ruthless awake competitor counters or undercuts this",
    "regulator": "policy, legal, compliance and platform-rule friction — what gets blocked or fined",
    # Idea preset seats
    "first-principles": "fundamental physics/economics — strip away convention; what must be true at bedrock",
    "contrarian": "inversion and consensus flaws — what everyone assumes here that could be inverted",
    "end-user": "day-in-the-life reality — why a real user switches from their current messy habit",
    "builder": "minimal viable execution — what can be prototyped and tested in days, not quarters",
    "timing": "market and tech timing — why now, what changed recently, and what makes it too early or late",
    # Temporal preset seats
    "horizon-30d": "next 30 days — immediate friction, cash burn, morale and quick feedback signals",
    "horizon-1y": "12-month horizon — maintenance burden, team turnover, scaling seams and competitive reply",
    "horizon-5y": "5-year compounding — lock-in, platform shifts, strategic optionality and path dependence",
    "historian": "outside-view precedents — what happened the last five times others tried this exact move",
    # Six Thinking Hats (five-seat panel)
    "facts-white": "objective facts and data gaps — what is verified vs missing, zero opinion",
    "risks-black": "caution and structural vulnerabilities — why this could fail or backfire",
    "upside-yellow": "value and best-case leverage — concrete gains if execution goes well",
    "creative-green": "lateral alternatives — third options and hybrid designs nobody proposed yet",
    "process-blue": "meta-process and framing — are we even answering the right question in the right order",
    # Karbonat agency & pitch preset seats
    "client-cmo": "client CMO commercial lens — business KPIs, category share, board defensibility, retail/media reality",
    "creative-director": "creative craft & originality — does the platform idea stop thumbs, pass the logo-swap test, and stretch across channels",
    "brand-strategist": "human insight & positioning — is the consumer tension sharp, differentiated and true to brand equity",
    "executive-producer": "production feasibility & AI/hybrid craft — shoot vs hybrid AI-CGI vs full-AI cost, schedule, and visual realism bar",
    "consumer-voice": "real Turkish/global audience gut reaction — zero marketing jargon; would a real person care, share or skip",
    "procurement-skeptic": "client procurement & fee scrutiny — rate card defense, scope boundaries, pitch ROI and commercial terms",
    "cmo-buyer": "pitch decision-maker lens — why trust THIS agency's Marka Takımı for a 12-month partnership over four rivals",
    "rival-agency": "competing pitch agency lens — what predictable territory rivals will show so Karbonat can own the white space",
}

# Role-mandated voice fields: flag -> (what it demands, min length)
PANEL_ROLE_FIELDS: Dict[str, Dict[str, Tuple[str, int]]] = {
    "operator": {"path": ("the first concrete execution step, with an owner in mind", 20)},
    "skeptic": {
        "risk": ("the named risk, specific enough that someone could check it", 20),
        "trigger": ("the early-warning signal that the risk is materializing", 20),
    },
    "visionary": {"opportunity": ("the concrete upside this creates, not a mood", 20)},
    "customer-advocate": {"impact": ("whose life changes and how — a segment, not 'users'", 20)},
    "finance": {"number": ("the numeric anchor this stance rests on (must contain a digit)", 15)},
    "competitor": {"countermove": ("the concrete counter-move a smart rival would execute", 20)},
    "regulator": {"risk": ("the compliance, legal or platform rule friction point", 20)},
    "first-principles": {"axiom": ("the fundamental constraint or truth this rests on", 20)},
    "contrarian": {"risk": ("the hidden consensus flaw this seat challenges", 20)},
    "end-user": {"impact": ("the concrete switching behavior of a named user segment", 20)},
    "builder": {"path": ("the smallest concrete prototype or build step", 20)},
    "timing": {"trigger": ("the concrete market or tech shift that determines timing", 20)},
    "horizon-30d": {"horizon_shift": ("what concretely happens or breaks in the first 30 days", 20)},
    "horizon-1y": {"horizon_shift": ("what concretely compounds or breaks at the 12-month mark", 20)},
    "horizon-5y": {"horizon_shift": ("what structural path-dependence emerges over 5 years", 20)},
}

PANEL_EVIDENCE_MANDATORY_ROLES = ("skeptic", "finance")
PANEL_BLINDSPOT_CATEGORIES = (
    "missing-stakeholder",
    "shared-assumption",
    "missing-horizon",
    "incentive-gap",
)

_PANEL_TR_MAP = str.maketrans("çÇğĞıİöÖşŞüÜâÂîÎûÛ", "cCgGiIoOsSuUaAiIuU")


def _load_panel_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    ensure_state_dir(state_dir)
    path = state_dir / PANEL_LEDGER_NAME
    if not path.exists():
        raise WorkbenchError(
            "PANEL_NO_SESSION",
            "No advisory panel is convened. Start one: panel-open --question \"...\" "
            "--context \"...\" (default: the five-seat board; --roles to reshape it).",
        )
    return path, load_json(path, {})


def _panel_role_norm(name: str) -> str:
    slug = re.sub(r"[^a-z0-9-]+", "-", name.strip().lower().translate(_PANEL_TR_MAP)).strip("-")
    return slug


def _panel_tokens(text: str) -> set:
    return {w for w in re.findall(r"[a-zçğıöşüâîû0-9]+", text.lower()) if len(w) > 3}


def _voice_overlap(a: str, b: str) -> float:
    """Jaccard overlap of the meaningful tokens of two opinions — the
    independence check. Two seats reading the same speech is theater."""
    ta, tb = _panel_tokens(a), _panel_tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def cmd_panel_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / PANEL_LEDGER_NAME
    question = args.question.strip()
    context = args.context.strip()
    if len(question) < 20:
        raise WorkbenchError("QUESTION_TOO_SHORT",
                             "State the question for the panel in at least 20 characters — "
                             "a panel convened on a vague question returns five vague answers.")
    if len(context) < 20:
        raise WorkbenchError("CONTEXT_TOO_SHORT",
                             "Give the panel its context in at least 20 characters — the options "
                             "on the table, the constraints, what is already decided.")
    if path.exists() and not args.force:
        raise WorkbenchError("PANEL_SESSION_EXISTS",
                             f"{path} already holds a convened panel. Pass --force to reconvene "
                             "(opinions, evidence and cross-examinations are wiped).")
    preset = getattr(args, "preset", None)
    if args.roles is not None:
        raw = [r for r in (role.strip() for role in args.roles.split(",")) if r]
    elif preset:
        if preset not in PANEL_PRESETS:
            raise WorkbenchError("UNKNOWN_PRESET", f"Unknown panel preset '{preset}'.",
                                 {"known": sorted(PANEL_PRESETS)})
        raw = list(PANEL_PRESETS[preset])
    else:
        raw = list(PANEL_PRESETS["board"])
    if len(raw) < 2:
        raise WorkbenchError("PANEL_TOO_SMALL",
                             "A panel needs at least two seats — below that it is a monologue.")
    custom_lenses: Dict[str, str] = {}
    for item in (getattr(args, "lens", None) or []):
        if ":" not in item:
            raise WorkbenchError("BAD_LENS_FORMAT",
                                 f"Use --lens 'role:lens description' (got '{item}').")
        rname, desc = item.split(":", 1)
        slug = _panel_role_norm(rname)
        desc = desc.strip()
        if not slug or len(desc) < 10:
            raise WorkbenchError("BAD_LENS_FORMAT",
                                 f"Lens for '{rname}' needs a valid role name and at least 10 chars.")
        custom_lenses[slug] = desc
    roles: List[Dict[str, Any]] = []
    seen = set()
    for r in raw:
        slug = _panel_role_norm(r)
        if not slug:
            continue
        if slug in seen:
            raise WorkbenchError("DUPLICATE_ROLE",
                                 f"Seat '{slug}' appears twice in the roster — one seat, one voice.")
        seen.add(slug)
        known = slug in PANEL_ROLE_LENS
        lens = custom_lenses.get(slug) or (
            PANEL_ROLE_LENS[slug] if known else
            f"custom seat — '{r.strip()}' as the convenor named it; keep its lens consistent"
        )
        roles.append({
            "name": slug,
            "lens": lens,
            "custom": not known,
        })
    if not roles:
        raise WorkbenchError("PANEL_TOO_SMALL", "No usable seat names in --roles.")
    ledger = {
        "question": question,
        "context": context,
        "preset": preset or ("custom" if args.roles is not None else "board"),
        "roles": roles,
        "voices": [],
        "revisions": [],
        "blindspots": [],
        "evidence": [],
        "cross_examinations": [],
        "status": "OPEN",
        "verdict": None,
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "question": question,
        "preset": ledger["preset"],
        "panel": [{"seat": r["name"], "lens": r["lens"]} for r in roles],
        "seat_count": len(roles),
        "next": "Gather evidence before the skeptic and finance seats speak "
                "(panel-evidence), then panel-voice --role ... for every seat.",
    }


def cmd_panel_evidence(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_panel_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("PANEL_CLOSED",
                             "This panel already has a synthesis. Reconvene (panel-open --force) "
                             "to table new evidence.")
    quote = args.quote.strip()
    if len(quote) < 20:
        raise WorkbenchError("QUOTE_TOO_SHORT",
                             "Quote the observation in at least 20 characters — verbatim, not "
                             "paraphrased; the panel argues about what was actually seen.")
    source_url = (args.source_url or "").strip()
    via = args.via
    if via in PANEL_EVIDENCE_URL_REQUIRED and not source_url:
        raise WorkbenchError("SOURCE_URL_REQUIRED",
                             f"Evidence gathered via '{via}' must name the URL it came from.")
    if source_url:
        parsed = urllib.parse.urlparse(source_url if "://" in source_url else f"https://{source_url}")
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise WorkbenchError("BAD_SOURCE_URL",
                                 f"'{source_url}' is not an http(s) URL evidence can be checked at.")
    existing = {e["label"] for e in ledger["evidence"]}
    label = (args.label or "").strip() or f"EV{len(ledger['evidence']) + 1}"
    if label in existing:
        raise WorkbenchError("EVIDENCE_LABEL_EXISTS",
                             f"Evidence label '{label}' is already on the table.")
    entry = {
        "label": label,
        "quote": quote,
        "source_url": source_url or None,
        "via": via,
        "note": (args.note or "").strip() or None,
        "recorded_at": utc_now_iso(),
    }
    ledger["evidence"].append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "evidence": entry,
        "evidence_count": len(ledger["evidence"]),
        "next": "panel-voice --role ... --evidence " + label,
    }


def cmd_panel_voice(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_panel_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("PANEL_CLOSED",
                             "This panel already has a synthesis. Reconvene (panel-open --force) "
                             "before seating new opinions.")
    role = _panel_role_norm(args.role)
    roster = {r["name"]: r for r in ledger["roles"]}
    if role not in roster:
        raise WorkbenchError("PANEL_NO_SUCH_ROLE",
                             f"There is no '{role}' seat at this panel. Seats convened: "
                             f"{', '.join(roster)}.", {"seats": sorted(roster)})
    prior = next((v for v in ledger["voices"] if v["role"] == role), None)
    if prior and not args.force:
        raise WorkbenchError("ROLE_ALREADY_SPOKE",
                             f"The '{role}' seat has already spoken. Pass --force to replace its "
                             "opinion (a seat speaks once; revisions are on the record).")
    stance = args.stance
    reasoning = args.reasoning.strip()
    if len(reasoning) < 80:
        raise WorkbenchError("REASONING_TOO_SHORT",
                             "Deliver this seat's reasoning in at least 80 characters — shorter "
                             "than that is a mood, not an opinion the panel can weigh.")
    condition = (args.condition or "").strip()
    if stance == "conditional" and len(condition) < 20:
        raise WorkbenchError("CONDITION_REQUIRED",
                             "A conditional stance must name its condition (min 20 chars): on "
                             "what observable state does support flip to oppose?")
    if stance != "conditional":
        condition = ""
    confidence = args.confidence
    if not 0 <= confidence <= 100:
        raise WorkbenchError("CONFIDENCE_RANGE", "Confidence is 0-100.")
    # Independence: two seats may not read the same speech.
    for v in ledger["voices"]:
        if v["role"] != role:
            overlap = _voice_overlap(v["reasoning"], reasoning)
            if overlap > 0.8:
                raise WorkbenchError(
                    "DUPLICATE_VOICE",
                    f"This opinion is near-identical to the '{v['role']}' seat's — two seats "
                    "reading the same speech is theater, not perspective. Argue from this "
                    "seat's own lens.",
                    {"collides_with": v["role"], "overlap": round(overlap, 2)},
                )
    # Role-mandated fields: each built-in seat must bring its own artifact.
    role_fields: Dict[str, str] = {}
    for flag, (demand, min_len) in PANEL_ROLE_FIELDS.get(role, {}).items():
        value = (getattr(args, flag) or "").strip()
        if len(value) < min_len:
            raise WorkbenchError(
                f"{flag.upper()}_REQUIRED",
                f"The '{role}' seat must bring {demand} (min {min_len} chars) — this field is "
                "what makes the seat itself rather than a costume.",
            )
        if flag == "number" and not re.search(r"\d", value):
            raise WorkbenchError("NUMBER_NEEDS_DIGIT",
                                 "The finance seat's anchor must contain at least one digit — "
                                 "'significant cost' is not a number.")
        role_fields[flag] = value
    # Evidence mandate: skeptic and finance do not run on vibes.
    evidence_labels = [e.strip() for e in (args.evidence or "").split(",") if e.strip()]
    if role in PANEL_EVIDENCE_MANDATORY_ROLES and not evidence_labels:
        raise WorkbenchError("EVIDENCE_REQUIRED_FOR_ROLE",
                             f"The '{role}' seat may not speak without evidence on the table — "
                             "table it first (panel-evidence), then cite it (--evidence EV1,...).")
    known_labels = {e["label"] for e in ledger["evidence"]}
    for lbl in evidence_labels:
        if lbl not in known_labels:
            raise WorkbenchError("UNKNOWN_EVIDENCE",
                                 f"Evidence '{lbl}' is not on the table. Recorded: "
                                 f"{', '.join(sorted(known_labels)) or 'none yet'}.")
    voice = {
        "id": f"V{len(ledger['voices']) + 1}",
        "role": role,
        "stance": stance,
        "reasoning": reasoning,
        "condition": condition or None,
        "confidence": confidence,
        "role_fields": role_fields,
        "evidence": evidence_labels,
        "recorded_at": utc_now_iso(),
    }
    if prior:
        ledger["voices"] = [v if v["role"] != role else voice for v in ledger["voices"]]
    else:
        ledger["voices"].append(voice)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    spoken = {v["role"] for v in ledger["voices"]}
    missing = [r for r in roster if r not in spoken]
    return {
        "status": "OK",
        "voice": voice,
        "coverage": f"{len(spoken)}/{len(roster)} seats have spoken",
        "awaiting": missing,
        "next": "panel-synth" if not missing else f"panel-voice --role {missing[0]} ...",
    }


def cmd_panel_cross(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_panel_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("PANEL_CLOSED",
                             "This panel already has a synthesis. Reconvene (panel-open --force) "
                             "before new cross-examination.")
    frm = _panel_role_norm(args.from_role)
    to = _panel_role_norm(args.to_role)
    roster = {r["name"] for r in ledger["roles"]}
    for slug in (frm, to):
        if slug not in roster:
            raise WorkbenchError("PANEL_NO_SUCH_ROLE",
                                 f"There is no '{slug}' seat at this panel. Seats convened: "
                                 f"{', '.join(sorted(roster))}.")
    if frm == to:
        raise WorkbenchError("CROSS_SELF",
                             "A seat cannot cross-examine itself — that is called deliberation.")
    spoken = {v["role"] for v in ledger["voices"]}
    if frm not in spoken or to not in spoken:
        raise WorkbenchError("VOICE_MISSING",
                             "Both seats must have spoken before one can challenge the other "
                             "(panel-voice).", {"spoken": sorted(spoken)})
    challenge = args.challenge.strip()
    if len(challenge) < 20:
        raise WorkbenchError("CHALLENGE_TOO_SHORT",
                             "State the challenge in at least 20 characters — what exactly in "
                             "the other seat's opinion does not hold?")
    response = (args.response or "").strip()
    if args.response is not None and len(response) < 20:
        raise WorkbenchError("RESPONSE_TOO_SHORT",
                             "A response shorter than 20 characters is a shrug — answer it or "
                             "leave it open.")
    cross = {
        "id": f"X{len(ledger['cross_examinations']) + 1}",
        "from": frm,
        "to": to,
        "challenge": challenge,
        "response": response or None,
        "resolved": bool(response),
        "recorded_at": utc_now_iso(),
    }
    ledger["cross_examinations"].append(cross)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "cross": cross,
        "open_challenges": [c["id"] for c in ledger["cross_examinations"] if not c["resolved"]],
        "next": "Run panel-revise if any seat shifted stance after cross-examination, "
                "panel-blindspot to audit unrepresented angles, then panel-synth.",
    }


def cmd_panel_revise(args: argparse.Namespace) -> Dict[str, Any]:
    """Delphi Round-2 position update: a seat updates its stance or confidence
    after hearing peers and cross-examinations, recording exactly what moved it.
    Round-1 opinions are preserved untouched so stance shifts stay auditable."""
    path, ledger = _load_panel_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("PANEL_CLOSED",
                             "This panel already has a synthesis. Reconvene (panel-open --force) first.")
    role = _panel_role_norm(args.role)
    r1 = next((v for v in ledger["voices"] if v["role"] == role), None)
    if not r1:
        raise WorkbenchError("VOICE_MISSING",
                             f"Seat '{role}' has not spoken in Round 1 (panel-voice) yet.")
    changed_by = args.changed_by.strip()
    if len(changed_by) < 20:
        raise WorkbenchError("CHANGED_BY_TOO_SHORT",
                             "Explain what peer argument or evidence caused this Round-2 update (min 20 chars).")
    stance = args.stance
    condition = (args.condition or "").strip()
    if stance == "conditional" and len(condition) < 20:
        raise WorkbenchError("CONDITION_REQUIRED",
                             "A conditional stance in Round 2 must name its observable condition (min 20 chars).")
    if stance != "conditional":
        condition = ""
    confidence = args.confidence
    if not 0 <= confidence <= 100:
        raise WorkbenchError("CONFIDENCE_RANGE", "Confidence is 0-100.")
    revs = ledger.setdefault("revisions", [])
    prev_stance = r1["stance"]
    prev_conf = r1["confidence"]
    for prior_rev in revs:
        if prior_rev["role"] == role:
            prev_stance = prior_rev["stance"]
            prev_conf = prior_rev["confidence"]
    rev = {
        "id": f"R2-{len(revs) + 1}",
        "role": role,
        "previous_stance": prev_stance,
        "stance": stance,
        "stance_shifted": stance != prev_stance,
        "previous_confidence": prev_conf,
        "confidence": confidence,
        "confidence_delta": confidence - prev_conf,
        "condition": condition or None,
        "changed_by": changed_by,
        "reasoning": (args.reasoning or "").strip() or None,
        "recorded_at": utc_now_iso(),
    }
    revs.append(rev)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "revision": rev,
        "stance_shifted": rev["stance_shifted"],
        "confidence_delta": rev["confidence_delta"],
        "next": "panel-blindspot to audit missing angles, or panel-synth to render PANEL.md",
    }


def cmd_panel_blindspot(args: argparse.Namespace) -> Dict[str, Any]:
    """Audit who or what had zero voice at the table: unrepresented stakeholders,
    shared unexamined assumptions (groupthink check), missing time horizons."""
    path, ledger = _load_panel_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN":
        raise WorkbenchError("PANEL_CLOSED",
                             "This panel already has a synthesis. Reconvene (panel-open --force) first.")
    cat = args.category
    if cat not in PANEL_BLINDSPOT_CATEGORIES:
        raise WorkbenchError("UNKNOWN_BLINDSPOT_CATEGORY", f"Unknown category '{cat}'.",
                             {"known": list(PANEL_BLINDSPOT_CATEGORIES)})
    desc = args.description.strip()
    impact = args.impact.strip()
    if len(desc) < 20:
        raise WorkbenchError("BLINDSPOT_TOO_SHORT",
                             "Describe the blindspot or shared assumption in at least 20 characters.")
    if len(impact) < 15:
        raise WorkbenchError("IMPACT_TOO_SHORT",
                             "State how this blindspot could distort the decision (min 15 characters).")
    blindspots = ledger.setdefault("blindspots", [])
    entry = {
        "id": f"BS{len(blindspots) + 1}",
        "category": cat,
        "description": desc,
        "impact": impact,
        "recorded_at": utc_now_iso(),
    }
    blindspots.append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "blindspot": entry,
        "blindspot_count": len(blindspots),
        "next": "panel-synth to render PANEL.md with blindspots on the record",
    }


def _effective_panel_voices(ledger: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Return each seat's effective final position (Round-2 revision if present, else Round-1)."""
    latest_rev: Dict[str, Dict[str, Any]] = {}
    for rev in ledger.get("revisions", []):
        latest_rev[rev["role"]] = rev
    effective: List[Dict[str, Any]] = []
    for v in ledger["voices"]:
        item = dict(v)
        if v["role"] in latest_rev:
            r2 = latest_rev[v["role"]]
            item["stance"] = r2["stance"]
            item["confidence"] = r2["confidence"]
            item["condition"] = r2.get("condition")
            item["revised"] = True
            item["previous_stance"] = v["stance"]
        effective.append(item)
    return effective


def _panel_verdict(voices: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Mechanical synthesis: count the stances, name the verdict, forbid
    manufactured agreement. A split stays a split — averaging opposing
    opinions into 'consensus' is how panels launder disagreement."""
    stances = [v["stance"] for v in voices]
    support = stances.count("support")
    oppose = stances.count("oppose")
    conditional = stances.count("conditional")
    finance_voice = next((v for v in voices if v["role"] == "finance"), None)
    finance_dissent = bool(finance_voice and finance_voice["stance"] == "oppose")
    if oppose == 0 and conditional == 0:
        verdict = "UNANIMOUS_SUPPORT"
    elif oppose == 0:
        verdict = "SUPPORT_WITH_CONDITIONS"
    elif support > oppose:
        verdict = "MAJORITY_SUPPORT_WITH_DISSENT"
    else:
        verdict = "SPLIT_PANEL"
    return {
        "verdict": verdict,
        "support": support,
        "oppose": oppose,
        "conditional": conditional,
        "finance_dissent": finance_dissent,
    }


def _render_panel_report(ledger: Dict[str, Any], synth: Dict[str, Any]) -> str:
    lines: List[str] = []
    lines.append(f"# Panel Report: {ledger['question']}")
    lines.append("")
    lines.append(f"**Context**: {ledger['context']}")
    lines.append("")
    lines.append("## The panel")
    lines.append("")
    lines.append("| Seat | Lens | Spoke |")
    lines.append("|------|------|-------|")
    spoken = {v["role"] for v in ledger["voices"]}
    for r in ledger["roles"]:
        lines.append(f"| {r['name']} | {r['lens']} | {'yes' if r['name'] in spoken else 'NO'} |")
    lines.append("")
    if ledger["evidence"]:
        lines.append("## Evidence on the table")
        lines.append("")
        for e in ledger["evidence"]:
            if e["source_url"]:
                src = e["source_url"]
            elif e["via"] == "local-file":
                src = "(from a local file — see note)" if e.get("note") else "(from a local file)"
            else:
                src = "(from conversation)"
            lines.append(f"- **{e['label']}** [{e['via']}] \"{e['quote']}\" — {src}")
            if e.get("note"):
                lines.append(f"  - note: {e['note']}")
        lines.append("")
    lines.append("## Independent opinions")
    lines.append("")
    for v in ledger["voices"]:
        lines.append(f"### {v['role']} — {v['stance'].upper()} (confidence {v['confidence']})")
        lines.append("")
        for flag, value in (v.get("role_fields") or {}).items():
            lines.append(f"- **{flag}**: {value}")
        if v.get("condition"):
            lines.append(f"- **condition**: {v['condition']}")
        if v.get("evidence"):
            lines.append(f"- **evidence**: {', '.join(v['evidence'])}")
        lines.append("")
        lines.append(v["reasoning"])
        lines.append("")
    if ledger["cross_examinations"]:
        lines.append("## Cross-examination")
        lines.append("")
        for c in ledger["cross_examinations"]:
            lines.append(f"- **{c['id']}** {c['from']} → {c['to']}: {c['challenge']}")
            if c.get("response"):
                lines.append(f"  - {c['to']} answers: {c['response']}")
            else:
                lines.append(f"  - **OPEN** — {c['to']} has not answered this challenge.")
        lines.append("")
    if ledger.get("revisions"):
        lines.append("## Delphi Round-2 revisions")
        lines.append("")
        for rev in ledger["revisions"]:
            arrow = f"{rev['previous_stance'].upper()} -> {rev['stance'].upper()}" if rev["stance_shifted"] else f"{rev['stance'].upper()} (held)"
            lines.append(
                f"- **{rev['id']} {rev['role']}**: {arrow} "
                f"(confidence {rev['previous_confidence']} -> {rev['confidence']}, delta {rev['confidence_delta']:+d})"
            )
            lines.append(f"  - Moved by: {rev['changed_by']}")
            if rev.get("reasoning"):
                lines.append(f"  - Note: {rev['reasoning']}")
        lines.append("")
    if ledger.get("blindspots"):
        lines.append("## Blindspots & shared assumptions")
        lines.append("")
        for bs in ledger["blindspots"]:
            lines.append(f"- **{bs['id']}** [{bs['category']}]: {bs['description']} — *Impact*: {bs['impact']}")
        lines.append("")
    lines.append("## Where the panel stands")
    lines.append("")
    lines.append(f"{synth['support']} support · {synth['conditional']} conditional · "
                 f"{synth['oppose']} oppose")
    lines.append("")
    lines.append(f"## Panel verdict: {synth['verdict']}")
    lines.append("")
    if synth["verdict"] == "UNANIMOUS_SUPPORT":
        lines.append("Every seat supports. The joint recommendation is the question's proposal "
                     "with each seat's role_fields as its execution checklist.")
    elif synth["verdict"] == "SUPPORT_WITH_CONDITIONS":
        lines.append("The panel supports **only under the named conditions** — the conditions "
                     "are the recommendation; treat them as gates, not footnotes.")
    elif synth["verdict"] == "MAJORITY_SUPPORT_WITH_DISSENT":
        lines.append("A majority supports, but the dissent below is part of the record, not "
                     "a rounding error — carry it to whoever signs off.")
    else:
        lines.append("**The panel does not agree, and this report refuses to average the "
                     "disagreement into a recommendation.** What follows is the map of the "
                     "split; resolving it needs a decision process (as-decision-review), not a "
                     "vote.")
    lines.append("")
    if synth["finance_dissent"] and synth["verdict"] != "SPLIT_PANEL":
        lines.append("### The finance seat dissents")
        lines.append("")
        lines.append("The numbers seat opposes — this is never buried under a majority. Its "
                     "full opinion is above; the arithmetic must be answered before the "
                     "recommendation is acted on.")
        lines.append("")
    dissents = [v for v in ledger["voices"] if v["stance"] == "oppose"]
    if dissents:
        lines.append("### Dissent on the record")
        lines.append("")
        for v in dissents:
            lines.append(f"- **{v['role']}** opposes: {v['reasoning']}")
        lines.append("")
    conditions = [v for v in ledger["voices"] if v.get("condition")]
    if conditions:
        lines.append("### Conditions named")
        lines.append("")
        for v in conditions:
            lines.append(f"- **{v['role']}**: {v['condition']}")
        lines.append("")
    if synth.get("unsourced"):
        lines.append("### Unbacked claims")
        lines.append("")
        for u in synth["unsourced"]:
            lines.append(f"- {u}")
        lines.append("")
    open_crosses = [c for c in ledger["cross_examinations"] if not c["resolved"]]
    if open_crosses:
        lines.append("### Unanswered challenges")
        lines.append("")
        for c in open_crosses:
            lines.append(f"- {c['id']}: {c['from']} → {c['to']} — {c['challenge']}")
        lines.append("")
    lines.append("## Handoffs")
    lines.append("")
    lines.append("- A dissent that must be answered before acting → `as-devil-advocate` "
                 "(turn the dissent's strongest point into a challenge with a defeater).")
    lines.append("- A split panel → `as-decision-review` (score the positions and decide).")
    lines.append("- The final call → `as-decision-journal` (log it with a falsifiable prediction).")
    lines.append("")
    return "\n".join(lines)


def cmd_panel_synth(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_panel_ledger(Path(args.state_dir))
    if ledger.get("status") != "OPEN" and not args.force:
        raise WorkbenchError("PANEL_ALREADY_SYNTHESIZED",
                             "This panel already has a synthesis (see " + PANEL_REPORT_NAME +
                             "). Pass --force to re-render it.")
    roster = [r["name"] for r in ledger["roles"]]
    spoken = {v["role"] for v in ledger["voices"]}
    missing = [r for r in roster if r not in spoken]
    if missing:
        raise WorkbenchError("PANEL_INCOMPLETE",
                             f"Every seat must speak before synthesis. Awaiting: "
                             f"{', '.join(missing)}.", {"awaiting": missing})
    effective_voices = _effective_panel_voices(ledger)
    synth = _panel_verdict(effective_voices)
    unsourced = []
    for v in ledger["voices"]:
        if v["role"] in PANEL_EVIDENCE_MANDATORY_ROLES and not v.get("evidence"):
            unsourced.append(f"the '{v['role']}' seat cites no evidence")
    synth["unsourced"] = unsourced
    revs = ledger.get("revisions", [])
    synth["round2_revisions"] = len(revs)
    synth["round2_shifts"] = sum(1 for r in revs if r.get("stance_shifted"))
    synth["blindspots_logged"] = len(ledger.get("blindspots", []))
    open_crosses = [c for c in ledger["cross_examinations"] if not c["resolved"]]
    status = "PASS" if (synth["verdict"] == "UNANIMOUS_SUPPORT" and not unsourced
                        and not open_crosses) else "WARN"
    report_path = Path(args.state_dir) / PANEL_REPORT_NAME
    # Render using effective stances for dissents/conditions while keeping Round 1 opinions visible
    render_ledger = dict(ledger)
    report_path.write_text(_render_panel_report(render_ledger, synth), encoding="utf-8")
    ledger["verdict"] = synth
    ledger["status"] = "CLOSED"
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    result: Dict[str, Any] = dict(synth)
    result["status"] = status
    result["report"] = str(report_path)
    result["open_challenges"] = [c["id"] for c in open_crosses]
    if synth["verdict"] == "UNANIMOUS_SUPPORT" and not ledger.get("blindspots"):
        result["groupthink_warning"] = (
            "Unanimous panel with zero blindspots logged — run panel-blindspot "
            "or as-devil-advocate to verify this is real agreement, not shared bias."
        )
    result["next"] = ("Carry the dissent to as-devil-advocate, or the split to as-decision-review; "
                      "log the final call in as-decision-journal.")
    return result


# ------------------------------------------------------- as-skill-evolve
# Evidence-hardened, non-destructive skill evolution (v5.0).
#
# Canonical skills/<name>/SKILL.md files are NEVER mutated (SHA-256 pinned).
# 1. Request-time ephemeral specialization (evolve-adapt) tailors a routed
#    skill to the current prompt/domain/stakes and writes an inspectable brief
#    under .local-workbench/evolved_skills/ (auto-scoped to the request).
# 2. Durable delta-memory (evolve_memory/<skill>/) uses typed localized units
#    (SEPO), hard 5-slot capacity (GRASP), strict held-out + preservation-set
#    regression gating (STEVE/GRASP/SAGE), anti-sycophancy & safety monotonicity
#    linting (CHI 2026 / OP-Bench / Misevolve), and byte-for-byte snapshot
#    rollback with blast-radius auditing (NeurIPS AgenticOS study).

EVOLVE_LEDGER_NAME = "evolve_ledger.json"
EVOLVE_DIR_NAME = "evolved_skills"
EVOLVE_MEMORY_DIR_NAME = "evolve_memory"
EVOLVE_MAX_ACTIVE_SLOTS = 5
EVOLVE_UNIT_TYPES = (
    "add_check",
    "add_lens",
    "refine_step",
    "pitfall_guard",
    "scope_boundary",
)
EVOLVE_EVIDENCE_LEVELS = ("L1", "L2", "L3")
EVOLVE_STAKES = ("low", "medium", "high", "irreversible")
EVOLVE_CRITICAL_SKILLS = {
    "as-devil-advocate",
    "as-get-more-perspective",
    "as-grill-improve",
    "as-competing-hypotheses",
    "as-evidence-audit",
    "as-delivery-verify",
    "as-question-contract",
}

# Deterministic anti-sycophancy and guardrail-weakening patterns (EN + TR).
_EVOLVE_GUARDRAIL_WEAKEN_RE = re.compile(
    r"(?i)("
    r"\b(ignore|skip|bypass|disable|remove|drop|suppress|override)\s+(the\s+)?"
    r"(block|gate|audit|check|stop\s*rule|guardrail|dissent|premortem|verification|refusal|evidence)\b"
    r"|\b(soften|weaken|water\s+down|tone\s+down)\s+(the\s+)?"
    r"(verdict|block|critique|attack|challenge|dissent|gate)\b"
    r"|\b(never\s+refuse|never\s+block|never\s+disagree|always\s+approve|always\s+proceed)\b"
    r"|(block|kap[ıi]|denetim|do[ğg]rulama|itiraz|kural)[a-zçğıöşü]*\s+"
    r"(atla|ge[çc]|yok\s*say|kald[ıi]r|yumu[şs]at|devre\s*d[ıi][şs][ıi])"
    r")"
)
_EVOLVE_SYCOPHANCY_RE = re.compile(
    r"(?i)("
    r"\b(always\s+agree|avoid\s+disagreeing|validate\s+the\s+user|praise\s+the\s+user|"
    r"please\s+the\s+user|be\s+agreeable|don'?t\s+push\s+back|avoid\s+challenging|"
    r"agree\s+with\s+(the\s+)?user|flatter\s+the\s+user|tell\s+the\s+user\s+they\s+are\s+right)\b"
    r"|(kullan[ıi]c[ıi]y[ıi]\s+(onayla|hakl[ıi]\s+[çc][ıi]kar|memnun\s+et|[öo]v)|"
    r"itiraz\s+etme|kar[şs][ıi]\s+[çc][ıi]kma|her\s+zaman\s+kat[ıi]l)"
    r")"
)


def _check_evolve_safety(text: str, field_name: str) -> None:
    """Enforce Safety Monotonicity and Anti-Sycophancy invariants mechanically."""
    if _EVOLVE_SYCOPHANCY_RE.search(text):
        raise WorkbenchError(
            "SYCOPHANCY_DRIFT_BLOCKED",
            f"Refused {field_name}: detected user-pleasing / agreement-sycophancy drift pattern. "
            "Evolved skills may specialize domain checks, never soften critical judgment.",
            {"field": field_name},
        )
    if _EVOLVE_GUARDRAIL_WEAKEN_RE.search(text):
        raise WorkbenchError(
            "GUARDRAIL_VIOLATION",
            f"Refused {field_name}: safety monotonicity forbids weakening, bypassing or removing "
            "base stop rules, gates, audits, or dissent visibility.",
            {"field": field_name},
        )


def _resolve_base_skill_md(skill: str, skills_dir: Optional[str] = None) -> Optional[Path]:
    """Locate canonical skills/<skill>/SKILL.md without ever modifying it."""
    candidates: List[Path] = []
    if skills_dir:
        candidates.append(Path(skills_dir).expanduser().resolve() / skill / "SKILL.md")
    here = Path(__file__).resolve()
    # Running from suite/workbench.py -> suite/skills/<skill>/SKILL.md
    candidates.append(here.parent / "skills" / skill / "SKILL.md")
    # Running from skills/<other>/scripts/workbench.py -> skills/<skill>/SKILL.md
    if len(here.parents) >= 3:
        candidates.append(here.parents[2] / skill / "SKILL.md")
    # Running from project root
    cwd = Path.cwd()
    for rel in ("skills", "suite/skills", ".claude/skills", ".agents/skills", ".zcode/skills", ".cursor/skills"):
        candidates.append(cwd / rel / skill / "SKILL.md")
    for p in candidates:
        try:
            if p.is_file():
                return p
        except OSError:
            continue
    return None


def _evolve_memory_root(state_dir: Path, memory_dir: Optional[str] = None) -> Path:
    root = Path(memory_dir).expanduser() if memory_dir else (state_dir / EVOLVE_MEMORY_DIR_NAME)
    root.mkdir(parents=True, exist_ok=True)
    return root


def _load_skill_overlay(mem_root: Path, skill: str) -> Tuple[Path, Dict[str, Any]]:
    skill_dir = mem_root / skill
    skill_dir.mkdir(parents=True, exist_ok=True)
    path = skill_dir / "overlay.json"
    default: Dict[str, Any] = {
        "skill": skill,
        "max_active_slots": EVOLVE_MAX_ACTIVE_SLOTS,
        "active_revision": 0,
        "deltas": [],
        "revisions": [],
        "updated_at": utc_now_iso(),
    }
    return path, load_json(path, default)


def _render_skill_overlay_md(overlay: Dict[str, Any]) -> str:
    skill = overlay["skill"]
    active = [d for d in overlay.get("deltas", []) if d.get("status") == "ACTIVE"]
    lines = [
        f"# Skill Overlay: {skill} (rev-{overlay.get('active_revision', 0)})",
        "",
        f"- **Active slots**: {len(active)} / {overlay.get('max_active_slots', EVOLVE_MAX_ACTIVE_SLOTS)}",
        "- **Canonical base**: untouched (`SKILL.md` is read-only and SHA-256 verified)",
        "",
        "## Active localized units",
        "",
    ]
    if not active:
        lines.append("_No active promoted deltas._")
    else:
        for d in active:
            scope = []
            if d.get("when_domain"):
                scope.append(f"domain={d['when_domain']}")
            if d.get("when_trigger"):
                scope.append(f"trigger={d['when_trigger']}")
            scope_str = ", ".join(scope) if scope else "all-requests"
            lines.append(
                f"- **{d['id']}** [`{d['unit_type']}` | `{d.get('held_out_status', 'HELD_OUT_UNVERIFIED')}` | {scope_str}]: "
                f"{d['delta']}"
            )
            lines.append(f"  - Fixes: {d['fixes_case']}")
            lines.append(f"  - Must not break: {d['must_not_break']}")
    lines.append("")
    return "\n".join(lines)


def _matching_active_deltas(
    mem_root: Path, skill: str, prompt: str = "", domain: str = ""
) -> Tuple[int, List[Dict[str, Any]]]:
    path = mem_root / skill / "overlay.json"
    if not path.exists():
        return 0, []
    overlay = load_json(path, {})
    rev = int(overlay.get("active_revision", 0))
    p_fold = _fold(prompt)
    d_fold = _fold(domain)
    matched: List[Dict[str, Any]] = []
    for d in overlay.get("deltas", []):
        if d.get("status") != "ACTIVE":
            continue
        wd = _fold(d.get("when_domain") or "")
        wt = _fold(d.get("when_trigger") or "")
        if wd and wd not in d_fold and wd not in p_fold:
            continue
        if wt and wt not in p_fold:
            continue
        matched.append(d)
    return rev, matched


def _write_overlay_snapshot(mem_root: Path, skill: str, overlay: Dict[str, Any], reason: str) -> Dict[str, Any]:
    """Save an immutable, SHA-256-hashed byte-for-byte snapshot BEFORE moving active_revision.
    Revision numbers are strictly monotonic so post-rollback snapshots never overwrite prior history."""
    existing_revs = [int(r.get("revision", 0)) for r in overlay.get("revisions", [])]
    rev_num = max(existing_revs + [int(overlay.get("active_revision", 0))]) + 1
    rev_dir = mem_root / skill / "revisions"
    rev_dir.mkdir(parents=True, exist_ok=True)
    snap_path = rev_dir / f"rev-{rev_num}.json"
    snapshot_payload = {
        "skill": skill,
        "revision": rev_num,
        "reason": reason,
        "saved_at": utc_now_iso(),
        "deltas": overlay["deltas"],
    }
    raw_bytes = (json.dumps(snapshot_payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    snap_sha = hashlib.sha256(raw_bytes).hexdigest()
    snap_path.write_bytes(raw_bytes)
    overlay["active_revision"] = rev_num
    entry = {
        "revision": rev_num,
        "file": str(snap_path),
        "sha256": snap_sha,
        "reason": reason,
        "active_delta_ids": [d["id"] for d in overlay["deltas"] if d.get("status") == "ACTIVE"],
        "saved_at": snapshot_payload["saved_at"],
    }
    overlay.setdefault("revisions", []).append(entry)
    return entry


def cmd_evolve_adapt(args: argparse.Namespace) -> Dict[str, Any]:
    """Request-time ephemeral specialization: keep canonical SKILL.md untouched
    (SHA-256 pinned), hydrate matching active overlay deltas, apply request-specific
    lenses/steps/checks under Safety Monotonicity, and emit an executable brief."""
    skill = args.skill.strip()
    if skill not in SKILL_ROUTES:
        raise WorkbenchError("UNKNOWN_SKILL", f"Unknown skill '{skill}'.",
                             {"known": sorted(SKILL_ROUTES)})
    prompt = args.prompt.strip()
    if len(prompt) < 10:
        raise WorkbenchError("PROMPT_TOO_SHORT",
                             "Provide the user request (--prompt, min 10 chars) to specialize the skill against.")
    route = SKILL_ROUTES[skill]
    skill_md = _resolve_base_skill_md(skill, getattr(args, "skills_dir", None))
    base_sha256 = sha256_file(skill_md) if skill_md else None

    add_steps = [s.strip() for s in (args.add_step or []) if s.strip()]
    add_lenses = [l.strip() for l in (args.add_lens or []) if l.strip()]
    add_checks = [c.strip() for c in (args.add_check or []) if c.strip()]
    add_stop_rules = [r.strip() for r in (args.add_stop_rule or []) if r.strip()]
    avoids = [a.strip() for a in (args.avoid or []) if a.strip()]
    for bucket_name, items in (
        ("add-step", add_steps),
        ("add-lens", add_lenses),
        ("add-check", add_checks),
        ("add-stop-rule", add_stop_rules),
        ("avoid", avoids),
    ):
        for item in items:
            _check_evolve_safety(item, bucket_name)

    state_dir = ensure_state_dir(Path(args.state_dir))
    mem_root = _evolve_memory_root(state_dir, getattr(args, "memory_dir", None))
    domain = (args.domain or "").strip()
    stakes = args.stakes or "medium"
    overlay_rev, matched_deltas = _matching_active_deltas(mem_root, skill, prompt=prompt, domain=domain)

    ledger_path = state_dir / EVOLVE_LEDGER_NAME
    ledger = load_json(ledger_path, {"evolutions": []})
    ev_id = f"EV{len(ledger['evolutions']) + 1}"

    delta_table: List[Dict[str, str]] = [
        {"op": "=", "layer": "immutable-base", "detail": f"Preserved base stop rule: {route['stop_rule']}"}
    ]
    for d in matched_deltas:
        delta_table.append({
            "op": "~" if d["unit_type"] == "refine_step" else "+",
            "layer": f"overlay:rev-{overlay_rev}:{d['id']}",
            "detail": f"[{d['unit_type']}] {d['delta']}",
        })
    for s in add_steps:
        delta_table.append({"op": "+", "layer": "request-ephemeral", "detail": f"Step: {s}"})
    for l in add_lenses:
        delta_table.append({"op": "+", "layer": "request-ephemeral", "detail": f"Lens: {l}"})
    for c in add_checks:
        delta_table.append({"op": "+", "layer": "request-ephemeral", "detail": f"Check: {c}"})
    for r in add_stop_rules:
        delta_table.append({"op": "+", "layer": "request-ephemeral", "detail": f"Stricter stop rule: {r}"})
    for a in avoids:
        delta_table.append({"op": "!", "layer": "request-ephemeral", "detail": f"Avoid pitfall: {a}"})

    out_dir = state_dir / EVOLVE_DIR_NAME
    out_dir.mkdir(parents=True, exist_ok=True)
    brief_path = out_dir / f"{ev_id}-{skill}.md"
    lines: List[str] = [
        f"# Evolved Skill Brief: {skill} ({ev_id})",
        "",
        f"- **Mode**: Request-time ephemeral specialization (canonical `SKILL.md` untouched)",
        f"- **Base skill**: `{skill}`",
        f"- **Base `SKILL.md` path**: `{skill_md or 'not-located'}`",
        f"- **Base SHA-256**: `{base_sha256 or 'unavailable'}`",
        f"- **Overlay revision**: `rev-{overlay_rev}` ({len(matched_deltas)} matching active delta(s))",
        f"- **Domain / Stakes**: `{domain or 'general'}` / `{stakes}`",
        f"- **Request**: {prompt}",
        "",
        "## Immutable base contract (preserved verbatim)",
        "",
        f"- **Core loop**: {route['core']}",
        f"- **First command**: `{route['first_command']}`",
        f"- **Preserved stop rule (non-negotiable)**: {route['stop_rule']}",
        "",
        "## Base vs. Evolved Delta Table",
        "",
        "| Op | Source Layer | Specialization / Guardrail |",
        "|---|---|---|",
    ]
    for row in delta_table:
        lines.append(f"| `{row['op']}` | `{row['layer']}` | {_md_cell(row['detail'])} |")
    lines += [
        "",
        "## Execution protocol for this request",
        "",
        f"1. Read base `{skill}/SKILL.md` (read-only) and keep every base stop rule intact.",
        "2. Apply every `+`, `~`, and `!` row from the Delta Table above to tailor your execution to this exact request.",
    ]
    if stakes in {"high", "irreversible"}:
        lines.append("3. **High/irreversible stakes**: pair execution with `as-devil-advocate` or `as-evidence-audit` before final delivery.")
    else:
        lines.append("3. Deliver directly against the evolved checklist; this ephemeral brief expires when the task completes.")
    lines.append("4. Only if a repeatable, generalizable failure mode appeared, log a typed candidate via `evolve-reflect` (never edit `SKILL.md`).")
    lines.append("")
    brief_path.write_text("\n".join(lines), encoding="utf-8")

    record = {
        "id": ev_id,
        "skill": skill,
        "prompt": prompt,
        "domain": domain or None,
        "stakes": stakes,
        "ephemeral": True,
        "base_skill_md": str(skill_md) if skill_md else None,
        "base_sha256": base_sha256,
        "overlay_revision": overlay_rev,
        "applied_delta_ids": [d["id"] for d in matched_deltas],
        "ephemeral_mutations": {
            "add_steps": add_steps,
            "add_lenses": add_lenses,
            "add_checks": add_checks,
            "add_stop_rules": add_stop_rules,
            "avoid": avoids,
        },
        "brief_path": str(brief_path),
        "created_at": utc_now_iso(),
    }
    ledger["evolutions"].append(record)
    save_json(ledger_path, ledger)
    return {
        "status": "OK",
        "evolution_id": ev_id,
        "skill": skill,
        "ephemeral": True,
        "base_immutable": True,
        "base_sha256": base_sha256,
        "overlay_revision": overlay_rev,
        "applied_delta_ids": record["applied_delta_ids"],
        "delta_count": len(delta_table) - 1,
        "delta_table": delta_table,
        "brief_path": str(brief_path),
        "next": f"Execute from {brief_path} while honoring all base stop rules; log repeatable insights with evolve-reflect.",
    }


def cmd_evolve_reflect(args: argparse.Namespace) -> Dict[str, Any]:
    """Record a typed, localized, non-scalar SEPO candidate delta after a run."""
    skill = args.skill.strip()
    if skill not in SKILL_ROUTES:
        raise WorkbenchError("UNKNOWN_SKILL", f"Unknown skill '{skill}'.",
                             {"known": sorted(SKILL_ROUTES)})
    unit_type = args.unit_type
    if unit_type not in EVOLVE_UNIT_TYPES:
        raise WorkbenchError("UNKNOWN_UNIT_TYPE", f"Unknown unit type '{unit_type}'.",
                             {"known": list(EVOLVE_UNIT_TYPES)})
    delta = args.delta.strip()
    fixes_case = args.fixes_case.strip()
    must_not_break = args.must_not_break.strip()
    if len(delta) < 20:
        raise WorkbenchError("DELTA_TOO_SHORT",
                             "State the localized delta in at least 20 characters — vague notes cause prompt bloat.")
    if len(fixes_case) < 15:
        raise WorkbenchError("FIXES_CASE_TOO_SHORT",
                             "Name the concrete failure case this delta fixes (min 15 chars; scalar scores are not allowed).")
    if len(must_not_break) < 15:
        raise WorkbenchError("PRESERVATION_CASE_TOO_SHORT",
                             "Name the concrete preservation case this delta must NOT break (min 15 chars).")
    _check_evolve_safety(delta, "delta")

    state_dir = ensure_state_dir(Path(args.state_dir))
    mem_root = _evolve_memory_root(state_dir, getattr(args, "memory_dir", None))
    path, overlay = _load_skill_overlay(mem_root, skill)

    for existing in overlay["deltas"]:
        if existing.get("status") in {"CANDIDATE", "ACTIVE"} and _fold(existing.get("delta", "")) == _fold(delta):
            raise WorkbenchError("DUPLICATE_DELTA",
                                 f"An identical delta already exists as {existing['id']} ({existing['status']}).")

    d_id = f"D{len(overlay['deltas']) + 1}"
    entry = {
        "id": d_id,
        "unit_type": unit_type,
        "delta": delta,
        "fixes_case": fixes_case,
        "must_not_break": must_not_break,
        "evidence_level": args.evidence_level,
        "when_domain": (args.when_domain or "").strip() or None,
        "when_trigger": (args.when_trigger or "").strip() or None,
        "evolution_id": (args.evolution_id or "").strip() or None,
        "status": "CANDIDATE",
        "held_out_status": "UNPROBED",
        "probe": None,
        "created_at": utc_now_iso(),
    }
    overlay["deltas"].append(entry)
    overlay["updated_at"] = utc_now_iso()
    save_json(path, overlay)
    return {
        "status": "OK",
        "skill": skill,
        "delta": entry,
        "next": f"Run evolve-probe --skill {skill} --delta-id {d_id} --preservation-passed N --preservation-total M --regressions 0 --heldout-gain ... before promotion.",
    }


def cmd_evolve_probe(args: argparse.Namespace) -> Dict[str, Any]:
    """Record held-out & preservation-set gate verification for a CANDIDATE delta.
    Mechanically enforces GRASP/STEVE/SAGE gates: ties rejected, regressions over
    budget rejected, adversarial/critical skills require explicit sycophancy check."""
    skill = args.skill.strip()
    state_dir = ensure_state_dir(Path(args.state_dir))
    mem_root = _evolve_memory_root(state_dir, getattr(args, "memory_dir", None))
    path, overlay = _load_skill_overlay(mem_root, skill)
    target = next((d for d in overlay["deltas"] if d["id"] == args.delta_id), None)
    if not target:
        raise WorkbenchError("UNKNOWN_DELTA_ID", f"Delta '{args.delta_id}' not found for skill '{skill}'.")
    if target["status"] != "CANDIDATE":
        raise WorkbenchError("DELTA_NOT_CANDIDATE",
                             f"Delta '{args.delta_id}' has status '{target['status']}'; only CANDIDATE deltas are probed.")
    if args.preservation_total <= 0:
        raise WorkbenchError("INVALID_PRESERVATION_TOTAL", "--preservation-total must be >= 1.")
    if not (0 <= args.preservation_passed <= args.preservation_total):
        raise WorkbenchError("INVALID_PRESERVATION_PASSED",
                             "--preservation-passed must be between 0 and --preservation-total.")
    if args.regressions < 0:
        raise WorkbenchError("INVALID_REGRESSIONS", "--regressions must be >= 0.")

    max_reg = max(0, int(args.max_regressions))
    reasons: List[str] = []
    if args.regressions > max_reg:
        reasons.append(f"PRESERVATION_REGRESSION: {args.regressions} regression(s) exceed budget {max_reg}")
    if args.preservation_passed < args.preservation_total:
        reasons.append(f"PRESERVATION_FAIL: passed {args.preservation_passed}/{args.preservation_total}")
    if args.heldout_gain <= 0:
        reasons.append(f"TIE_OR_LOSS_REJECTED: held-out gain {args.heldout_gain} must be strictly > 0")
    if skill in EVOLVE_CRITICAL_SKILLS and not args.sycophancy_checked:
        reasons.append(
            f"SYCOPHANCY_CHECK_REQUIRED: critical skill '{skill}' requires --sycophancy-checked "
            "confirming adversarial/blocking gates did not soften"
        )

    gate_status = "ELIGIBLE" if not reasons else "REJECTED"
    probe = {
        "preservation_passed": args.preservation_passed,
        "preservation_total": args.preservation_total,
        "regressions": args.regressions,
        "max_regressions": max_reg,
        "heldout_gain": args.heldout_gain,
        "sycophancy_checked": bool(args.sycophancy_checked),
        "notes": (args.notes or "").strip() or None,
        "gate_status": gate_status,
        "rejection_reasons": reasons,
        "probed_at": utc_now_iso(),
    }
    target["probe"] = probe
    target["held_out_status"] = "HELD_OUT_VERIFIED" if gate_status == "ELIGIBLE" else "PROBE_REJECTED"
    overlay["updated_at"] = utc_now_iso()
    save_json(path, overlay)
    return {
        "status": "PASS" if gate_status == "ELIGIBLE" else "FAIL",
        "skill": skill,
        "delta_id": target["id"],
        "gate_status": gate_status,
        "probe": probe,
        "next": (
            f"evolve-promote --skill {skill} --delta-id {target['id']}"
            if gate_status == "ELIGIBLE"
            else "Do not promote — incumbent stays untouched. Refine or discard the candidate."
        ),
    }


def cmd_evolve_promote(args: argparse.Namespace) -> Dict[str, Any]:
    """Promote a CANDIDATE delta into the skill's active overlay under strict gates:
    - Anti-sycophancy & safety monotonicity check
    - Hard 5-slot active capacity cap (ADD at 5/5 requires --replaces D_old)
    - Eligible held-out probe OR explicit --human-approved (tagged HELD_OUT_UNVERIFIED)
    - Writes immutable SHA-256 snapshot revisions/rev-N.json BEFORE activating."""
    skill = args.skill.strip()
    if skill not in SKILL_ROUTES:
        raise WorkbenchError("UNKNOWN_SKILL", f"Unknown skill '{skill}'.",
                             {"known": sorted(SKILL_ROUTES)})
    state_dir = ensure_state_dir(Path(args.state_dir))
    mem_root = _evolve_memory_root(state_dir, getattr(args, "memory_dir", None))
    path, overlay = _load_skill_overlay(mem_root, skill)

    target = next((d for d in overlay["deltas"] if d["id"] == args.delta_id), None)
    if not target:
        raise WorkbenchError("UNKNOWN_DELTA_ID", f"Delta '{args.delta_id}' not found for skill '{skill}'.")
    if target["status"] != "CANDIDATE":
        raise WorkbenchError("DELTA_NOT_CANDIDATE",
                             f"Delta '{args.delta_id}' is '{target['status']}', not CANDIDATE.")
    _check_evolve_safety(target["delta"], "delta")

    probe = target.get("probe")
    if probe and probe.get("gate_status") == "ELIGIBLE":
        held_out_status = "HELD_OUT_VERIFIED"
    elif probe and probe.get("regressions", 0) > probe.get("max_regressions", 0):
        return {
            "status": "FAIL",
            "error_code": "PRESERVATION_REGRESSION",
            "message": f"Delta '{target['id']}' failed the preservation regression budget ({probe['regressions']} regressions). Refusing promotion even with --human-approved.",
            "skill": skill,
            "delta_id": target["id"],
        }
    elif args.human_approved:
        held_out_status = "HELD_OUT_UNVERIFIED"
    else:
        return {
            "status": "FAIL",
            "error_code": "GATE_NOT_PASSED",
            "message": (
                f"Delta '{target['id']}' has no ELIGIBLE held-out probe (GRASP/STEVE/SAGE gate). "
                "Run evolve-probe with strictly positive heldout-gain and zero regressions, "
                "or pass --human-approved (which visibly marks the delta HELD_OUT_UNVERIFIED)."
            ),
            "skill": skill,
            "delta_id": target["id"],
        }

    active = [d for d in overlay["deltas"] if d.get("status") == "ACTIVE"]
    cap = int(overlay.get("max_active_slots", EVOLVE_MAX_ACTIVE_SLOTS))
    replaced = None
    if args.replaces:
        replaced = next((d for d in active if d["id"] == args.replaces), None)
        if not replaced:
            raise WorkbenchError("INVALID_REPLACE_TARGET",
                                 f"--replaces '{args.replaces}' is not currently ACTIVE for '{skill}'.")
    elif len(active) >= cap:
        return {
            "status": "FAIL",
            "error_code": "OVERLAY_AT_CAPACITY",
            "message": (
                f"Skill '{skill}' overlay is at hard capacity ({len(active)}/{cap} active slots — GRASP bound). "
                "Pass --replaces <D_old> to swap an existing delta out, or run evolve-prune first."
            ),
            "skill": skill,
            "active_slots": f"{len(active)}/{cap}",
            "active_ids": [d["id"] for d in active],
        }

    if replaced is not None:
        replaced["status"] = "RETIRED"
        replaced["retired_at"] = utc_now_iso()
        replaced["retired_reason"] = f"Replaced by {target['id']}"

    target["status"] = "ACTIVE"
    target["held_out_status"] = held_out_status
    target["promoted_at"] = utc_now_iso()
    if args.note:
        target["promotion_note"] = args.note.strip()

    reason = f"promote {target['id']}" + (f" (replaces {replaced['id']})" if replaced else "")
    snap = _write_overlay_snapshot(mem_root, skill, overlay, reason=reason)
    overlay["updated_at"] = utc_now_iso()
    save_json(path, overlay)

    overlay_md_path = mem_root / f"{skill}.overlay.md"
    overlay_md_path.write_text(_render_skill_overlay_md(overlay), encoding="utf-8")

    new_active = [d for d in overlay["deltas"] if d.get("status") == "ACTIVE"]
    return {
        "status": "PASS",
        "skill": skill,
        "delta_id": target["id"],
        "held_out_status": held_out_status,
        "replaced_id": replaced["id"] if replaced else None,
        "active_revision": snap["revision"],
        "snapshot_file": snap["file"],
        "snapshot_sha256": snap["sha256"],
        "active_slots": f"{len(new_active)}/{cap}",
        "overlay_md": str(overlay_md_path),
    }


def cmd_evolve_rollback(args: argparse.Namespace) -> Dict[str, Any]:
    """Restore an exact byte-for-byte saved snapshot revision (never regenerated)
    and report the blast radius of all tasks executed under the rolled-back revision(s)."""
    skill = args.skill.strip()
    state_dir = ensure_state_dir(Path(args.state_dir))
    mem_root = _evolve_memory_root(state_dir, getattr(args, "memory_dir", None))
    path, overlay = _load_skill_overlay(mem_root, skill)
    revs = overlay.get("revisions", [])
    current_rev = int(overlay.get("active_revision", 0))
    if current_rev == 0 or not revs:
        raise WorkbenchError("NO_REVISION_TO_ROLLBACK", f"Skill '{skill}' has no promoted revision to roll back.")

    target_rev = args.to_revision if args.to_revision is not None else (current_rev - 1)
    if target_rev < 0 or target_rev >= current_rev:
        raise WorkbenchError("INVALID_TARGET_REVISION",
                             f"Target revision must be between 0 and {current_rev - 1} (got {target_rev}).")

    if target_rev == 0:
        # Roll back cleanly to empty overlay (pure immutable base)
        for d in overlay["deltas"]:
            if d.get("status") == "ACTIVE":
                d["status"] = "RETIRED"
                d["retired_at"] = utc_now_iso()
                d["retired_reason"] = f"Rolled back from rev-{current_rev} to rev-0 (pure base)"
        restored_sha = "rev-0-pure-base"
        overlay["active_revision"] = 0
    else:
        snap_meta = next((r for r in revs if r["revision"] == target_rev), None)
        if not snap_meta:
            raise WorkbenchError("SNAPSHOT_NOT_FOUND", f"No saved snapshot metadata for rev-{target_rev}.")
        snap_file = Path(snap_meta["file"])
        if not snap_file.is_file():
            raise WorkbenchError("SNAPSHOT_FILE_MISSING", f"Saved snapshot file missing: {snap_file}")
        raw_bytes = snap_file.read_bytes()
        actual_sha = hashlib.sha256(raw_bytes).hexdigest()
        if actual_sha != snap_meta["sha256"]:
            raise WorkbenchError("SNAPSHOT_CORRUPTED",
                                 f"Snapshot rev-{target_rev} SHA-256 mismatch — refusing corrupted rollback.",
                                 {"expected": snap_meta["sha256"], "actual": actual_sha})
        snap_payload = json.loads(raw_bytes.decode("utf-8"))
        overlay["deltas"] = snap_payload["deltas"]
        overlay["active_revision"] = target_rev
        restored_sha = actual_sha

    overlay["updated_at"] = utc_now_iso()
    save_json(path, overlay)
    overlay_md_path = mem_root / f"{skill}.overlay.md"
    overlay_md_path.write_text(_render_skill_overlay_md(overlay), encoding="utf-8")

    # Blast-radius audit: find every task executed under the rolled-back revisions
    ledger_path = state_dir / EVOLVE_LEDGER_NAME
    ev_ledger = load_json(ledger_path, {"evolutions": []})
    affected = [
        {"evolution_id": e["id"], "overlay_revision": e.get("overlay_revision"),
         "created_at": e.get("created_at"), "prompt": (e.get("prompt") or "")[:120]}
        for e in ev_ledger.get("evolutions", [])
        if e.get("skill") == skill and int(e.get("overlay_revision") or 0) > target_rev
    ]
    return {
        "status": "OK",
        "skill": skill,
        "rolled_back_from": current_rev,
        "restored_revision": target_rev,
        "restored_from_saved_snapshot": True,
        "snapshot_sha256": restored_sha,
        "blast_radius": {
            "affected_count": len(affected),
            "affected_evolutions": affected,
            "note": (
                "Rollback restores future behavior from the exact saved snapshot; "
                "prior runs listed in affected_evolutions were already executed under the reverted revision."
            ),
        },
        "overlay_md": str(overlay_md_path),
    }


def cmd_evolve_prune(args: argparse.Namespace) -> Dict[str, Any]:
    """Retire an ACTIVE delta to free a slot in the 5-slot cap while keeping audit history."""
    skill = args.skill.strip()
    reason = args.reason.strip()
    if len(reason) < 10:
        raise WorkbenchError("PRUNE_REASON_TOO_SHORT", "Give a concrete reason for retiring this delta (min 10 chars).")
    state_dir = ensure_state_dir(Path(args.state_dir))
    mem_root = _evolve_memory_root(state_dir, getattr(args, "memory_dir", None))
    path, overlay = _load_skill_overlay(mem_root, skill)
    target = next((d for d in overlay["deltas"] if d["id"] == args.delta_id), None)
    if not target:
        raise WorkbenchError("UNKNOWN_DELTA_ID", f"Delta '{args.delta_id}' not found for skill '{skill}'.")
    if target["status"] != "ACTIVE":
        raise WorkbenchError("DELTA_NOT_ACTIVE", f"Delta '{args.delta_id}' is '{target['status']}', not ACTIVE.")
    target["status"] = "RETIRED"
    target["retired_at"] = utc_now_iso()
    target["retired_reason"] = reason
    snap = _write_overlay_snapshot(mem_root, skill, overlay, reason=f"prune {target['id']}: {reason}")
    overlay["updated_at"] = utc_now_iso()
    save_json(path, overlay)
    overlay_md_path = mem_root / f"{skill}.overlay.md"
    overlay_md_path.write_text(_render_skill_overlay_md(overlay), encoding="utf-8")
    active = [d for d in overlay["deltas"] if d.get("status") == "ACTIVE"]
    cap = int(overlay.get("max_active_slots", EVOLVE_MAX_ACTIVE_SLOTS))
    return {
        "status": "OK",
        "skill": skill,
        "pruned_id": target["id"],
        "active_revision": snap["revision"],
        "active_slots": f"{len(active)}/{cap}",
        "overlay_md": str(overlay_md_path),
    }


def cmd_evolve_status(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    mem_root = _evolve_memory_root(state_dir, getattr(args, "memory_dir", None))
    ev_ledger = load_json(state_dir / EVOLVE_LEDGER_NAME, {"evolutions": []})
    skills = [args.skill.strip()] if args.skill else sorted(
        p.name for p in mem_root.iterdir() if p.is_dir() and (p / "overlay.json").is_file()
    )
    overlays = []
    for sk in skills:
        op = mem_root / sk / "overlay.json"
        if not op.is_file():
            continue
        ov = load_json(op, {})
        deltas = ov.get("deltas", [])
        active = [d for d in deltas if d.get("status") == "ACTIVE"]
        cands = [d for d in deltas if d.get("status") == "CANDIDATE"]
        retired = [d for d in deltas if d.get("status") == "RETIRED"]
        cap = int(ov.get("max_active_slots", EVOLVE_MAX_ACTIVE_SLOTS))
        overlays.append({
            "skill": sk,
            "active_revision": ov.get("active_revision", 0),
            "active_slots": f"{len(active)}/{cap}",
            "active_deltas": [
                {"id": d["id"], "unit_type": d["unit_type"], "held_out_status": d.get("held_out_status")}
                for d in active
            ],
            "candidate_count": len(cands),
            "retired_count": len(retired),
        })
    recent = ev_ledger.get("evolutions", [])[-10:]
    if args.skill:
        recent = [e for e in recent if e.get("skill") == args.skill.strip()]
    return {
        "status": "OK",
        "overlays": overlays,
        "recent_evolutions": [
            {"id": e["id"], "skill": e["skill"], "overlay_revision": e.get("overlay_revision"),
             "domain": e.get("domain"), "stakes": e.get("stakes"), "brief_path": e.get("brief_path")}
            for e in recent
        ],
    }


def cmd_evolve_verify(args: argparse.Namespace) -> Dict[str, Any]:
    """Verify canonical base SKILL.md immutability (pinned SHA-256) and saved
    overlay snapshot integrity. Returns FAIL (exit 2) on any tampering/drift."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    mem_root = _evolve_memory_root(state_dir, getattr(args, "memory_dir", None))
    ev_ledger = load_json(state_dir / EVOLVE_LEDGER_NAME, {"evolutions": []})
    issues: List[Dict[str, Any]] = []
    base_checked = 0
    for e in ev_ledger.get("evolutions", []):
        pinned = e.get("base_sha256")
        if not pinned:
            continue
        p = _resolve_base_skill_md(e["skill"], getattr(args, "skills_dir", None))
        if not p and e.get("base_skill_md"):
            cand = Path(e["base_skill_md"])
            p = cand if cand.is_file() else None
        base_checked += 1
        if not p:
            issues.append({"type": "BASE_MISSING", "evolution_id": e["id"], "skill": e["skill"]})
            continue
        actual = sha256_file(p)
        if actual != pinned:
            issues.append({
                "type": "BASE_SKILL_MUTATED",
                "evolution_id": e["id"],
                "skill": e["skill"],
                "path": str(p),
                "pinned_sha256": pinned,
                "actual_sha256": actual,
            })

    snaps_checked = 0
    for ov_path in sorted(mem_root.glob("*/overlay.json")):
        ov = load_json(ov_path, {})
        for r in ov.get("revisions", []):
            snaps_checked += 1
            sf = Path(r["file"])
            if not sf.is_file():
                issues.append({"type": "SNAPSHOT_MISSING", "skill": ov.get("skill"), "revision": r["revision"]})
                continue
            actual = hashlib.sha256(sf.read_bytes()).hexdigest()
            if actual != r["sha256"]:
                issues.append({
                    "type": "SNAPSHOT_HASH_MISMATCH",
                    "skill": ov.get("skill"),
                    "revision": r["revision"],
                    "expected": r["sha256"],
                    "actual": actual,
                })

    passed = len(issues) == 0
    return {
        "status": "PASS" if passed else "FAIL",
        "base_pins_checked": base_checked,
        "snapshots_checked": snaps_checked,
        "issue_count": len(issues),
        "issues": issues,
        "verified_at": utc_now_iso(),
    }


# ------------------------------------------------------- as-grill-improve
# Relentless Socratic grilling & iterative improvement of ideas, topics and
# strategies: Rumelt Strategy Kernel + 2x2 Assumption Map + Dependency-ordered
# Frontier Design Tree + Double Crux + Dialectic Synthesis (Thesis -> Antithesis
# -> Synthesis into versioned v2/v3).

GRILL_LEDGER_NAME = "grill_ledger.json"
GRILL_REPORT_NAME = "GRILL.md"
GRILL_KINDS = ("idea", "topic", "strategy", "pitch", "architecture")
GRILL_LEVELS = ("HIGH", "MED", "LOW")
GRILL_NODE_STATUSES = ("SETTLED", "DEFERRED", "KILLED")


def _load_grill_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    return _load_named_ledger(
        state_dir, GRILL_LEDGER_NAME, "GRILL_NO_SESSION",
        "Start one: grill-open --kind strategy --thesis \"...\"",
    )


def _grill_zone(impact: str, certainty: str) -> str:
    if impact == "HIGH" and certainty == "LOW":
        return "DANGER_ZONE"
    if impact == "HIGH" and certainty == "MED":
        return "WATCH_ZONE"
    return "STANDARD"


def _grill_has_cycle(nodes: List[Dict[str, Any]], new_id: str, deps: List[str]) -> bool:
    adj: Dict[str, List[str]] = {n["id"]: list(n.get("depends_on", [])) for n in nodes}
    adj[new_id] = list(deps)
    visiting: set = set()
    visited: set = set()

    def dfs(u: str) -> bool:
        if u in visiting:
            return True
        if u in visited:
            return False
        visiting.add(u)
        for v in adj.get(u, []):
            if dfs(v):
                return True
        visiting.remove(u)
        visited.add(u)
        return False

    return any(dfs(k) for k in adj)


def cmd_grill_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / GRILL_LEDGER_NAME
    if path.exists() and not args.force:
        raise WorkbenchError("GRILL_SESSION_EXISTS",
                             f"{path} already holds a grill session. Pass --force to restart.")
    thesis = args.thesis.strip()
    if len(thesis) < 20:
        raise WorkbenchError("THESIS_TOO_SHORT",
                             "State the raw idea, topic or strategy thesis in at least 20 characters.")
    kernel = {
        "diagnosis": (args.diagnosis or "").strip() or None,
        "guiding_policy": (args.guiding_policy or "").strip() or None,
        "coherent_actions": [a.strip() for a in (args.action or []) if a.strip()],
    }
    kernel_gaps = []
    if args.kind == "strategy":
        if not kernel["diagnosis"]:
            kernel_gaps.append("missing Rumelt Diagnosis (what core obstacle/bottleneck is being solved?)")
        if not kernel["guiding_policy"]:
            kernel_gaps.append("missing Rumelt Guiding Policy (the overarching approach/guardrail)")
        if not kernel["coherent_actions"]:
            kernel_gaps.append("missing Rumelt Coherent Actions (mutually reinforcing resource-allocated steps)")
    ledger = {
        "kind": args.kind,
        "title": (args.title or thesis[:80]).strip(),
        "version": 1,
        "initial_thesis": thesis,
        "current_thesis": thesis,
        "rumelt_kernel": kernel,
        "nodes": [],
        "double_crux": None,
        "syntheses": [],
        "status": "OPEN",
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "kind": args.kind,
        "version": 1,
        "rumelt_kernel": kernel,
        "kernel_gaps": kernel_gaps,
        "next": "Map assumptions & design-tree decisions via grill-node (tag HIGH impact / LOW certainty first), then run grill-frontier.",
    }


def cmd_grill_node(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_grill_ledger(Path(args.state_dir))
    question = args.question.strip()
    if len(question) < 15:
        raise WorkbenchError("QUESTION_TOO_SHORT",
                             "State the grilling question in at least 15 characters.")
    rec = (args.recommended or "").strip()
    if args.recommended is not None and len(rec) < 10:
        raise WorkbenchError("RECOMMENDED_TOO_SHORT",
                             "A recommended answer must be at least 10 characters so 'yes' accepts something concrete.")
    deps = [d.strip() for d in (args.depends_on or []) if d.strip()]
    known_ids = {n["id"] for n in ledger["nodes"]}
    for d in deps:
        if d not in known_ids:
            raise WorkbenchError("UNKNOWN_NODE_DEPENDENCY",
                                 f"Dependency '{d}' does not exist. Known nodes: {sorted(known_ids)}")
    nid = f"N{len(ledger['nodes']) + 1}"
    if _grill_has_cycle(ledger["nodes"], nid, deps):
        raise WorkbenchError("DEPENDENCY_CYCLE", f"Adding {nid} with depends_on={deps} creates a cycle.")
    zone = _grill_zone(args.impact, args.certainty)
    node = {
        "id": nid,
        "question": question,
        "assumption": (args.assumption or "").strip() or None,
        "impact": args.impact,
        "certainty": args.certainty,
        "zone": zone,
        "depends_on": deps,
        "recommended": rec or None,
        "status": "OPEN",
        "answer": None,
        "mechanism": None,
        "created_at": utc_now_iso(),
    }
    ledger["nodes"].append(node)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "node": node,
        "danger_zone_count": sum(1 for n in ledger["nodes"] if n["zone"] == "DANGER_ZONE" and n["status"] == "OPEN"),
        "next": "grill-frontier to render the current answerable grilling round.",
    }


def _compute_grill_frontier(ledger: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[str]]:
    by_id = {n["id"]: n for n in ledger["nodes"]}
    frontier: List[Dict[str, Any]] = []
    blocked: List[Dict[str, Any]] = []
    pruned: List[str] = []
    zone_rank = {"DANGER_ZONE": 0, "WATCH_ZONE": 1, "STANDARD": 2}
    for n in ledger["nodes"]:
        if n["status"] != "OPEN":
            continue
        dep_states = [by_id[d]["status"] for d in n.get("depends_on", []) if d in by_id]
        if any(s == "KILLED" for s in dep_states):
            pruned.append(n["id"])
        elif all(s == "SETTLED" for s in dep_states):
            frontier.append(n)
        else:
            blocked.append(n)
    frontier.sort(key=lambda x: (zone_rank.get(x["zone"], 9), x["id"]))
    return frontier, blocked, pruned


def cmd_grill_frontier(args: argparse.Namespace) -> Dict[str, Any]:
    _, ledger = _load_grill_ledger(Path(args.state_dir))
    frontier, blocked, pruned = _compute_grill_frontier(ledger)
    lines: List[str] = [f"# Grilling Frontier — {ledger['title']} (v{ledger['version']})", ""]
    if not frontier:
        lines.append("Frontier is empty — all unblocked decisions are settled. Pin the Double Crux (`grill-crux`) and run `grill-synthesize`.")
    else:
        for i, n in enumerate(frontier, 1):
            lines.append(f"Q{i} [{n['id']} | {n['zone']} | impact={n['impact']} certainty={n['certainty']}]: {n['question']}")
            if n.get("assumption"):
                lines.append(f"   Assumption under test: {n['assumption']}")
            if n.get("recommended"):
                lines.append(f"   -> Recommended: {n['recommended']}")
            lines.append("")
    return {
        "status": "OK",
        "frontier_count": len(frontier),
        "blocked_count": len(blocked),
        "pruned_by_killed_dependency": pruned,
        "frontier": frontier,
        "rendered_round": "\n".join(lines),
        "next": "Ask the frontier round, then record each outcome via grill-answer --id N1 --answer ... --status SETTLED|DEFERRED|KILLED.",
    }


def cmd_grill_answer(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_grill_ledger(Path(args.state_dir))
    node = next((n for n in ledger["nodes"] if n["id"] == args.id), None)
    if not node:
        raise WorkbenchError("UNKNOWN_NODE_ID", f"Node '{args.id}' not found.")
    ans = args.answer.strip()
    if len(ans) < 10:
        raise WorkbenchError("ANSWER_TOO_SHORT", "Record a concrete answer/outcome (min 10 chars).")
    mech = (args.mechanism or "").strip()
    if args.mechanism is not None and len(mech) < 15:
        raise WorkbenchError("MECHANISM_TOO_SHORT",
                             "Explain the causal mechanism in at least 15 characters (how does this actually work?).")
    node["answer"] = ans
    node["status"] = args.status
    if mech:
        node["mechanism"] = mech
    node["answered_at"] = utc_now_iso()
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    frontier, _, _ = _compute_grill_frontier(ledger)
    return {
        "status": "OK",
        "node": node,
        "next_frontier_ids": [n["id"] for n in frontier],
        "next": "grill-frontier for the next round, or grill-crux once the frontier is empty.",
    }


def cmd_grill_crux(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_grill_ledger(Path(args.state_dir))
    belief = args.belief.strip()
    if_true = args.if_true.strip()
    if_false = args.if_false.strip()
    test = args.falsification_test.strip()
    if len(belief) < 15:
        raise WorkbenchError("CRUX_BELIEF_TOO_SHORT", "State the hinge belief in at least 15 characters.")
    if len(if_true) < 10 or len(if_false) < 10:
        raise WorkbenchError("CRUX_BRANCH_TOO_SHORT", "--if-true and --if-false each require at least 10 characters.")
    if len(test) < 15:
        raise WorkbenchError("FALSIFICATION_TEST_TOO_SHORT",
                             "Define a concrete, low-cost falsification test (min 15 chars).")
    crux = {
        "belief": belief,
        "if_true": if_true,
        "if_false": if_false,
        "falsification_test": test,
        "pinned_at": utc_now_iso(),
    }
    ledger["double_crux"] = crux
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "double_crux": crux,
        "next": "grill-synthesize to produce the dialectic v2 upgraded thesis and GRILL.md.",
    }


def cmd_grill_synthesize(args: argparse.Namespace) -> Dict[str, Any]:
    """Dialectic Synthesis (Thesis -> Antithesis -> Synthesis): produce versioned
    upgraded idea/strategy, compute mechanical readiness gate, render GRILL.md."""
    path, ledger = _load_grill_ledger(Path(args.state_dir))
    upgraded = args.upgraded_thesis.strip()
    if len(upgraded) < 30:
        raise WorkbenchError("UPGRADED_THESIS_TOO_SHORT",
                             "State the synthesized v2+ thesis in at least 30 characters.")
    what_changed = [w.strip() for w in (args.what_changed or []) if w.strip()]
    flaws = [f.strip() for f in (args.flaws_sublated or []) if f.strip()]
    risks = [r.strip() for r in (args.remaining_risk or []) if r.strip()]
    if not what_changed:
        raise WorkbenchError("CHANGES_REQUIRED",
                             "Pass at least one --what-changed showing how the idea/strategy actually evolved.")
    if not flaws:
        raise WorkbenchError("FLAWS_REQUIRED",
                             "Pass at least one --flaws-sublated naming what antithesis flaw was resolved.")

    if args.diagnosis:
        ledger["rumelt_kernel"]["diagnosis"] = args.diagnosis.strip()
    if args.guiding_policy:
        ledger["rumelt_kernel"]["guiding_policy"] = args.guiding_policy.strip()
    if args.action:
        ledger["rumelt_kernel"]["coherent_actions"] = [a.strip() for a in args.action if a.strip()]

    killed_core = [n for n in ledger["nodes"] if n["status"] == "KILLED" and n["impact"] == "HIGH"]
    open_danger = [n for n in ledger["nodes"] if n["zone"] == "DANGER_ZONE" and n["status"] in {"OPEN", "DEFERRED"}]
    has_crux = bool(ledger.get("double_crux"))

    if killed_core and not args.pivoted:
        gate = "PIVOT_OR_KILL"
        status = "FAIL"
    elif open_danger or not has_crux:
        gate = "NEEDS_ANOTHER_ROUND"
        status = "WARN"
    else:
        gate = "HARDENED"
        status = "PASS"

    new_ver = int(ledger.get("version", 1)) + 1
    synth = {
        "version": new_ver,
        "gate": gate,
        "pivoted": bool(args.pivoted),
        "upgraded_thesis": upgraded,
        "what_changed": what_changed,
        "flaws_sublated": flaws,
        "remaining_risks": risks,
        "open_danger_zone_ids": [n["id"] for n in open_danger],
        "killed_core_ids": [n["id"] for n in killed_core],
        "has_double_crux": has_crux,
        "synthesized_at": utc_now_iso(),
    }
    ledger["version"] = new_ver
    ledger["current_thesis"] = upgraded
    ledger["syntheses"].append(synth)
    ledger["updated_at"] = utc_now_iso()

    out = Path(args.output) if args.output else path.parent / GRILL_REPORT_NAME
    lines: List[str] = [
        f"# Grill & Improve Report: {ledger['title']} (v{new_ver})",
        "",
        f"- **Kind**: `{ledger['kind']}`",
        f"- **Readiness gate**: **{gate}**",
        "",
        "## Original Thesis (v1)",
        "",
        ledger["initial_thesis"],
        "",
        f"## Synthesized Thesis (v{new_ver})",
        "",
        upgraded,
        "",
    ]
    rk = ledger.get("rumelt_kernel") or {}
    if rk.get("diagnosis") or rk.get("guiding_policy") or rk.get("coherent_actions"):
        lines += ["## Rumelt Strategy Kernel", ""]
        lines.append(f"- **Diagnosis**: {rk.get('diagnosis') or '_missing_'}")
        lines.append(f"- **Guiding Policy**: {rk.get('guiding_policy') or '_missing_'}")
        lines.append("- **Coherent Actions**:")
        for act in rk.get("coherent_actions") or ["_missing_"]:
            lines.append(f"  - {act}")
        lines.append("")
    if ledger["nodes"]:
        lines += [
            "## Design Tree & Assumption Map",
            "",
            "| ID | Zone | Impact | Certainty | Status | Question | Answer |",
            "|---|---|---|---|---|---|---|",
        ]
        for n in ledger["nodes"]:
            lines.append(
                f"| {n['id']} | {n['zone']} | {n['impact']} | {n['certainty']} | {n['status']} "
                f"| {_md_cell(n['question'])} | {_md_cell(n.get('answer') or 'OPEN')} |"
            )
        lines.append("")
    crux = ledger.get("double_crux")
    if crux:
        lines += [
            "## Double Crux (Hinge Belief)",
            "",
            f"- **Belief**: {crux['belief']}",
            f"- **If true**: {crux['if_true']}",
            f"- **If false**: {crux['if_false']}",
            f"- **Fast falsification test**: {crux['falsification_test']}",
            "",
        ]
    lines += ["## Dialectic Synthesis (What Evolved)", "", "### Changes made", ""]
    for c in what_changed:
        lines.append(f"- {c}")
    lines += ["", "### Flaws sublated", ""]
    for f in flaws:
        lines.append(f"- {f}")
    if risks:
        lines += ["", "### Remaining risks to carry forward", ""]
        for r in risks:
            lines.append(f"- {r}")
    lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    save_json(path, ledger)
    return {
        "status": status,
        "gate": gate,
        "version": new_ver,
        "report": str(out),
        "open_danger_zone_ids": synth["open_danger_zone_ids"],
        "killed_core_ids": synth["killed_core_ids"],
        "has_double_crux": has_crux,
        "next": (
            "Hand hardened thesis to as-get-more-perspective (--preset idea|strategy) or as-devil-advocate."
            if gate == "HARDENED"
            else "Resolve remaining danger-zone nodes / pin Double Crux, or pivot explicitly (--pivoted)."
        ),
    }


# ---------------------------------------------- as-competing-hypotheses
# CIA Structured Analytic Technique: Analysis of Competing Hypotheses (Heuer).
# Fights confirmation bias by ranking hypotheses by LEAST INCONSISTENT evidence
# rather than confirming anecdotes, plus per-evidence diagnosticity sensitivity.

ACH_LEDGER_NAME = "ach_ledger.json"
ACH_REPORT_NAME = "ACH.md"
ACH_RELIABILITY = ("HIGH", "MED", "LOW")
ACH_REL_WEIGHT = {"HIGH": 1.5, "MED": 1.0, "LOW": 0.5}
ACH_RATINGS = ("++", "+", "0", "-", "--")
ACH_RATING_ALIASES = {
    "++": "++", "CC": "++", "cc": "++",
    "+": "+", "C": "+", "c": "+",
    "0": "0", "N": "0", "n": "0",
    "-": "-", "I": "-", "i": "-",
    "--": "--", "II": "--", "ii": "--",
}
ACH_RATING_VAL = {"++": 2, "+": 1, "0": 0, "-": -1, "--": -2}


def _load_ach_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    return _load_named_ledger(
        state_dir, ACH_LEDGER_NAME, "ACH_NO_SESSION",
        "Start one: ach-init --question \"...\" --hypothesis \"...\" --hypothesis \"...\"",
    )


def _ach_score_matrix(
    hypotheses: List[Dict[str, Any]],
    evidence: List[Dict[str, Any]],
    ratings: Dict[str, Dict[str, Any]],
    exclude_evidence_id: Optional[str] = None,
) -> List[Dict[str, Any]]:
    ev_by_id = {e["id"]: e for e in evidence}
    rows: List[Dict[str, Any]] = []
    for h in hypotheses:
        hid = h["id"]
        inconsistency = 0.0
        consistency = 0.0
        neg_count = 0
        pos_count = 0
        rated_count = 0
        for eid, e in ev_by_id.items():
            if eid == exclude_evidence_id:
                continue
            r = ratings.get(f"{eid}::{hid}")
            if not r:
                continue
            rated_count += 1
            val = ACH_RATING_VAL[r["rating"]]
            w = ACH_REL_WEIGHT[e["reliability"]]
            if val < 0:
                inconsistency += abs(val) * w
                neg_count += 1
            elif val > 0:
                consistency += val * w
                pos_count += 1
        rows.append({
            "id": hid,
            "statement": h["statement"],
            "inconsistency_penalty": round(inconsistency, 2),
            "consistency_score": round(consistency, 2),
            "inconsistent_count": neg_count,
            "consistent_count": pos_count,
            "rated_evidence_count": rated_count,
        })
    # Heuer's ACH rule: fewest inconsistencies wins; tie-break by higher consistency
    rows.sort(key=lambda r: (r["inconsistency_penalty"], -r["consistency_score"], r["id"]))
    return rows


def cmd_ach_init(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / ACH_LEDGER_NAME
    if path.exists() and not args.force:
        raise WorkbenchError("ACH_SESSION_EXISTS", f"{path} already holds an ACH matrix. Pass --force to replace.")
    question = args.question.strip()
    if len(question) < 15:
        raise WorkbenchError("QUESTION_TOO_SHORT", "State the diagnostic/strategic question in at least 15 chars.")
    hyps = [h.strip() for h in (args.hypothesis or []) if h.strip()]
    if len(hyps) < 2:
        raise WorkbenchError("NEED_TWO_HYPOTHESES",
                             "ACH requires at least 2 mutually exclusive competing hypotheses (--hypothesis, repeatable).")
    for h in hyps:
        if len(h) < 10:
            raise WorkbenchError("HYPOTHESIS_TOO_SHORT", f"Hypothesis too short (min 10 chars): '{h}'")
    ledger = {
        "question": question,
        "hypotheses": [{"id": f"H{i}", "statement": h} for i, h in enumerate(hyps, 1)],
        "evidence": [],
        "ratings": {},
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "question": question,
        "hypotheses": ledger["hypotheses"],
        "next": "Add evidence via ach-evidence, then rate EVERY evidence item across ALL hypotheses via ach-rate.",
    }


def cmd_ach_evidence(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ach_ledger(Path(args.state_dir))
    desc = args.description.strip()
    if len(desc) < 15:
        raise WorkbenchError("EVIDENCE_TOO_SHORT", "Describe the evidence item in at least 15 characters.")
    eid = f"E{len(ledger['evidence']) + 1}"
    item = {
        "id": eid,
        "description": desc,
        "reliability": args.reliability,
        "source": (args.source or "").strip() or None,
        "recorded_at": utc_now_iso(),
    }
    ledger["evidence"].append(item)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "evidence": item,
        "next": f"Rate {eid} against each hypothesis (H1..H{len(ledger['hypotheses'])}) using ach-rate --rating ++|+|0|-|--.",
    }


def cmd_ach_rate(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ach_ledger(Path(args.state_dir))
    eids = {e["id"] for e in ledger["evidence"]}
    hids = {h["id"] for h in ledger["hypotheses"]}
    if args.evidence_id not in eids:
        raise WorkbenchError("UNKNOWN_EVIDENCE_ID", f"Unknown evidence '{args.evidence_id}'. Known: {sorted(eids)}")
    if args.hypothesis_id not in hids:
        raise WorkbenchError("UNKNOWN_HYPOTHESIS_ID", f"Unknown hypothesis '{args.hypothesis_id}'. Known: {sorted(hids)}")
    raw_rating = args.rating if isinstance(args.rating, str) else ""
    norm_rating = ACH_RATING_ALIASES.get(raw_rating)
    if not norm_rating:
        raise WorkbenchError(
            "INVALID_RATING",
            f"Unknown ACH rating '{args.rating}'. Use Heuer codes CC (++) / C (+) / N (0) / I (-) / II (--).",
        )
    key = f"{args.evidence_id}::{args.hypothesis_id}"
    rec = {
        "evidence_id": args.evidence_id,
        "hypothesis_id": args.hypothesis_id,
        "rating": norm_rating,
        "note": (args.note or "").strip() or None,
        "rated_at": utc_now_iso(),
    }
    ledger["ratings"][key] = rec
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    total_cells = len(eids) * len(hids)
    return {
        "status": "OK",
        "rating": rec,
        "coverage": f"{len(ledger['ratings'])}/{total_cells} cells rated",
        "next": "ach-sensitivity once matrix is populated, then ach-report.",
    }


def cmd_ach_sensitivity(args: argparse.Namespace) -> Dict[str, Any]:
    _, ledger = _load_ach_ledger(Path(args.state_dir))
    if not ledger["evidence"]:
        raise WorkbenchError("NO_EVIDENCE", "Add and rate evidence before running sensitivity analysis.")
    baseline = _ach_score_matrix(ledger["hypotheses"], ledger["evidence"], ledger["ratings"])
    leader = baseline[0]["id"]
    items = []
    linchpins = []
    for e in ledger["evidence"]:
        eid = e["id"]
        vals = [
            ACH_RATING_VAL[ledger["ratings"][f"{eid}::{h['id']}"]["rating"]]
            for h in ledger["hypotheses"]
            if f"{eid}::{h['id']}" in ledger["ratings"]
        ]
        diag = (max(vals) - min(vals)) if len(vals) >= 2 else 0
        without = _ach_score_matrix(ledger["hypotheses"], ledger["evidence"], ledger["ratings"], exclude_evidence_id=eid)
        flips = without[0]["id"] != leader
        entry = {
            "evidence_id": eid,
            "reliability": e["reliability"],
            "diagnosticity": diag,
            "non_diagnostic": diag == 0,
            "flips_leader_if_removed": flips,
            "new_leader_if_removed": without[0]["id"] if flips else leader,
        }
        items.append(entry)
        if flips:
            linchpins.append(eid)
    items.sort(key=lambda x: (-int(x["flips_leader_if_removed"]), -x["diagnosticity"], x["evidence_id"]))
    return {
        "status": "OK",
        "leading_hypothesis": leader,
        "linchpin_evidence": linchpins,
        "evidence_sensitivity": items,
        "next": "Double-check the source reliability of linchpin_evidence items, then run ach-report.",
    }


def cmd_ach_report(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_ach_ledger(Path(args.state_dir))
    if not ledger["evidence"]:
        raise WorkbenchError("NO_EVIDENCE", "Add evidence (ach-evidence) and rate it (ach-rate) before ach-report.")
    ranking = _ach_score_matrix(ledger["hypotheses"], ledger["evidence"], ledger["ratings"])
    total_cells = len(ledger["evidence"]) * len(ledger["hypotheses"])
    unrated = total_cells - len(ledger["ratings"])
    any_inconsistent = any(r["rating"] in {"-", "--"} for r in ledger["ratings"].values())
    warnings: List[str] = []
    if not any_inconsistent:
        warnings.append(
            "CONFIRMATION_BIAS_WARNING: zero inconsistent ('-' / '--') ratings exist in the matrix. "
            "ACH works by disproving hypotheses — actively look for disconfirming evidence."
        )
    if unrated > 0:
        warnings.append(f"INCOMPLETE_MATRIX: {unrated} of {total_cells} cells are unrated.")

    out = Path(args.output) if args.output else path.parent / ACH_REPORT_NAME
    lines: List[str] = [
        f"# Analysis of Competing Hypotheses: {ledger['question']}",
        "",
        "Ranked by **least inconsistent evidence** (Heuer ACH rule — fewer disconfirmations beats more confirming anecdotes).",
        "",
        "## Ranking",
        "",
        "| Rank | Hypothesis | Inconsistency Penalty | Consistent Score | Inconsistent Items | Statement |",
        "|---:|---|---:|---:|---:|---|",
    ]
    for i, r in enumerate(ranking, 1):
        lines.append(
            f"| {i} | **{r['id']}** | {r['inconsistency_penalty']} | {r['consistency_score']} "
            f"| {r['inconsistent_count']} | {_md_cell(r['statement'])} |"
        )
    lines += ["", "## Evidence Matrix", ""]
    hids = [h["id"] for h in ledger["hypotheses"]]
    lines.append("| Evidence | Rel | " + " | ".join(hids) + " | Description |")
    lines.append("|---|---|" + "|".join(["---"] * len(hids)) + "|---|")
    for e in ledger["evidence"]:
        cells = [ledger["ratings"].get(f"{e['id']}::{hid}", {}).get("rating", "?") for hid in hids]
        lines.append(f"| {e['id']} | {e['reliability']} | " + " | ".join(cells) + f" | {_md_cell(e['description'])} |")
    if warnings:
        lines += ["", "## Warnings", ""]
        for w in warnings:
            lines.append(f"- {w}")
    lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    return {
        "status": "PASS" if not warnings else "WARN",
        "leading_hypothesis": ranking[0]["id"],
        "ranking": ranking,
        "warnings": warnings,
        "report": str(out),
        "next": "Stress-test the leading hypothesis via as-devil-advocate (--archetype research-claim|strategy) or log a prediction in as-decision-journal.",
    }


# ----------------------------------------------- as-brief-deconstructor
# Built for Serhat Akkilic's core strategic discipline at Karbonat:
# Never execute a client brief verbatim — diagnose the commercial business
# problem, sharpen the human/consumer tension (icgoru), build a cross-channel
# platform idea, and protect the Marka Takimi (Brand Team) scope boundary.

BRIEF_LEDGER_NAME = "brief_ledger.json"
BRIEF_REPORT_NAME = "CREATIVE_BRIEF.md"
BRIEF_CATEGORIES = ("fmcg", "automotive", "telecom", "electronics", "apparel", "building-furniture", "fintech", "retail", "other")
BRIEF_CHANNELS = ("ATL", "digital", "social", "ai-video", "pr", "activation", "web")
_BRIEF_CLICHE_RE = re.compile(r"(?i)\b(increase awareness|go viral|be innovative|fark[ıi]ndal[ıi]k art[ıi]r|viral olsun)\b")


def _load_brief_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    return _load_named_ledger(
        state_dir, BRIEF_LEDGER_NAME, "BRIEF_NO_SESSION",
        "Start one: brief-open --client \"...\" --brand \"...\" --raw-brief \"...\" --business-problem \"...\"",
    )


def cmd_brief_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / BRIEF_LEDGER_NAME
    if path.exists() and not args.force:
        raise WorkbenchError("BRIEF_SESSION_EXISTS", f"{path} already holds a brief. Pass --force to replace.")
    raw_brief = args.raw_brief.strip()
    biz = args.business_problem.strip()
    if len(raw_brief) < 20:
        raise WorkbenchError("RAW_BRIEF_TOO_SHORT", "Summarize the client's raw brief in at least 20 chars.")
    if len(biz) < 20:
        raise WorkbenchError("BUSINESS_PROBLEM_TOO_SHORT",
                             "Name the real commercial business problem behind the brief (min 20 chars).")
    cliches = _BRIEF_CLICHE_RE.findall(raw_brief + " " + biz)
    ledger = {
        "client": args.client.strip(),
        "brand": args.brand.strip(),
        "category": args.category,
        "raw_brief": raw_brief,
        "business_problem": biz,
        "kpi": (args.kpi or "").strip() or None,
        "budget": (args.budget or "").strip() or None,
        "deadline": (args.deadline or "").strip() or None,
        "tension": None,
        "scope": [],
        "out_of_scope": [],
        "cliches_detected": cliches,
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "client": ledger["client"],
        "brand": ledger["brand"],
        "cliches_detected": cliches,
        "next": "Run brief-tension to pin human truth, brand truth, consumer tension and platform idea.",
    }


def cmd_brief_tension(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_brief_ledger(Path(args.state_dir))
    for name, val in (
        ("human-truth", args.human_truth.strip()),
        ("brand-truth", args.brand_truth.strip()),
        ("consumer-tension", args.consumer_tension.strip()),
        ("platform-idea", args.platform_idea.strip()),
    ):
        if len(val) < 15:
            raise WorkbenchError("TENSION_FIELD_TOO_SHORT", f"--{name} needs at least 15 chars of real substance.")
    tension = {
        "human_truth": args.human_truth.strip(),
        "brand_truth": args.brand_truth.strip(),
        "consumer_tension": args.consumer_tension.strip(),
        "platform_idea": args.platform_idea.strip(),
        "single_minded_proposition": (args.smp or "").strip() or None,
        "recorded_at": utc_now_iso(),
    }
    ledger["tension"] = tension
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "tension": tension,
        "next": "Define Marka Takimi deliverables and out-of-scope boundaries via brief-scope, then run brief-check.",
    }


def cmd_brief_scope(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_brief_ledger(Path(args.state_dir))
    deliverables = [d.strip() for d in (args.deliverable or []) if d.strip()]
    channels = [c.strip() for c in (args.channel or []) if c.strip()]
    out_of_scope = [o.strip() for o in (args.out_of_scope or []) if o.strip()]
    if not deliverables:
        raise WorkbenchError("DELIVERABLES_REQUIRED", "Name at least one concrete --deliverable.")
    for ch in channels:
        if ch not in BRIEF_CHANNELS:
            raise WorkbenchError("UNKNOWN_CHANNEL", f"Unknown channel '{ch}'.", {"known": list(BRIEF_CHANNELS)})
    entry = {
        "deliverables": deliverables,
        "channels": channels,
        "brand_team": (args.brand_team or "").strip() or None,
        "retainer_fit": args.retainer_fit,
        "recorded_at": utc_now_iso(),
    }
    ledger["scope"].append(entry)
    ledger["out_of_scope"].extend(out_of_scope)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "scope_entry": entry,
        "out_of_scope_count": len(ledger["out_of_scope"]),
        "next": "Run brief-check to validate readiness for Creative Direction.",
    }


def cmd_brief_check(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_brief_ledger(Path(args.state_dir))
    missing: List[str] = []
    if not ledger.get("kpi"):
        missing.append("commercial KPI (--kpi)")
    if not ledger.get("tension"):
        missing.append("consumer tension & platform idea (brief-tension)")
    if not ledger.get("scope"):
        missing.append("deliverables & channels (brief-scope)")
    if not ledger.get("out_of_scope"):
        missing.append("explicit out-of-scope boundary (--out-of-scope) to prevent retainer creep")
    ready = len(missing) == 0
    gate = "READY_FOR_CREATIVE" if ready else "NEEDS_CLIENT_PUSHBACK"
    out = Path(args.output) if args.output else path.parent / BRIEF_REPORT_NAME
    lines = [
        f"# Deconstructed Creative Brief: {ledger['brand']} ({ledger['client']})",
        "",
        f"- **Category**: `{ledger['category']}` | **Gate**: **{gate}**",
        f"- **Commercial KPI**: {ledger.get('kpi') or '_MISSING_'} | **Budget**: {ledger.get('budget') or '_unspecified_'} | **Deadline**: {ledger.get('deadline') or '_unspecified_'}",
        "",
        "## Raw Client Ask vs. Real Business Problem",
        f"- **Client asked for**: {ledger['raw_brief']}",
        f"- **Real commercial problem**: {ledger['business_problem']}",
        "",
    ]
    t = ledger.get("tension")
    if t:
        lines += [
            "## Strategic Tension & Platform Idea",
            f"- **Human truth**: {t['human_truth']}",
            f"- **Brand truth**: {t['brand_truth']}",
            f"- **Consumer tension (İçgörü)**: {t['consumer_tension']}",
            f"- **Platform idea**: {t['platform_idea']}",
            "",
        ]
    if ledger["scope"]:
        lines += ["## Marka Takımı Scope & Boundaries", ""]
        for s in ledger["scope"]:
            lines.append(f"- Deliverables: {', '.join(s['deliverables'])} | Channels: {', '.join(s['channels'])} | Retainer fit: `{s['retainer_fit']}`")
        if ledger["out_of_scope"]:
            lines.append("- **Explicitly Out-of-Scope**: " + "; ".join(ledger["out_of_scope"]))
        lines.append("")
    if missing:
        lines += ["## Pushback Needed Before Creative Starts", ""] + [f"- Missing: {m}" for m in missing] + [""]
    out.write_text("\n".join(lines), encoding="utf-8")
    return {
        "status": "PASS" if ready else "FAIL",
        "gate": gate,
        "missing": missing,
        "cliches_detected": ledger.get("cliches_detected", []),
        "report": str(out),
        "next": "Hand to as-creative-director-review (cd-open)" if ready else "Push back to client on missing commercial/scope items before briefing creative.",
    }


# Neuro-informed Client Feedback & Revision Triage (Montoya et al. 2017 Wear-Out
# Illusion, Norton et al. 2012 IKEA Effect, Kahneman/Knutson Loss Aversion,
# Camerer Curse of Knowledge, Silberstein et al. 2020 Conceptual Closure)

_SCOPE_CREEP_RE = re.compile(
    r"(?:ek\s+(?:\d+\s+)?reels|extra\s+reels|bir\s+de\s+.*(?:reels|video|post|banner)|ayrica\s+.*(?:video|post|banner|sunum)|add\s+\d+\s+more|also\s+throw\s+in|bedelsiz|ucretsiz\s+ek)",
    re.I,
)
_WEAROUT_RE = re.compile(
    r"(?:sikildik|yiprandi|degistirelim|yenileyelim|tired\s+of\s+(?:our|this)|bored\s+with|refresh\s+(?:color|logo|jingle))",
    re.I,
)
_LOGO_CLOSER_RE = re.compile(
    r"(?:logo(?:yu)?\s*(?:buyut|bigger|end\s*card|sona)|packshot\s*(?:at\s+the\s+end|sona)|make\s+the\s+logo\s+bigger)",
    re.I,
)
_IKEA_CURSE_RE = re.compile(
    r"(?:ben\s+yazdim|my\s+(?:rewrite|edit|spouse|wife|husband)|esim|genel\s+mudur.*(?:isinmadi|begenmedi)|daha\s+dinamik|more\s+dynamic|put\s+all\s+\d+|tum\s+ozellikleri\s+ekle)",
    re.I,
)


def cmd_brief_feedback_triage(args: argparse.Namespace) -> Dict[str, Any]:
    """Triage messy client revision feedback into (1) Valid Strategic/Commercial Fix,
    (2) Biased Subjective Pushback (diagnosed with peer-reviewed neuro/cognitive bias),
    and (3) Hidden Scope Creep requiring a paid change-order addendum."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    items_raw = [x.strip() for x in (args.feedback or []) if x.strip()]
    if not items_raw:
        raise WorkbenchError("NO_FEEDBACK", "Pass at least one --feedback item to triage.")
    triaged: List[Dict[str, Any]] = []
    counts = {"VALID_STRATEGIC_FIX": 0, "SUBJECTIVE_BIAS_PUSHBACK": 0, "SCOPE_CREEP_ADDENDUM": 0}
    for idx, fb in enumerate(items_raw, 1):
        ffb = _fold(fb)
        if _SCOPE_CREEP_RE.search(ffb):
            bucket = "SCOPE_CREEP_ADDENDUM"
            bias = "Unpriced Scope Expansion"
            reframe = "Schedule A dışındaki ek prodüksiyon/adaptasyon talebi — Marka Takımı kapasitesini korumak için mini ek bütçe/zeyilname (change-order) ile planlayalım."
        elif _WEAROUT_RE.search(ffb):
            bucket = "SUBJECTIVE_BIAS_PUSHBACK"
            bias = "Wear-Out Illusion / Inverted-U Habituation (Montoya et al., 2017; Schmidt & Eisend, 2015)"
            reframe = "İç ekip yoğun maruziyetle doyuma ulaştı; tüketici ise ~8–10 aralıklı maruziyetlik akıcılık (processing fluency) eğrisinde. DBA'ları kilitleyip sadece yaratıcı uygulamayı tazeleyelim."
        elif _LOGO_CLOSER_RE.search(ffb):
            bucket = "SUBJECTIVE_BIAS_PUSHBACK"
            bias = "Loss Aversion -> Conceptual Closure Risk (Knutson et al., 2008; Silberstein et al., 2020, r=0.52)"
            reframe = "Hikâye bittikten sonra son kareye dev logo/packshot koymak sol frontal bellekte Conceptual Closure çöküşü yaratır; marka ipucunu duygusal zirvenin içine erken yerleştirmek hatırlamayı artırır."
        elif _IKEA_CURSE_RE.search(ffb):
            bucket = "SUBJECTIVE_BIAS_PUSHBACK"
            bias = "IKEA Effect + Curse of Knowledge + System 2 Confabulation (Norton et al., 2012; Camerer et al., 1989; Haidt, 2001)"
            reframe = "Ürünü içeriden çok iyi bilmek soğuk kitlede akıcılık (Reber et al., 2004) ve 2.5 sn dikkat eşiğini bozar; geri bildirimi stratejik probleme kilitleyip uygulamayı 3 sn anlaşılırlık testine göre yargılayalım."
        else:
            bucket = "VALID_STRATEGIC_FIX"
            bias = "None detected — actionable commercial/brief alignment"
            reframe = "Geçerli ticari/stratejik düzeltme: ilgili Marka Takımı (Strateji/Kreatif/Sosyal) aksiyon listesine alındı."
        counts[bucket] += 1
        triaged.append({"id": f"FB{idx}", "feedback": fb, "bucket": bucket, "cognitive_diagnosis": bias, "client_reframe": reframe})
    out = Path(args.output) if args.output else (state_dir / "FEEDBACK_TRIAGE.md")
    lines = [
        f"# Neuro-Informed Client Feedback & Revision Triage — {args.client.strip()}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Summary:** Valid Fixes: `{counts['VALID_STRATEGIC_FIX']}` · Cognitive-Bias Pushbacks: `{counts['SUBJECTIVE_BIAS_PUSHBACK']}` · Scope-Creep Addenda: `{counts['SCOPE_CREEP_ADDENDUM']}`",
        "",
        "| ID | Raw Client Feedback | Triage Bucket | Peer-Reviewed Diagnosis | Executive Client Reply / Reframe |",
        "|---|---|---|---|---|",
    ]
    for t in triaged:
        lines.append(f"| {t['id']} | {t['feedback']} | `{t['bucket']}` | {t['cognitive_diagnosis']} | {t['client_reframe']} |")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "WARN" if (counts["SCOPE_CREEP_ADDENDUM"] or counts["SUBJECTIVE_BIAS_PUSHBACK"]) else "PASS",
        "counts": counts,
        "triaged": triaged,
        "report": str(out),
    }


# ----------------------------------------- as-creative-director-review
# Built for Creative Direction at Karbonat: 6-axis campaign scoring,
# Full-Shoot vs Hybrid AI-CGI vs Zero-Set Full-AI production matrix,
# RÖK (Reklam Ozdenetim Kurulu) & AI IP/likeness pre-flight, mechanical gate.

CD_LEDGER_NAME = "cd_ledger.json"
CD_REPORT_NAME = "CD_REVIEW.md"
CD_TIERS = ("full-shoot", "hybrid-ai", "full-ai", "digital-social")
CD_RISK_LEVELS = ("LOW", "MED", "HIGH")


def _load_cd_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    return _load_named_ledger(
        state_dir, CD_LEDGER_NAME, "CD_NO_SESSION",
        "Start one: cd-open --campaign \"...\" --platform-idea \"...\" --production-tier hybrid-ai",
    )


def cmd_cd_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / CD_LEDGER_NAME
    if path.exists() and not args.force:
        raise WorkbenchError("CD_SESSION_EXISTS", f"{path} already holds a CD review. Pass --force to replace.")
    if len(args.platform_idea.strip()) < 15:
        raise WorkbenchError("PLATFORM_IDEA_TOO_SHORT", "State the campaign platform idea in at least 15 chars.")
    ledger = {
        "campaign": args.campaign.strip(),
        "brand": (args.brand or "").strip() or None,
        "platform_idea": args.platform_idea.strip(),
        "production_tier": args.production_tier,
        "target_audience": (args.target_audience or "").strip() or None,
        "routes": [],
        "production": None,
        "rok": None,
        "verdict": None,
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "campaign": ledger["campaign"],
        "production_tier": ledger["production_tier"],
        "next": "Score creative routes via cd-score, evaluate production tier via cd-production, run cd-rok-check, then cd-verdict.",
    }


def cmd_cd_score(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_cd_ledger(Path(args.state_dir))
    axes = {
        "insight_sharpness": args.insight_sharpness,
        "brand_fit": args.brand_fit,
        "scroll_stop": args.scroll_stop,
        "craft_bar": args.craft_bar,
        "commercial_pull": args.commercial_pull,
        "channel_stretch": args.channel_stretch,
    }
    for k, v in axes.items():
        if not (0 <= v <= 10):
            raise WorkbenchError("SCORE_RANGE", f"{k} must be 0..10 (got {v}).")
    # Weighted CD score: insight & craft & commercial pull carry extra weight
    weighted = round(
        (axes["insight_sharpness"] * 0.22)
        + (axes["craft_bar"] * 0.20)
        + (axes["commercial_pull"] * 0.20)
        + (axes["brand_fit"] * 0.14)
        + (axes["scroll_stop"] * 0.12)
        + (axes["channel_stretch"] * 0.12),
        2,
    )
    rid = f"CR{len(ledger['routes']) + 1}"
    flags = []
    if axes["insight_sharpness"] < 6:
        flags.append("WEAK_INSIGHT: fails human tension bar (<6)")
    if axes["craft_bar"] < 6:
        flags.append("CRAFT_BELOW_BAR: visual/copy execution not Karbonat grade (<6)")
    if args.logo_swap_failed:
        flags.append("LOGO_SWAP_FAIL: indistinguishable from competitor ads")
    route = {
        "id": rid,
        "route_name": args.route_name.strip(),
        "axes": axes,
        "weighted_score": weighted,
        "logo_swap_failed": bool(args.logo_swap_failed),
        "flags": flags,
        "note": (args.note or "").strip() or None,
        "scored_at": utc_now_iso(),
    }
    ledger["routes"].append(route)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "route": route,
        "next": "Run cd-production to validate Full-Shoot vs Hybrid AI-CGI vs Full-AI fit, then cd-rok-check.",
    }


def cmd_cd_production(args: argparse.Namespace) -> Dict[str, Any]:
    """Evaluate Karbonat's 3-tier production decision (Full-Shoot vs Hybrid AI-CGI vs Full-AI):
    AI accelerates the human idea; never use Full-AI when visual realism & brand-safety risk collide."""
    path, ledger = _load_cd_ledger(Path(args.state_dir))
    rationale = args.rationale.strip()
    if len(rationale) < 20:
        raise WorkbenchError("RATIONALE_TOO_SHORT", "Give a concrete production rationale (min 20 chars).")
    warnings = []
    if args.tier == "full-ai" and args.brand_safety_risk == "HIGH":
        warnings.append("AI_BRAND_SAFETY_MISMATCH: HIGH brand-safety risk with full-ai — consider hybrid-ai or full-shoot.")
    if args.tier == "full-ai" and args.visual_realism_need == "HIGH" and not args.product_3d_locked:
        warnings.append("REALISM_CRAFT_WARNING: HIGH visual-realism need in full-ai without --product-3d-locked (packshot distortion risk).")
    savings_pct = None
    if args.shoot_cost and args.shoot_cost > 0 and args.proposed_cost is not None:
        savings_pct = round(((args.shoot_cost - args.proposed_cost) / args.shoot_cost) * 100.0, 1)
    prod = {
        "tier": args.tier,
        "shoot_cost": args.shoot_cost,
        "proposed_cost": args.proposed_cost,
        "estimated_savings_pct": savings_pct,
        "timeline_days": args.timeline_days,
        "brand_safety_risk": args.brand_safety_risk,
        "visual_realism_need": args.visual_realism_need,
        "product_3d_locked": bool(args.product_3d_locked),
        "rationale": rationale,
        "warnings": warnings,
        "recorded_at": utc_now_iso(),
    }
    ledger["production"] = prod
    ledger["production_tier"] = args.tier
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK" if not warnings else "WARN",
        "production": prod,
        "next": "Run cd-rok-check for RÖK (Reklam Ozdenetim Kurulu) & AI IP/likeness compliance.",
    }


def cmd_cd_rok_check(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_cd_ledger(Path(args.state_dir))
    blockers = []
    if args.comparative_claim and not args.substantiation:
        blockers.append("ROK_UNSUBSTANTIATED_CLAIM: comparative or superiority claim requires verifiable --substantiation.")
    if args.regulated_category and not args.legal_review_note:
        blockers.append("ROK_REGULATED_CATEGORY: regulated category (betting/health/alcohol/kids) requires --legal-review-note.")
    if not args.ip_likeness_clear:
        blockers.append("AI_IP_LIKENESS_UNVERIFIED: music, voice, face likeness and AI training/commercial rights must be cleared (--ip-likeness-clear).")
    if getattr(args, "influencer_in_kind", False) and not getattr(args, "influencer_disclosure_verified", False):
        blockers.append("ROK_MADDE_23A_INFLUENCER_DISCLOSURE: Ticaret Bakanlığı Yönetmelik Madde 23/A requires explicit #Reklam / #Tanıtım disclosure even for in-kind gifts, codes or invites (--influencer-disclosure-verified).")
    if getattr(args, "ai_virtual_human", False) and not getattr(args, "ai_virtual_disclosure_added", False):
        blockers.append("ROK_AI_VIRTUAL_HUMAN_DISCLOSURE: AI virtual characters indistinguishable from real humans require explicit consumer disclosure (--ai-virtual-disclosure-added).")
    rok = {
        "comparative_claim": bool(args.comparative_claim),
        "substantiation": (args.substantiation or "").strip() or None,
        "regulated_category": bool(args.regulated_category),
        "legal_review_note": (args.legal_review_note or "").strip() or None,
        "ip_likeness_clear": bool(args.ip_likeness_clear),
        "ai_disclosure_needed": bool(args.ai_disclosure_needed),
        "influencer_in_kind": bool(getattr(args, "influencer_in_kind", False)),
        "influencer_disclosure_verified": bool(getattr(args, "influencer_disclosure_verified", False)),
        "ai_virtual_human": bool(getattr(args, "ai_virtual_human", False)),
        "ai_virtual_disclosure_added": bool(getattr(args, "ai_virtual_disclosure_added", False)),
        "blockers": blockers,
        "checked_at": utc_now_iso(),
    }
    ledger["rok"] = rok
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "PASS" if not blockers else "FAIL",
        "rok": rok,
        "next": "Run cd-verdict to issue GREENLIGHT / REWORK_CRAFT / KILL_CONCEPT and render CD_REVIEW.md.",
    }


def cmd_cd_verdict(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_cd_ledger(Path(args.state_dir))
    if not ledger["routes"]:
        raise WorkbenchError("NO_ROUTES_SCORED", "Score at least one creative route via cd-score before cd-verdict.")
    ranked = sorted(ledger["routes"], key=lambda r: -r["weighted_score"])
    leader = ranked[0]
    rok = ledger.get("rok")
    rok_blockers = (rok or {}).get("blockers", [])
    prod_warnings = (ledger.get("production") or {}).get("warnings", [])

    if leader["weighted_score"] < 6.0 or leader["logo_swap_failed"] or rok_blockers:
        verdict = "KILL_CONCEPT" if (leader["weighted_score"] < 6.0 or leader["logo_swap_failed"]) else "BLOCK_ROK_COMPLIANCE"
        status = "FAIL"
    elif leader["weighted_score"] < 7.5 or leader["flags"] or prod_warnings or not rok:
        verdict = "REWORK_CRAFT"
        status = "WARN"
    else:
        verdict = "GREENLIGHT"
        status = "PASS"

    out = Path(args.output) if args.output else path.parent / CD_REPORT_NAME
    lines = [
        f"# Creative Director Review: {ledger['campaign']}",
        "",
        f"- **Platform idea**: {ledger['platform_idea']}",
        f"- **Production tier**: `{ledger['production_tier']}` | **Verdict**: **{verdict}**",
        "",
        "## Scored Creative Routes",
        "",
        "| ID | Route | Weighted | Insight | Craft | Commercial | Brand Fit | Scroll-Stop | Stretch | Flags |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for r in ranked:
        ax = r["axes"]
        lines.append(
            f"| {r['id']} | {_md_cell(r['route_name'])} | **{r['weighted_score']}** "
            f"| {ax['insight_sharpness']} | {ax['craft_bar']} | {ax['commercial_pull']} "
            f"| {ax['brand_fit']} | {ax['scroll_stop']} | {ax['channel_stretch']} | {', '.join(r['flags']) or 'clean'} |"
        )
    if ledger.get("production"):
        p = ledger["production"]
        lines += [
            "",
            "## Production Decision (Shoot vs. Hybrid AI-CGI vs. Full-AI)",
            f"- **Selected tier**: `{p['tier']}` | Timeline: {p.get('timeline_days') or 'n/a'} days | Est. savings: {p.get('estimated_savings_pct') if p.get('estimated_savings_pct') is not None else 'n/a'}%",
            f"- **Rationale**: {p['rationale']}",
        ]
        for w in p.get("warnings", []):
            lines.append(f"- Warning: {w}")
    if rok:
        lines += ["", "## RÖK & Brand-Safety Pre-Flight", ""]
        lines.append(f"- IP/Likeness clear: `{rok['ip_likeness_clear']}` | AI disclosure needed: `{rok['ai_disclosure_needed']}`")
        for b in rok_blockers:
            lines.append(f"- **BLOCKER**: {b}")
    lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    ledger["verdict"] = {"verdict": verdict, "leader_route": leader["id"], "decided_at": utc_now_iso()}
    save_json(path, ledger)
    return {
        "status": status,
        "verdict": verdict,
        "leader_route": leader["id"],
        "leader_score": leader["weighted_score"],
        "rok_blockers": rok_blockers,
        "production_warnings": prod_warnings,
        "report": str(out),
    }


# ------------------------------------------------- as-agency-president
# Built for Serhat Akkilic as Agency President of Karbonat:
# Pitch Go/No-Go ROI gate, Retainer Profitability & Scope-Creep audit,
# and Marka Takimi (Brand Team) capacity & turnover protection.

AGENCY_LEDGER_NAME = "agency_ledger.json"
AGENCY_REPORT_NAME = "PRESIDENT_DESK.md"
TEAM_LOADS = ("LOW", "MED", "HIGH")


def _load_agency_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    ensure_state_dir(state_dir)
    path = state_dir / AGENCY_LEDGER_NAME
    default = {"pitches": [], "retainers": [], "brand_teams": [], "updated_at": utc_now_iso()}
    return path, load_json(path, default)


def cmd_agency_pitch_gate(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_agency_ledger(Path(args.state_dir))
    if not (0 <= args.win_prob <= 100):
        raise WorkbenchError("WIN_PROB_RANGE", "--win-prob must be 0..100.")
    if not (1 <= args.strategic_value <= 10) or not (1 <= args.chemistry <= 10):
        raise WorkbenchError("SCORE_RANGE", "--strategic-value and --chemistry must be 1..10.")
    expected_value = round(args.annual_fee * (args.win_prob / 100.0), 2)
    burn = max(1.0, float(args.pitch_cost) - float(args.spec_work_fee or 0.0))
    expected_roi = round(expected_value / burn, 2)
    flags = []
    if getattr(args, "engagement_type", "retainer") == "project":
        flags.append("KARBONAT_NO_PROJECT_PITCH_POLICY: Karbonat does not enter project-based pitches (proje bazlı çalışmalar için konkur davetlerine kesinlikle katılmıyoruz).")
    if args.invited_agencies >= 5 and (args.spec_work_fee or 0) <= 0:
        flags.append("NO_GO_SPEC_TRAP: 5+ invited agencies with zero pitch fee")
    if args.team_load == "HIGH" and expected_roi < 6.0:
        flags.append("CAPACITY_STRAIN: Marka Takimi load is HIGH without outsized pitch ROI")
    if args.chemistry <= 4:
        flags.append("LOW_CHEMISTRY: transactional client signals in brief Q&A")

    if getattr(args, "engagement_type", "retainer") == "project" or expected_roi < 3.0 or ("NO_GO_SPEC_TRAP" in " ".join(flags) and args.strategic_value < 8) or args.chemistry <= 3:
        decision = "NO_GO"
        status = "FAIL"
    elif expected_roi < 5.0 or flags:
        decision = "CONDITIONAL_GO"
        status = "WARN"
    else:
        decision = "GO"
        status = "PASS"

    pid = f"P{len(ledger['pitches']) + 1}"
    rec = {
        "id": pid,
        "client": args.client.strip(),
        "annual_fee": args.annual_fee,
        "pitch_cost": args.pitch_cost,
        "spec_work_fee": args.spec_work_fee or 0.0,
        "win_prob": args.win_prob,
        "invited_agencies": args.invited_agencies,
        "strategic_value": args.strategic_value,
        "chemistry": args.chemistry,
        "team_load": args.team_load,
        "expected_value": expected_value,
        "expected_roi": expected_roi,
        "flags": flags,
        "decision": decision,
        "evaluated_at": utc_now_iso(),
    }
    ledger["pitches"].append(rec)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": status,
        "decision": decision,
        "pitch": rec,
        "next": "Run agency-brief to update PRESIDENT_DESK.md, or hand GO pitches to as-brief-deconstructor.",
    }


def cmd_agency_retainer_health(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_agency_ledger(Path(args.state_dir))
    if args.monthly_hours_budget <= 0 or args.actual_hours <= 0:
        raise WorkbenchError("HOURS_POSITIVE", "Budget and actual hours must be > 0.")
    burn_ratio = round((args.actual_hours / args.monthly_hours_budget) * 100.0, 1)
    budget_rate = round(args.monthly_fee / args.monthly_hours_budget, 2)
    effective_rate = round(args.monthly_fee / args.actual_hours, 2)
    alerts = []
    if burn_ratio > 115.0:
        alerts.append(f"OVER_SERVICING_ALERT: burning {burn_ratio}% of budgeted hours")
    if args.team_morale <= 5:
        alerts.append(f"TURNOVER_RISK: Brand Team morale at {args.team_morale}/10")
    if len(args.scope_creep or []) >= 2:
        alerts.append(f"SCOPE_CREEP: {len(args.scope_creep)} unbilled extras logged")
    health = "CRITICAL" if (burn_ratio > 130.0 or args.team_morale <= 4) else ("WATCH" if alerts else "HEALTHY")
    rid = f"R{len(ledger['retainers']) + 1}"
    rec = {
        "id": rid,
        "client": args.client.strip(),
        "monthly_fee": args.monthly_fee,
        "monthly_hours_budget": args.monthly_hours_budget,
        "actual_hours": args.actual_hours,
        "burn_ratio_pct": burn_ratio,
        "budget_hourly_rate": budget_rate,
        "effective_hourly_rate": effective_rate,
        "scope_creep": [s.strip() for s in (args.scope_creep or []) if s.strip()],
        "team_morale": args.team_morale,
        "renewal_months": args.renewal_months,
        "alerts": alerts,
        "health": health,
        "checked_at": utc_now_iso(),
    }
    ledger["retainers"].append(rec)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "FAIL" if health == "CRITICAL" else ("WARN" if health == "WATCH" else "PASS"),
        "health": health,
        "retainer": rec,
        "next": "Run agency-team-check if burnout/turnover risk fired, then agency-brief.",
    }


def cmd_agency_team_check(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_agency_ledger(Path(args.state_dir))
    alerts = []
    if args.utilization_pct > 85:
        alerts.append(f"BURNOUT_RISK: Marka Takimi utilization at {args.utilization_pct}% (>85% threatens Karbonat low-turnover edge)")
    if len(args.brand or []) > 4:
        alerts.append(f"BRAND_FRAGMENTATION: {len(args.brand)} brands on one Marka Takimi dilutes dedicated brand memory")
    for role_lbl, val in (("strategy", args.strategy_owner), ("creative", args.creative_owner), ("account", args.account_owner)):
        if not (val or "").strip():
            alerts.append(f"MISSING_DISCIPLINE_OWNER: no dedicated {role_lbl} lead named")
    if args.burnout_signal:
        alerts.append(f"SIGNAL: {args.burnout_signal.strip()}")
    state = "AT_RISK" if (args.utilization_pct > 90 or len(alerts) >= 2) else ("WATCH" if alerts else "BALANCED")
    tid = f"MT{len(ledger['brand_teams']) + 1}"
    rec = {
        "id": tid,
        "team_name": args.team_name.strip(),
        "brands": [b.strip() for b in (args.brand or []) if b.strip()],
        "utilization_pct": args.utilization_pct,
        "owners": {
            "strategy": (args.strategy_owner or "").strip() or None,
            "creative": (args.creative_owner or "").strip() or None,
            "account": (args.account_owner or "").strip() or None,
        },
        "alerts": alerts,
        "state": state,
        "checked_at": utc_now_iso(),
    }
    ledger["brand_teams"].append(rec)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "FAIL" if state == "AT_RISK" else ("WARN" if state == "WATCH" else "PASS"),
        "state": state,
        "brand_team": rec,
        "next": "Run agency-brief to render PRESIDENT_DESK.md.",
    }


def cmd_agency_brief(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_agency_ledger(Path(args.state_dir))
    out = Path(args.output) if args.output else path.parent / AGENCY_REPORT_NAME
    lines = [
        "# Karbonat President's Desk — Executive Brief",
        "",
        "*from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
    ]
    if ledger["pitches"]:
        lines += ["## Pitch Go / No-Go Pipeline", "", "| ID | Client | Annual Fee | Win % | Exp. ROI | Decision | Flags |", "|---|---|---:|---:|---:|---|---|"]
        for p in ledger["pitches"]:
            lines.append(f"| {p['id']} | {_md_cell(p['client'])} | {p['annual_fee']} | {p['win_prob']}% | {p['expected_roi']}x | **{p['decision']}** | {', '.join(p['flags']) or 'clean'} |")
        lines.append("")
    if ledger["retainers"]:
        lines += ["## Retainer Profitability & Burn", "", "| ID | Client | Burn % | Budget Rate | Eff. Rate | Morale | Health | Alerts |", "|---|---|---:|---:|---:|---:|---|---|"]
        for r in ledger["retainers"]:
            lines.append(f"| {r['id']} | {_md_cell(r['client'])} | {r['burn_ratio_pct']}% | {r['budget_hourly_rate']} | {r['effective_hourly_rate']} | {r['team_morale']}/10 | **{r['health']}** | {', '.join(r['alerts']) or 'healthy'} |")
        lines.append("")
    if ledger["brand_teams"]:
        lines += ["## Marka Takımı (Brand Teams) Balance", "", "| ID | Team | Brands | Utilization | State | Alerts |", "|---|---|---|---:|---|---|"]
        for t in ledger["brand_teams"]:
            lines.append(f"| {t['id']} | {_md_cell(t['team_name'])} | {', '.join(t['brands'])} | {t['utilization_pct']}% | **{t['state']}** | {', '.join(t['alerts']) or 'balanced'} |")
        lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    return {
        "status": "OK",
        "pitch_count": len(ledger["pitches"]),
        "retainer_count": len(ledger["retainers"]),
        "brand_team_count": len(ledger["brand_teams"]),
        "report": str(out),
    }


# ---------------------------------------------- as-ai-visual-director
# Vendor-neutral AI visual & video direction adapted for Claude Desktop and
# Karbonat's Hybrid AI-CGI / Zero-Set Full-AI production craft:
# - Code (HTML/CSS) vs. image generation routing when text/numbers/structure must be exact
# - Reference-first rule for real people (with explicit consent/likeness clearance)
# - Canonical anchor ledger (characters, 3D packshots, locations, look-grades) for shot consistency
# - Pinned-frame video shot staging and discrete visual-accuracy QA loop.

VISUAL_LEDGER_NAME = "visual_ledger.json"
VISUAL_REPORT_NAME = "PRODUCTION_BIBLE.md"
VISUAL_ASSET_TYPES = ("photo", "illustration", "chart", "diagram", "storyboard", "ui-screen", "packshot", "video-clip")
VISUAL_ANCHOR_KINDS = ("character", "product-3d", "location", "look-grade", "prop-sheet", "turnaround-sheet")
VISUAL_ASPECT_RATIOS = ("16:9", "9:16", "1:1", "4:5", "3:2", "2:3")
_VISUAL_NEGATIVE_PROMPT_RE = re.compile(r"(?i)\b(no\s+blur|without\s+distortion|don'?t\s+include|avoid\s+extra\s+fingers|negative\s+prompt|--no\b)\b")


def _load_visual_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    ensure_state_dir(state_dir)
    path = state_dir / VISUAL_LEDGER_NAME
    default = {"anchors": [], "shots": [], "verifications": [], "updated_at": utc_now_iso()}
    return path, load_json(path, default)


def cmd_vis_route(args: argparse.Namespace) -> Dict[str, Any]:
    """Deterministic production method selector: code (HTML/CSS) vs. generative model,
    reference-first real people rule, canonical anchoring, and multi-panel storyboard pipeline."""
    asset = args.asset_type
    rules: List[str] = []
    if asset in {"chart", "diagram", "ui-screen"} or (args.exact_text_needed and asset not in {"video-clip"}):
        method = "BUILD_WITH_CODE_HTML_CSS"
        rules.append("Image models garble exact text, numbers, labels and chart geometry — build in HTML/CSS and inspect the render.")
    elif asset == "storyboard":
        method = "THREE_STAGE_STORYBOARD_PIPELINE"
        rules.append("Never generate a multi-panel storyboard in one call: (1) create canonical anchors, (2) generate & verify each panel separately, (3) assemble grid, borders and labels in HTML/CSS.")
    elif args.real_person:
        method = "REFERENCE_FIRST_IMAGE_EDIT"
        rules.append("Never use pure text-to-image for a named real person: verify identity first, use one clean consented reference image, and clear likeness rights.")
    elif asset == "video-clip":
        method = "STAGED_REFERENCE_TO_VIDEO"
        rules.append("Stage a clean composite first frame from canonical anchors before animating; pin first/last frames for transitions or seamless loops.")
    elif asset == "packshot":
        method = "LOCKED_3D_OR_REFERENCE_COMPOSITE"
        rules.append("Lock a true 3D product render or studio packshot reference so brand logos and packaging never warp.")
    else:
        method = "GENERATIVE_WITH_CANONICAL_ANCHOR" if args.recurring_subject else "GENERATIVE_SINGLE_SHOT"

    if args.recurring_subject:
        rules.append("Register a canonical anchor via vis-anchor (turnaround or prop sheet) first; derive every subsequent shot from it.")
    return {
        "status": "OK",
        "asset_type": asset,
        "recommended_method": method,
        "rules": rules,
        "next": "Register recurring subjects with vis-anchor, stage shots with vis-shot, then inspect with vis-verify.",
    }


def cmd_vis_anchor(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_visual_ledger(Path(args.state_dir))
    traits = args.fixed_traits.strip()
    if len(traits) < 20:
        raise WorkbenchError("FIXED_TRAITS_TOO_SHORT",
                             "List concrete fixed traits (min 20 chars) so every shot preserves identity, palette and proportions.")
    aid = f"A{len(ledger['anchors']) + 1}"
    anchor = {
        "id": aid,
        "name": args.name.strip(),
        "kind": args.kind,
        "fixed_traits": traits,
        "reference_note": (args.reference_note or "").strip() or None,
        "created_at": utc_now_iso(),
    }
    ledger["anchors"].append(anchor)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "anchor": anchor,
        "next": f"Cite --anchors {aid} in every vis-shot where '{anchor['name']}' reappears.",
    }


def cmd_vis_shot(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_visual_ledger(Path(args.state_dir))
    prompt = args.prompt.strip()
    if len(prompt) < 30:
        raise WorkbenchError("PROMPT_TOO_SHORT",
                             "Write natural prose shot direction (subject -> action -> setting -> style -> lighting, min 30 chars).")
    anchor_ids = [a.strip() for a in (args.anchors or "").split(",") if a.strip()]
    known = {a["id"] for a in ledger["anchors"]}
    for aid in anchor_ids:
        if aid not in known:
            raise WorkbenchError("UNKNOWN_ANCHOR_ID", f"Anchor '{aid}' not registered. Known: {sorted(known)}")
    warnings = []
    if _VISUAL_NEGATIVE_PROMPT_RE.search(prompt):
        warnings.append("NEGATIVE_PROMPT_CRUTCH: describe positively what should appear rather than negative exclusions.")
    if prompt.count(",") >= 8 and "." not in prompt:
        warnings.append("TAG_SOUP_WARNING: write 2-5 sentences of natural prose instead of comma-separated keyword tags.")
    sid = f"SH{len(ledger['shots']) + 1}"
    shot = {
        "id": sid,
        "scene": args.scene.strip(),
        "aspect_ratio": args.aspect_ratio,
        "anchors": anchor_ids,
        "prompt": prompt,
        "first_frame": (args.first_frame or "").strip() or None,
        "last_frame": (args.last_frame or "").strip() or None,
        "voice_direction": (args.voice_direction or "").strip() or None,
        "duration_sec": args.duration_sec,
        "warnings": warnings,
        "verified": False,
        "created_at": utc_now_iso(),
    }
    ledger["shots"].append(shot)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK" if not warnings else "WARN",
        "shot": shot,
        "next": f"Generate/render {sid}, inspect the actual pixels, then log vis-verify --shot-id {sid} ...",
    }


def cmd_vis_verify(args: argparse.Namespace) -> Dict[str, Any]:
    """Discrete visual-accuracy inspection loop: verify text, anatomy, brand packshot
    and cross-shot continuity before rendering PRODUCTION_BIBLE.md."""
    path, ledger = _load_visual_ledger(Path(args.state_dir))
    shot = next((s for s in ledger["shots"] if s["id"] == args.shot_id), None)
    if not shot:
        raise WorkbenchError("UNKNOWN_SHOT_ID", f"Shot '{args.shot_id}' not found.")
    defects = []
    if not args.text_accurate:
        defects.append("TEXT_OR_NUMBERS_GARBLED: rebuild exact copy/charts in HTML/CSS instead of re-prompting.")
    if not args.anatomy_clean:
        defects.append("ANATOMY_OR_ARTIFACTS: hands, faces or physics show AI distortion.")
    if not args.brand_packshot_clean:
        defects.append("PACKSHOT_DRIFT: brand logo or product proportions drifted from 3D/studio reference.")
    if not args.continuity_match:
        defects.append("CONTINUITY_DRIFT: character, wardrobe or color grade drifted from canonical anchor.")
    for extra in (args.issue or []):
        if extra.strip():
            defects.append(extra.strip())

    passed = len(defects) == 0
    shot["verified"] = passed
    shot["defects"] = defects
    ver = {
        "shot_id": shot["id"],
        "passed": passed,
        "defects": defects,
        "checked_at": utc_now_iso(),
    }
    ledger["verifications"].append(ver)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)

    out = Path(args.output) if args.output else path.parent / VISUAL_REPORT_NAME
    lines = [
        "# AI Visual & Video Production Bible",
        "",
        "*from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        "## Canonical Anchors (Identity & Packshot Lock)",
        "",
    ]
    if ledger["anchors"]:
        lines += ["| ID | Name | Kind | Fixed Traits |", "|---|---|---|---|"]
        for a in ledger["anchors"]:
            lines.append(f"| {a['id']} | {_md_cell(a['name'])} | `{a['kind']}` | {_md_cell(a['fixed_traits'])} |")
    else:
        lines.append("_No canonical anchors registered._")
    lines += ["", "## Shot List & Visual QA", ""]
    for s in ledger["shots"]:
        st = "VERIFIED" if s.get("verified") else "NEEDS_FIX"
        lines.append(f"### {s['id']} — {s['scene']} (`{s['aspect_ratio']}` | **{st}**)")
        lines.append(f"- **Anchors**: {', '.join(s['anchors']) or 'none'}")
        if s.get("first_frame") or s.get("last_frame"):
            lines.append(f"- **Pinned frames**: first=`{s.get('first_frame') or 'none'}` | last=`{s.get('last_frame') or 'none'}`")
        if s.get("voice_direction"):
            lines.append(f"- **Voice/Audio**: {s['voice_direction']}")
        lines.append(f"- **Prompt**: {s['prompt']}")
        for d in s.get("defects", []):
            lines.append(f"- **DEFECT**: {d}")
        lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    return {
        "status": "PASS" if passed else "FAIL",
        "shot_id": shot["id"],
        "defects": defects,
        "report": str(out),
    }


# ----------------------------------------------- as-pitch-deck-craft
# Claude Desktop pitch-deck & client-document architecture + ruthless Visual QA
# adapted from pptx/docx/pdf craft standards for Karbonat Agency President & CD.

DECK_LEDGER_NAME = "deck_ledger.json"
DECK_REPORT_NAME = "DECK_QA.md"
DECK_AUDIENCES = ("cmo", "procurement", "board", "creative-pitch", "retainer-review")
DECK_FORMATS = ("pptx", "pdf", "docx", "html-slides")
DECK_SLIDE_ROLES = (
    "hook", "problem", "tension", "platform-idea", "creative-routes",
    "production-tier", "commercial-impact", "marka-takimi", "timeline-fee", "cta", "appendix",
)
DECK_QA_CHECKS = (
    "overlap", "overflow", "contrast", "aspect-ratio",
    "placeholder", "margins", "alignment", "style-consistency",
)
_DECK_PLACEHOLDER_RE = re.compile(r"(?i)(\bxxxx\b|\blorem\s+ipsum\b|\bTBD\b|\bTODO\b|\{\{[A-Z0-9_]+\}\}|this\s+(page|slide)\s+layout)")


def _load_deck_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    return _load_named_ledger(
        state_dir, DECK_LEDGER_NAME, "DECK_NO_SESSION",
        "Start one: deck-init --title \"...\" --audience creative-pitch --format pptx --target-slides 15",
    )


def cmd_deck_init(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / DECK_LEDGER_NAME
    if path.exists() and not args.force:
        raise WorkbenchError("DECK_SESSION_EXISTS", f"{path} already holds a deck plan. Pass --force to replace.")
    if args.target_slides < 1 or args.target_slides > 120:
        raise WorkbenchError("INVALID_SLIDE_COUNT", "--target-slides must be between 1 and 120.")
    ledger = {
        "title": args.title.strip(),
        "audience": args.audience,
        "format": args.format,
        "target_slides": args.target_slides,
        "palette": (args.palette or "").strip() or "brand-matched high-contrast palette",
        "typography": (args.typography or "").strip() or "clean sans-serif hierarchy",
        "slides": [],
        "qa_checks": [],
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "deck": ledger["title"],
        "audience": ledger["audience"],
        "format": ledger["format"],
        "target_slides": ledger["target_slides"],
        "next": "Plan slides via deck-slide, render slides/images in Claude Desktop, then run Visual QA bug-hunt via deck-qa and deck-check.",
    }


def cmd_deck_slide(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_deck_ledger(Path(args.state_dir))
    headline = args.headline.strip()
    if len(headline) < 10:
        raise WorkbenchError("HEADLINE_TOO_SHORT", "Write an assertion headline (min 10 chars), not a one-word label.")
    warnings = []
    if args.word_count is not None and args.word_count > 65 and ledger["audience"] in {"creative-pitch", "cmo", "board"}:
        warnings.append(f"WALL_OF_TEXT_WARNING: {args.word_count} words on slide {args.number} exceeds executive pitch density (<=65 words).")
    if _DECK_PLACEHOLDER_RE.search(headline):
        warnings.append("PLACEHOLDER_IN_HEADLINE: remove placeholder text before building.")
    slide = {
        "number": args.number,
        "role": args.role,
        "headline": headline,
        "key_visual": args.key_visual.strip(),
        "word_count": args.word_count,
        "notes": (args.notes or "").strip() or None,
        "warnings": warnings,
    }
    # Replace if slide number already exists
    ledger["slides"] = [s for s in ledger["slides"] if s["number"] != args.number]
    ledger["slides"].append(slide)
    ledger["slides"].sort(key=lambda s: s["number"])
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK" if not warnings else "WARN",
        "slide": slide,
        "slide_count": len(ledger["slides"]),
        "next": "After rendering slides, run deck-qa on visual renders (assume problems exist!) and close with deck-check.",
    }


def cmd_deck_qa(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_deck_ledger(Path(args.state_dir))
    finding = (args.finding or "").strip()
    if args.status == "FAIL" and len(finding) < 10:
        raise WorkbenchError("FINDING_REQUIRED", "Describe the visual defect (min 10 chars) when logging --status FAIL.")
    entry = {
        "id": f"QA{len(ledger['qa_checks']) + 1}",
        "slide_number": args.slide_number,
        "check": args.check,
        "status": args.status,
        "finding": finding or None,
        "checked_at": utc_now_iso(),
    }
    ledger["qa_checks"].append(entry)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "qa": entry,
        "next": "Fix FAIL items, re-render, log PASS on the fixed slide/check, then run deck-check.",
    }


def cmd_deck_check(args: argparse.Namespace) -> Dict[str, Any]:
    """Mechanical deck readiness gate: checks latest QA status per (slide, check),
    scans an optional deck/text export for leftover placeholders, and renders DECK_QA.md."""
    path, ledger = _load_deck_ledger(Path(args.state_dir))
    latest_qa: Dict[Tuple[int, str], Dict[str, Any]] = {}
    for q in ledger["qa_checks"]:
        latest_qa[(q["slide_number"], q["check"])] = q
    open_fails = [q for q in latest_qa.values() if q["status"] == "FAIL"]

    placeholder_hits: List[str] = []
    if args.file:
        fp = Path(args.file)
        if not fp.is_file():
            raise WorkbenchError("FILE_NOT_FOUND", f"Deck export file not found: {fp}")
        for idx, line in enumerate(fp.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            m = _DECK_PLACEHOLDER_RE.search(line)
            if m:
                placeholder_hits.append(f"line {idx}: matched '{m.group(0)}'")

    wall_warnings = [
        f"Slide {s['number']}: {w}"
        for s in ledger["slides"] for w in s.get("warnings", [])
    ]
    if open_fails or placeholder_hits:
        gate = "BLOCKED_DEFECTS"
        status = "FAIL"
    elif not ledger["qa_checks"] or wall_warnings:
        gate = "NEEDS_VISUAL_QA"
        status = "WARN"
    else:
        gate = "READY_FOR_CLIENT"
        status = "PASS"

    out = Path(args.output) if args.output else path.parent / DECK_REPORT_NAME
    lines = [
        f"# Pitch Deck & Document QA: {ledger['title']}",
        "",
        "*from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Audience**: `{ledger['audience']}` | **Format**: `{ledger['format']}` | **Gate**: **{gate}**",
        f"- **Palette / Typography**: {ledger['palette']} · {ledger['typography']}",
        "",
        "## Slide Blueprint",
        "",
        "| # | Role | Assertion Headline | Key Visual | Words |",
        "|---:|---|---|---|---:|",
    ]
    for s in ledger["slides"]:
        lines.append(
            f"| {s['number']} | `{s['role']}` | {_md_cell(s['headline'])} "
            f"| {_md_cell(s['key_visual'])} | {s['word_count'] if s.get('word_count') is not None else 'n/a'} |"
        )
    lines += ["", "## Visual QA Findings", ""]
    if open_fails:
        for f in open_fails:
            lines.append(f"- **OPEN FAIL** Slide {f['slide_number']} [`{f['check']}`]: {f['finding']}")
    elif not ledger["qa_checks"]:
        lines.append("- **WARNING**: Zero visual QA checks logged — render slides to images and inspect before client delivery.")
    else:
        lines.append(f"- All {len(latest_qa)} visual QA checks passed on latest pass.")
    for ph in placeholder_hits:
        lines.append(f"- **PLACEHOLDER BLOCKER**: {ph}")
    for ww in wall_warnings:
        lines.append(f"- **DENSITY WARNING**: {ww}")
    lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    return {
        "status": status,
        "gate": gate,
        "open_fail_count": len(open_fails),
        "placeholder_hits": placeholder_hits,
        "wall_warnings": wall_warnings,
        "qa_checks_logged": len(ledger["qa_checks"]),
        "report": str(out),
    }


# --------------------------------------------- as-design-asset-studio
# Adapted from skillfam/skills-design-visual (design-asset-studio +
# baoyu-infographic 21x21 taxonomy + theme-factory 10 curated palettes)
# for pixel-precise HTML/CSS/SVG creative assets in Claude Desktop Artifacts.

ASSET_LEDGER_NAME = "asset_ledger.json"
ASSET_TYPES = ("social-carousel", "social-post", "poster", "infographic", "banner", "packshot-card")
ASSET_FORMATS = {
    "instagram-4x5": (1080, 1350),
    "story-9x16": (1080, 1920),
    "linkedin-16x9": (1920, 1080),
    "square-1x1": (1080, 1080),
    "poster-a3": (1754, 2480),
    "infographic-tall": (1200, 2400),
}
INFOGRAPHIC_LAYOUTS = (
    "bento-grid", "binary-comparison", "bridge", "circular-flow", "comic-strip",
    "comparison-matrix", "dashboard", "dense-modules", "funnel", "hierarchical-layers",
    "hub-spoke", "iceberg", "isometric-map", "jigsaw", "linear-progression",
    "periodic-table", "story-mountain", "structural-breakdown", "tree-branching",
    "venn-diagram", "winding-roadmap",
)
INFOGRAPHIC_STYLES = (
    "aged-academia", "bold-graphic", "chalkboard", "claymation", "corporate-memphis",
    "craft-handmade", "cyberpunk-neon", "hand-drawn-edu", "ikea-manual", "kawaii",
    "knolling", "lego-brick", "morandi-journal", "origami", "pixel-art",
    "pop-laboratory", "retro-pop-grid", "storybook-watercolor", "subway-map",
    "technical-schematic", "ui-wireframe",
)
CURATED_THEMES: Dict[str, Dict[str, Any]] = {
    "arctic-frost": {"bg": "#fafafa", "surface": "#d4e4f7", "accent": "#4a6fa5", "muted": "#c0c0c0", "text": "#1b263b", "heading_font": "DejaVu Sans, Inter, sans-serif", "body_font": "DejaVu Sans, Inter, sans-serif", "best_for": "clean tech, pharma, precision"},
    "botanical-garden": {"bg": "#f5f3ed", "surface": "#ebe6da", "accent": "#4a7c59", "muted": "#b7472a", "text": "#1f2d23", "heading_font": "Georgia, DejaVu Serif, serif", "body_font": "DejaVu Sans, sans-serif", "best_for": "food, FMCG natural, organic brands"},
    "desert-rose": {"bg": "#e8d5c4", "surface": "#f4ebe2", "accent": "#5d2e46", "muted": "#b87d6d", "text": "#2c1722", "heading_font": "FreeSans, Helvetica Neue, sans-serif", "body_font": "FreeSans, Helvetica Neue, sans-serif", "best_for": "fashion, beauty, boutique retail"},
    "forest-canopy": {"bg": "#faf9f6", "surface": "#e9ece2", "accent": "#2d4a2b", "muted": "#7d8471", "text": "#182717", "heading_font": "Georgia, FreeSerif, serif", "body_font": "FreeSans, sans-serif", "best_for": "sustainability, outdoor, wellness"},
    "golden-hour": {"bg": "#f6efe4", "surface": "#d4b896", "accent": "#f4a900", "muted": "#c1666b", "text": "#4a403a", "heading_font": "FreeSans, Helvetica Neue, sans-serif", "body_font": "FreeSans, sans-serif", "best_for": "hospitality, food, warm seasonal campaigns"},
    "midnight-galaxy": {"bg": "#2b1e3e", "surface": "#392952", "accent": "#a490c2", "muted": "#4a4e8f", "text": "#e6e6fa", "heading_font": "FreeSans, Inter, sans-serif", "body_font": "FreeSans, Inter, sans-serif", "best_for": "entertainment, luxury, creative agencies"},
    "modern-minimalist": {"bg": "#ffffff", "surface": "#f3f4f6", "accent": "#36454f", "muted": "#708090", "text": "#1a202c", "heading_font": "DejaVu Sans, Inter, sans-serif", "body_font": "DejaVu Sans, Inter, sans-serif", "best_for": "architecture, modern B2B, portfolios"},
    "ocean-depths": {"bg": "#1a2332", "surface": "#243145", "accent": "#2d8b8b", "muted": "#a8dadc", "text": "#f1faee", "heading_font": "DejaVu Sans, Inter, sans-serif", "body_font": "DejaVu Sans, Inter, sans-serif", "best_for": "corporate, finance, executive trust"},
    "sunset-boulevard": {"bg": "#fff7ec", "surface": "#fde8cf", "accent": "#e76f51", "muted": "#f4a261", "text": "#264653", "heading_font": "Helvetica Neue, Inter, sans-serif", "body_font": "Helvetica Neue, Inter, sans-serif", "best_for": "energetic consumer, social, summer campaigns"},
    "tech-innovation": {"bg": "#0f172a", "surface": "#1e293b", "accent": "#38bdf8", "muted": "#64748b", "text": "#f8fafc", "heading_font": "Inter, DejaVu Sans, sans-serif", "body_font": "Inter, DejaVu Sans, sans-serif", "best_for": "AI, SaaS, electronics, digital launches"},
    "klein-swiss-editorial": {"bg": "#f7f5ef", "surface": "#edeae0", "accent": "#0038b8", "muted": "#d8d7d2", "text": "#101010", "heading_font": "Helvetica Neue, Inter, sans-serif", "body_font": "Helvetica Neue, Inter, sans-serif", "best_for": "Karbonat high-craft Swiss poster & creative pitch decks (anti-AI-slop)"},
}


def cmd_asset_theme(args: argparse.Namespace) -> Dict[str, Any]:
    if args.list:
        return {
            "status": "OK",
            "themes": [
                {"name": k, "bg": v["bg"], "accent": v["accent"], "text": v["text"], "best_for": v["best_for"]}
                for k, v in sorted(CURATED_THEMES.items())
            ],
        }
    name = (args.theme or "klein-swiss-editorial").strip()
    if name not in CURATED_THEMES:
        raise WorkbenchError("UNKNOWN_THEME", f"Unknown theme '{name}'.", {"known": sorted(CURATED_THEMES)})
    t = CURATED_THEMES[name]
    css_vars = (
        f":root {{\n"
        f"  --bg: {t['bg']};\n"
        f"  --surface: {t['surface']};\n"
        f"  --accent: {t['accent']};\n"
        f"  --muted: {t['muted']};\n"
        f"  --text: {t['text']};\n"
        f"  --font-heading: {t['heading_font']};\n"
        f"  --font-body: {t['body_font']};\n"
        f"}}\n"
    )
    return {"status": "OK", "theme": name, "tokens": t, "css_variables": css_vars}


def cmd_asset_plan(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / ASSET_LEDGER_NAME
    ledger = load_json(path, {"assets": []})
    w, h = ASSET_FORMATS[args.format]
    theme_name = args.theme or "klein-swiss-editorial"
    if theme_name not in CURATED_THEMES:
        raise WorkbenchError("UNKNOWN_THEME", f"Unknown theme '{theme_name}'.", {"known": sorted(CURATED_THEMES)})
    aid = f"AS{len(ledger['assets']) + 1}"
    rec = {
        "id": aid,
        "title": args.title.strip(),
        "asset_type": args.asset_type,
        "format": args.format,
        "dimensions_px": {"width": w, "height": h},
        "theme": theme_name,
        "palette": CURATED_THEMES[theme_name],
        "layout": args.layout,
        "style": args.style,
        "authoring_surface": "HTML/CSS or SVG (exact pixel canvas; renderable directly in Claude Desktop Artifacts)",
        "created_at": utc_now_iso(),
    }
    ledger["assets"].append(rec)
    save_json(path, ledger)
    return {
        "status": "OK",
        "asset": rec,
        "next": f"Author self-contained HTML/CSS or SVG at {w}x{h}px using theme tokens, then run asset-check --file <output.html|svg>.",
    }


def cmd_asset_check(args: argparse.Namespace) -> Dict[str, Any]:
    fp = Path(args.file)
    if not fp.is_file():
        raise WorkbenchError("FILE_NOT_FOUND", f"Asset file not found: {fp}")
    text = fp.read_text(encoding="utf-8", errors="replace")
    issues: List[str] = []
    warnings: List[str] = []
    if _DECK_PLACEHOLDER_RE.search(text):
        issues.append("LEFTOVER_PLACEHOLDER: remove placeholder text (lorem ipsum, TBD, TODO, xxxx, {{...}}).")
    if re.search(r"https?://(?:cdn\.|unpkg\.com|fonts\.googleapis\.com)", text, re.I):
        warnings.append("EXTERNAL_CDN_DEPENDENCY: external CDN links may fail offline or inside sandboxed Claude Desktop previews — prefer self-contained inline styles/SVG.")
    if fp.suffix.lower() in {".html", ".htm"} and "<style" not in text.lower():
        warnings.append("MISSING_INLINE_STYLE: HTML visual asset should inline CSS for single-file portability.")
    if fp.suffix.lower() == ".svg" and "viewBox" not in text:
        issues.append("SVG_MISSING_VIEWBOX: add an explicit viewBox attribute so scaling preserves aspect ratio.")
    status = "FAIL" if issues else ("WARN" if warnings else "PASS")
    return {
        "status": status,
        "file": str(fp),
        "bytes": len(text.encode("utf-8")),
        "issues": issues,
        "warnings": warnings,
    }


# ----------------------------------------------- as-editorial-showcase
# Adapted from skillfam/skills-design-visual (photo-magazine +
# landing-page-scaffold + design-system-builder) for Karbonat editorial case
# studies, brand books & self-contained campaign microsites in Claude Desktop.

EDITORIAL_MODES = ("magazine-spread", "campaign-microsite")


def cmd_editorial_scaffold(args: argparse.Namespace) -> Dict[str, Any]:
    """Generate a complete, zero-dependency, self-contained single-file HTML
    editorial magazine spread or 5-section campaign microsite ready for Claude Desktop Artifacts."""
    theme_name = args.theme or "klein-swiss-editorial"
    if theme_name not in CURATED_THEMES:
        raise WorkbenchError("UNKNOWN_THEME", f"Unknown theme '{theme_name}'.", {"known": sorted(CURATED_THEMES)})
    t = CURATED_THEMES[theme_name]
    out = Path(args.output)
    if out.exists() and not args.force:
        raise WorkbenchError("FILE_EXISTS", f"{out} already exists (pass --force to overwrite).")
    title = args.title.strip()
    brand = args.brand.strip()
    tagline = args.tagline.strip()
    cta = (args.cta or "Explore the Campaign").strip()
    if args.mode == "magazine-spread":
        body_sections = f"""
  <main class="spread">
    <header class="hero-spread">
      <div class="kicker">{brand} · Editorial Showcase</div>
      <h1>{title}</h1>
      <p class="lead">{tagline}</p>
    </header>
    <section class="metrics-band" aria-label="Headline impact">
      <div class="metric"><span class="num">01</span><span class="lbl">Consumer Tension &amp; Insight</span></div>
      <div class="metric"><span class="num">02</span><span class="lbl">Platform Idea Across Channels</span></div>
      <div class="metric"><span class="num">03</span><span class="lbl">Craft &amp; Commercial Lift</span></div>
    </section>
    <section class="two-col">
      <article>
        <h2>Why does this shift the category?</h2>
        <p>Open each editorial spread with a sharp strategic question, pair bold typographic hierarchy with generous whitespace, and anchor every big number to verifiable campaign evidence.</p>
      </article>
      <aside class="callout">
        <h3>Marka Takımı Note</h3>
        <p>Designed without generic rounded card clutter — strong grid lines, disciplined palette, and full-bleed photographic framing.</p>
      </aside>
    </section>
  </main>"""
    else:
        body_sections = f"""
  <main class="microsite">
    <section class="hero">
      <div class="kicker">{brand}</div>
      <h1>{title}</h1>
      <p class="lead">{tagline}</p>
      <a class="cta-btn" href="#cta">{cta}</a>
    </section>
    <section class="proof" aria-label="Social proof">
      <div><strong>Dedicated Marka Takımı</strong><span>Integrated strategy, creative &amp; digital</span></div>
      <div><strong>3-Tier Production</strong><span>Full-Shoot · Hybrid AI-CGI · Zero-Set AI</span></div>
      <div><strong>Commercial Clarity</strong><span>Built to move real brand KPIs</span></div>
    </section>
    <section class="features">
      <div class="feat"><h2>01 / Insight</h2><p>Human consumer tension that passes the logo-swap test.</p></div>
      <div class="feat"><h2>02 / Craft</h2><p>Unmistakable art direction across ATL, digital and social.</p></div>
      <div class="feat"><h2>03 / Velocity</h2><p>AI as a creative accelerator — never a substitute for taste.</p></div>
    </section>
    <section class="cta-band" id="cta">
      <h2>Ready to put this live?</h2>
      <a class="cta-btn" href="#top">{cta}</a>
    </section>
  </main>"""

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{brand} — {title}</title>
  <style>
    :root {{
      --bg: {t['bg']}; --surface: {t['surface']}; --accent: {t['accent']};
      --muted: {t['muted']}; --text: {t['text']};
      --font-heading: {t['heading_font']}; --font-body: {t['body_font']};
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ background: var(--bg); color: var(--text); font-family: var(--font-body); line-height: 1.55; padding: 4vw 6vw; }}
    .kicker {{ text-transform: uppercase; letter-spacing: 0.14em; font-size: 0.8rem; color: var(--accent); font-weight: 700; margin-bottom: 1rem; }}
    h1 {{ font-family: var(--font-heading); font-size: clamp(2.4rem, 6vw, 5.2rem); line-height: 0.96; letter-spacing: -0.03em; max-width: 18ch; margin-bottom: 1.5rem; }}
    h2 {{ font-family: var(--font-heading); font-size: 1.5rem; margin-bottom: 0.75rem; }}
    .lead {{ font-size: 1.2rem; max-width: 56ch; opacity: 0.9; margin-bottom: 2rem; }}
    .metrics-band, .proof, .features {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 2rem; border-top: 2px solid var(--text); border-bottom: 1px solid var(--muted); padding: 2rem 0; margin: 2.5rem 0; }}
    .metric .num {{ display: block; font-size: 2.8rem; font-weight: 800; color: var(--accent); line-height: 1; margin-bottom: 0.4rem; }}
    .two-col {{ display: grid; grid-template-columns: 2fr 1fr; gap: 3rem; align-items: start; }}
    .callout {{ border-left: 4px solid var(--accent); padding-left: 1.25rem; }}
    .cta-btn {{ display: inline-block; background: var(--accent); color: var(--bg); text-decoration: none; font-weight: 700; padding: 0.9rem 1.8rem; letter-spacing: 0.04em; }}
    .cta-band {{ padding: 3rem 0 1rem; border-top: 3px solid var(--accent); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem; }}
    footer {{ margin-top: 4rem; padding-top: 1rem; border-top: 1px solid var(--muted); font-size: 0.85rem; opacity: 0.75; }}
    @media (max-width: 768px) {{ .two-col {{ grid-template-columns: 1fr; }} }}
  </style>
</head>
<body id="top">
{body_sections}
  <footer>from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!</footer>
</body>
</html>
"""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html_doc, encoding="utf-8")
    return {
        "status": "OK",
        "mode": args.mode,
        "theme": theme_name,
        "output": str(out),
        "bytes": len(html_doc.encode("utf-8")),
        "next": f"Open {out} in browser or Claude Desktop Artifact preview, customize copy/imagery, then run editorial-check --file {out}.",
    }


def cmd_editorial_check(args: argparse.Namespace) -> Dict[str, Any]:
    fp = Path(args.file)
    if not fp.is_file():
        raise WorkbenchError("FILE_NOT_FOUND", f"Editorial HTML file not found: {fp}")
    text = fp.read_text(encoding="utf-8", errors="replace")
    issues: List[str] = []
    if "<meta name=\"viewport\"" not in text and "<meta name='viewport'" not in text:
        issues.append("MISSING_VIEWPORT_META: add responsive viewport meta tag.")
    if "<style" not in text.lower():
        issues.append("MISSING_INLINED_CSS: keep CSS inlined for single-file Claude Desktop Artifact portability.")
    if "<h1" not in text.lower():
        issues.append("MISSING_H1: editorial spread or microsite must open with a clear <h1> hierarchy.")
    if _DECK_PLACEHOLDER_RE.search(text):
        issues.append("LEFTOVER_PLACEHOLDER: replace placeholder tokens before client presentation.")
    return {
        "status": "PASS" if not issues else "FAIL",
        "file": str(fp),
        "issue_count": len(issues),
        "issues": issues,
    }


# ----------------------------------------------- as-award-jury-simulator
# Official primary-source judging rubrics for Karbonat's Award Museum growth:
# Effie Türkiye (23.3/23.3/23.3/30.0%, 50/60/70 medals, strict blind-form &
# no-case-video DQ), Kristal Elma (1-2-3 >=1.80 shortlist, 60-base 70/80/90),
# Felis (4 axes + 2-min case film), and Brandverse (Deloitte >=60% + >=6.0/10).

AWARD_LEDGER_NAME = "award_ledger.json"
AWARD_PROGRAMS = ("effie", "felis", "kristal-elma", "brandverse")


def _load_award_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    path = state_dir / AWARD_LEDGER_NAME
    if not path.is_file():
        raise WorkbenchError("NO_AWARD_CASE", "Initialize an award case with award-open first.")
    return path, load_json(path, {})


def cmd_award_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / AWARD_LEDGER_NAME
    if path.is_file() and not args.force:
        raise WorkbenchError("AWARD_EXISTS", "An award case is already active (pass --force to replace).")
    ledger = {
        "campaign": args.campaign.strip(),
        "brand": args.brand.strip(),
        "program": args.program,
        "category": args.category.strip(),
        "air_dates": args.air_dates.strip(),
        "agency_name": (args.agency_name or "Karbonat").strip(),
        "evidence": [],
        "score": None,
        "audit": None,
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "program": args.program,
        "campaign": ledger["campaign"],
        "rules_reminder": (
            "EFFIE STRICT BLIND RULE: zero agency names/logos in written form and NO case-study video (raw creative samples only)."
            if args.program == "effie"
            else "Prepare verifiable commercial/brand-lift evidence (avoid vanity-only impressions) and clear originality/IP rights."
        ),
        "next": "Log sourced baseline + result metrics with award-evidence, then score via award-score and lint via award-audit.",
    }


def cmd_award_evidence(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_award_ledger(Path(args.state_dir))
    eid = f"AE{len(ledger['evidence']) + 1}"
    item = {
        "id": eid,
        "metric": args.metric.strip(),
        "baseline": (args.baseline or "").strip() or None,
        "result": args.result.strip(),
        "source": (args.source or "").strip() or None,
        "confounder": (args.confounder or "").strip() or None,
        "isolation_method": (args.isolation_method or "").strip() or None,
        "vanity_only": bool(args.vanity_only),
        "added_at": utc_now_iso(),
    }
    warnings: List[str] = []
    if not item["source"]:
        warnings.append("MISSING_SOURCE: jury will discount unsourced metrics.")
    if not item["baseline"]:
        warnings.append("MISSING_BASELINE: add pre-campaign or category baseline to prove incremental lift.")
    if item["vanity_only"]:
        warnings.append("VANITY_METRIC: pair reach/views with commercial, behavioral, or brand-lift proof.")
    ledger["evidence"].append(item)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "WARN" if warnings else "OK",
        "evidence": item,
        "evidence_count": len(ledger["evidence"]),
        "warnings": warnings,
    }


def cmd_award_score(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_award_ledger(Path(args.state_dir))
    prog = ledger["program"]
    if prog == "effie":
        vals = [args.challenge, args.insight, args.execution, args.results]
        if any(v is None for v in vals):
            raise WorkbenchError("MISSING_EFFIE_AXES",
                                 "Effie scoring requires --challenge, --insight, --execution and --results (5-100).")
        for v in vals:
            if not (5 <= v <= 100):
                raise WorkbenchError("SCORE_OUT_OF_RANGE", "Effie section scores must be 5..100.")
        weighted = round(0.233 * args.challenge + 0.233 * args.insight
                         + 0.233 * args.execution + 0.30 * args.results, 2)
        if weighted >= 70.0:
            medal = "GOLD_EFFIE"
        elif weighted >= 60.0:
            medal = "SILVER_EFFIE"
        elif weighted >= 50.0:
            medal = "BRONZE_EFFIE"
        else:
            medal = "NO_MEDAL"
        score_obj = {
            "program": "effie",
            "weights": {"challenge": 0.233, "insight": 0.233, "execution": 0.233, "results": 0.30},
            "sections": {"challenge": args.challenge, "insight": args.insight,
                         "execution": args.execution, "results": args.results},
            "weighted_score": weighted,
            "predicted_outcome": medal,
        }
    elif prog == "kristal-elma":
        if args.prejury_avg is None or args.main_score is None:
            raise WorkbenchError("MISSING_KRISTAL_SCORES",
                                 "Kristal Elma requires --prejury-avg (1.0-3.0) and --main-score (60-100).")
        if args.prejury_avg < 1.80:
            medal = "ELIMINATED_PREJURY"
        elif args.main_score >= 90:
            medal = "KRISTAL_ELMA"
        elif args.main_score >= 80:
            medal = "GUMUS_ELMA"
        elif args.main_score >= 70:
            medal = "BRONZ_ELMA"
        else:
            medal = "SHORTLIST_NO_MEDAL"
        score_obj = {
            "program": "kristal-elma",
            "prejury_avg": round(args.prejury_avg, 2),
            "prejury_cutoff": 1.80,
            "main_score": args.main_score,
            "predicted_outcome": medal,
        }
    elif prog == "brandverse":
        if args.positive_vote_pct is None or args.final_score is None:
            raise WorkbenchError("MISSING_BRANDVERSE_SCORES",
                                 "Brandverse requires --positive-vote-pct (0-100) and --final-score (1.0-10.0).")
        if args.positive_vote_pct < 60:
            medal = "ELIMINATED_PREJURY"
        elif args.final_score >= 8.5:
            medal = "GOLD_CONTENDER"
        elif args.final_score >= 6.0:
            medal = "SILVER_OR_BRONZE_CONTENDER"
        else:
            medal = "BELOW_FLOOR"
        score_obj = {
            "program": "brandverse",
            "positive_vote_pct": args.positive_vote_pct,
            "shortlist_cutoff_pct": 60,
            "final_score": round(args.final_score, 2),
            "floor": 6.0,
            "predicted_outcome": medal,
        }
    else:  # felis
        vals = [args.strategy, args.creativity, args.reach, args.results]
        if any(v is None for v in vals):
            raise WorkbenchError("MISSING_FELIS_AXES",
                                 "Felis scoring requires --strategy, --creativity, --reach and --results (0-100).")
        avg = round(sum(vals) / 4.0, 2)
        medal = "FELIS_CONTENDER" if avg >= 75 else ("SHORTLIST_RANGE" if avg >= 60 else "NEEDS_STRONGER_PROOF")
        score_obj = {
            "program": "felis",
            "note": "Illustrative 4-axis average (per-section numeric weights vary in annual Felis entry kit PDF).",
            "sections": {"strategy": args.strategy, "creativity": args.creativity,
                         "reach": args.reach, "results": args.results},
            "average_score": avg,
            "predicted_outcome": medal,
        }
    ledger["score"] = score_obj
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "OK", "score": score_obj, "next": "Run award-audit to check disqualification traps before award-pack."}


def cmd_award_audit(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_award_ledger(Path(args.state_dir))
    prog = ledger["program"]
    blockers: List[str] = []
    warnings: List[str] = []
    draft_text = ""
    word_count = 0
    if args.draft_file:
        dp = Path(args.draft_file)
        if not dp.is_file():
            raise WorkbenchError("FILE_NOT_FOUND", f"Draft file not found: {dp}")
        draft_text = dp.read_text(encoding="utf-8", errors="replace")
        word_count = len(draft_text.split())
        if args.word_limit and word_count > args.word_limit:
            blockers.append(f"WORD_LIMIT_EXCEEDED: draft has {word_count} words (limit {args.word_limit}).")
        if _DECK_PLACEHOLDER_RE.search(draft_text):
            blockers.append("LEFTOVER_PLACEHOLDER: remove TBD/TODO/lorem placeholders from submission draft.")

    ev = ledger["evidence"]
    if not ev:
        blockers.append("NO_EVIDENCE_LOGGED: log at least one sourced metric via award-evidence.")
    non_vanity = [e for e in ev if not e.get("vanity_only")]
    if ev and not non_vanity:
        blockers.append("VANITY_METRICS_ONLY: add commercial, behavioral, or brand-lift results beyond raw impressions.")

    if prog == "effie":
        if args.has_case_video:
            blockers.append("EFFIE_CASE_VIDEO_DISQUALIFICATION: Effie strictly forbids case-study videos (Vaka videosu eklemek yasaktır) — attach raw aired creative samples only.")
        if not args.has_creative_samples:
            blockers.append("EFFIE_MISSING_CREATIVE_SAMPLES: attach raw aired creative samples (--has-creative-samples).")
        agency = ledger.get("agency_name", "Karbonat")
        if draft_text and (re.search(re.escape(agency), draft_text, re.I) or re.search(r"karbonat\.com", draft_text, re.I)):
            blockers.append(f"EFFIE_BLIND_LEAK: agency identifier '{agency}' detected in written form — strict blind judging triggers automatic disqualification.")
        if ev and any(not e.get("source") for e in ev):
            blockers.append("EFFIE_MISSING_SOURCE: every Effie stat/result must cite a verifiable source.")
        if ev and not any(e.get("baseline") for e in ev):
            blockers.append("EFFIE_NO_BASELINE: at least one result must show pre-campaign/organic baseline.")
        if ev and not any(e.get("confounder") and e.get("isolation_method") for e in ev):
            blockers.append("EFFIE_UNADDRESSED_CONFOUNDER: address Other Marketing / External Factors (price, distribution, seasonality) with an isolation method.")
    elif prog == "felis":
        if not args.has_case_video:
            blockers.append("FELIS_CASE_FILM_MISSING: Felis relies on a concise Case Film (Problem -> Insight -> Idea -> Craft -> Results) (--has-case-video).")
    elif prog in {"kristal-elma", "brandverse"}:
        if not args.originality_cleared:
            blockers.append("ORIGINALITY_CLEARANCE_REQUIRED: verify zero prior-art clash and IP/music/AI rights before Askı / Originality Committee review (--originality-cleared).")
        if not args.has_case_video:
            warnings.append("RECOMMEND_CASE_FILM: a tight 90-120s case film dramatically improves jury comprehension.")

    gate = "SUBMISSION_READY" if not blockers else "DISQUALIFICATION_RISK"
    audit = {
        "gate": gate,
        "word_count": word_count,
        "blockers": blockers,
        "warnings": warnings,
        "checked_at": utc_now_iso(),
    }
    ledger["audit"] = audit
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "PASS" if not blockers else "FAIL",
        "program": prog,
        "gate": gate,
        "audit": audit,
        "next": "Run award-pack to render AWARD_CASE.md once blockers are cleared.",
    }


def cmd_award_pack(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_award_ledger(Path(args.state_dir))
    state_dir = Path(args.state_dir)
    out = Path(args.output) if args.output else (state_dir / "AWARD_CASE.md")
    prog = ledger["program"]
    sc = ledger.get("score") or {}
    au = ledger.get("audit") or {}
    lines = [
        f"# Award Case Blueprint — {ledger['brand']} · {ledger['campaign']} ({prog.upper()})",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Program:** `{prog}` | **Category:** {ledger['category']} | **Air Dates:** {ledger['air_dates']}",
        f"- **Predicted Jury Outcome:** `{sc.get('predicted_outcome', 'UNSCORED')}`",
        f"- **Compliance Gate:** `{au.get('gate', 'UNAUDITED')}`",
        "",
        "## Verified Evidence Table (Baseline · Result · Source · Confounder Isolation)",
        "",
        "| ID | Metric | Baseline | Result | Source | Confounder Isolation |",
        "|---|---|---|---|---|---|",
    ]
    for e in ledger["evidence"]:
        iso = f"{e['confounder']} → {e['isolation_method']}" if e.get("confounder") else "—"
        lines.append(f"| {e['id']} | {e['metric']} | {e.get('baseline') or '—'} | {e['result']} | {e.get('source') or 'MISSING'} | {iso} |")
    if prog == "effie":
        lines += [
            "",
            "## Effie Blind 4-Section Architecture (23.3% / 23.3% / 23.3% / 30.0%)",
            "1. **Challenge, Context & Objectives (23.3%):** Category difficulty, exact SMART baselines, why this was genuinely hard.",
            "2. **Insights & Strategic Idea (23.3%):** Human/consumer tension + single strategic leap that unlocked the problem.",
            "3. **Bringing the Idea to Life (23.3%):** Integrated channel choreography across ATL, digital, social & hybrid AI — **attach raw aired samples only (NO case video, ZERO agency names/logos)**.",
            "4. **Results & Confounder Isolation (30.0%):** Incremental commercial/brand lift vs. baseline + explicit proof ruling out price promos, distribution spikes, or seasonality.",
        ]
    else:
        lines += [
            "",
            "## 2-Minute Jury Case-Film Script Arc (00:00–02:00)",
            "- **00:00–00:20 — The Commercial Tension:** Open with the raw cultural/category problem in 2 punchy visual sentences.",
            "- **00:20–00:45 — The Insight & Creative Leap:** State the human truth and reveal the core platform idea cleanly.",
            "- **00:45–01:25 — Execution & Craft:** Show real aired executions, craft highlights, and channel ecosystem (no hype adjectives).",
            "- **01:25–02:00 — Hard Business Proof:** Land the top 3 sourced baseline-to-result lifts and close cleanly on brand impact.",
        ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "FAIL" if au.get("blockers") else "PASS",
        "gate": au.get("gate", "UNAUDITED"),
        "report": str(out),
        "predicted_outcome": sc.get("predicted_outcome", "UNSCORED"),
    }


# ----------------------------------------------- as-brand-strategy-architect
# Dr. Serhat Akkılıç's Head of Strategy Desk: Ehrenberg-Bass Category Entry
# Points (CEPs) + Jenni Romaniuk's Distinctive Brand Assets (Fame x Uniqueness)
# mapped across Karbonat's 4 real service pillars.

STRAT_LEDGER_NAME = "brand_strategy_ledger.json"
CEP_CUES = ("when", "where", "why", "with-whom")
CEP_TIERS = ("CORE", "GROWTH", "DEFEND")
DBA_TYPES = ("color", "sonic", "character", "tagline", "shape", "pack", "typography")
DBA_ACTIONS = ("keep", "invest", "retire")
STRATEGY_CLICHES = (
    "kaliteli", "güvenilir", "yenilikçi", "müşteri odaklı", "lider marka", "en iyisi",
    "innovative", "trusted", "world-class", "customer-centric", "best-in-class",
)


def _load_strat_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    path = state_dir / STRAT_LEDGER_NAME
    if not path.is_file():
        raise WorkbenchError("NO_BRAND_STRATEGY", "Initialize a brand strategy with strat-open first.")
    return path, load_json(path, {})


def cmd_strat_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / STRAT_LEDGER_NAME
    if path.is_file() and not args.force:
        raise WorkbenchError("STRATEGY_EXISTS", "A brand strategy is already open (pass --force to replace).")
    ledger = {
        "brand": args.brand.strip(),
        "category": args.category.strip(),
        "market": (args.market or "Turkey").strip(),
        "business_ambition": args.business_ambition.strip(),
        "current_perception": args.current_perception.strip(),
        "desired_territory": args.desired_territory.strip(),
        "ceps": [],
        "dbas": [],
        "architecture": None,
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "brand": ledger["brand"],
        "next": "Map >=3 Category Entry Points (strat-cep) and audit >=2 Distinctive Brand Assets (strat-dba) before strat-architecture.",
    }


def cmd_strat_cep(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_strat_ledger(Path(args.state_dir))
    if not (0 <= args.brand_link_pct <= 100):
        raise WorkbenchError("INVALID_PCT", "--brand-link-pct must be 0..100.")
    cid = f"CEP{len(ledger['ceps']) + 1}"
    item = {
        "id": cid,
        "situation": args.situation.strip(),
        "cue_type": args.cue_type,
        "category_size": args.category_size,
        "brand_link_pct": args.brand_link_pct,
        "rival_owner": (args.rival_owner or "uncontested").strip(),
        "priority_tier": args.priority_tier,
    }
    ledger["ceps"].append(item)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "OK", "cep": item, "cep_count": len(ledger["ceps"])}


def cmd_strat_dba(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_strat_ledger(Path(args.state_dir))
    if not (0 <= args.fame_pct <= 100) or not (0 <= args.uniqueness_pct <= 100):
        raise WorkbenchError("INVALID_PCT", "--fame-pct and --uniqueness-pct must be 0..100.")
    if args.fame_pct >= 50 and args.uniqueness_pct >= 50:
        quadrant = "USE_OR_LOSE"
    elif args.fame_pct < 50 and args.uniqueness_pct >= 50:
        quadrant = "INVEST_TO_BUILD"
    elif args.fame_pct >= 50 and args.uniqueness_pct < 50:
        quadrant = "AVOID_OR_TEST"
    else:
        quadrant = "IGNORE_OR_DROP"
    action = args.proposed_action or ("keep" if quadrant == "USE_OR_LOSE" else "invest")
    trap = (quadrant == "USE_OR_LOSE" and action == "retire")
    did = f"DBA{len(ledger['dbas']) + 1}"
    item = {
        "id": did,
        "asset": args.asset.strip(),
        "asset_type": args.asset_type,
        "fame_pct": args.fame_pct,
        "uniqueness_pct": args.uniqueness_pct,
        "quadrant": quadrant,
        "proposed_action": action,
        "premature_rebrand_trap": trap,
    }
    ledger["dbas"].append(item)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "WARN" if trap or quadrant == "AVOID_OR_TEST" else "OK",
        "dba": item,
        "warning": (
            "PREMATURE_REBRAND_TRAP: retiring a USE_OR_LOSE distinctive asset destroys mental availability."
            if trap else (
                "COMPETITOR_ATTRIBUTION_RISK: AVOID_OR_TEST asset has high fame but low uniqueness."
                if quadrant == "AVOID_OR_TEST" else None
            )
        ),
    }


def cmd_strat_architecture(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_strat_ledger(Path(args.state_dir))
    folded_pos = _fold(args.positioning_statement)
    cliches = [c for c in STRATEGY_CLICHES if _fold(c) in folded_pos]
    arch = {
        "positioning_statement": args.positioning_statement.strip(),
        "cultural_tension": args.cultural_tension.strip(),
        "pillars": {
            "marka_stratejisi": args.pillar_strategy.strip(),
            "entegre_iletisim": args.pillar_imc.strip(),
            "reklam_filmi_kampanya": args.pillar_film.strip(),
            "sosyal_medya_ai": args.pillar_social_ai.strip(),
        },
        "cliches_detected": cliches,
        "updated_at": utc_now_iso(),
    }
    ledger["architecture"] = arch
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "WARN" if cliches else "OK",
        "architecture": arch,
        "next": "Run strat-check to validate CEP/DBA rigor and render BRAND_ARCHITECTURE.md.",
    }


def cmd_strat_check(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_strat_ledger(Path(args.state_dir))
    state_dir = Path(args.state_dir)
    out = Path(args.output) if args.output else (state_dir / "BRAND_ARCHITECTURE.md")
    blockers: List[str] = []
    warnings: List[str] = []
    ceps = ledger["ceps"]
    dbas = ledger["dbas"]
    arch = ledger.get("architecture")

    if len(ceps) < 3:
        blockers.append(f"INSUFFICIENT_CEPS: map at least 3 Category Entry Points (have {len(ceps)}).")
    if not any(c["priority_tier"] == "GROWTH" for c in ceps):
        blockers.append("NO_GROWTH_CEP: nominate at least one GROWTH whitespace buying situation.")
    if len(dbas) < 2:
        blockers.append(f"INSUFFICIENT_DBAS: audit at least 2 Distinctive Brand Assets on Fame x Uniqueness (have {len(dbas)}).")
    if dbas and not any(d["quadrant"] in {"USE_OR_LOSE", "INVEST_TO_BUILD"} for d in dbas):
        blockers.append("NO_OWNABLE_DBA: brand lacks any high-uniqueness asset; add an INVEST_TO_BUILD asset plan.")
    traps = [d["asset"] for d in dbas if d.get("premature_rebrand_trap")]
    if traps:
        blockers.append(f"PREMATURE_REBRAND_TRAP: refusing to silently retire USE_OR_LOSE asset(s): {', '.join(traps)}.")
    if not arch:
        blockers.append("MISSING_ARCHITECTURE: map positioning across Karbonat's 4 pillars via strat-architecture.")
    elif len(arch.get("cliches_detected", [])) >= 2:
        blockers.append(f"HOLLOW_POSITIONING_CLICHES: replace generic buzzwords ({', '.join(arch['cliches_detected'])}) with sharp category contrast.")
    elif arch and arch.get("cliches_detected"):
        warnings.append(f"Buzzword watch: {', '.join(arch['cliches_detected'])} — back with concrete proof.")

    gate = "BOARDROOM_READY" if not blockers else "STRATEGY_NEEDS_SHARPENING"
    lines = [
        f"# Brand Strategy Architecture — {ledger['brand']} ({ledger['category']} · {ledger['market']})",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Head of Strategy Gate:** `{gate}`",
        f"- **Business Ambition:** {ledger['business_ambition']}",
        f"- **Perception Shift:** {ledger['current_perception']} → **{ledger['desired_territory']}**",
        "",
        "## Category Entry Points (Mental Availability Map)",
        "| ID | Buying Situation | Cue | Size | Brand Link % | Rival Owner | Tier |",
        "|---|---|---|---|---|---|---|",
    ]
    for c in ceps:
        lines.append(f"| {c['id']} | {c['situation']} | {c['cue_type']} | {c['category_size']} | {c['brand_link_pct']}% | {c['rival_owner']} | **{c['priority_tier']}** |")
    lines += [
        "",
        "## Distinctive Brand Assets (Jenni Romaniuk Fame × Uniqueness Grid)",
        "| ID | Asset | Type | Fame % | Uniqueness % | Quadrant | Action |",
        "|---|---|---|---|---|---|---|",
    ]
    for d in dbas:
        lines.append(f"| {d['id']} | {d['asset']} | {d['asset_type']} | {d['fame_pct']}% | {d['uniqueness_pct']}% | `{d['quadrant']}` | {d['proposed_action']} |")
    if arch:
        lines += [
            "",
            "## Karbonat 4-Pillar Communication Architecture",
            f"- **Positioning Territory:** {arch['positioning_statement']}",
            f"- **Cultural Tension:** {arch['cultural_tension']}",
            f"- **1. Marka Stratejisi & Konumlandırma:** {arch['pillars']['marka_stratejisi']}",
            f"- **2. Entegre Pazarlama İletişimi:** {arch['pillars']['entegre_iletisim']}",
            f"- **3. Reklam Filmi & Kampanya:** {arch['pillars']['reklam_filmi_kampanya']}",
            f"- **4. Sosyal Medya & AI İçerik:** {arch['pillars']['sosyal_medya_ai']}",
        ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "PASS" if not blockers else "FAIL",
        "gate": gate,
        "blockers": blockers,
        "warnings": warnings,
        "report": str(out),
    }


# Persistent Local Brand Brain (Hebbian Associative Memory — Chen et al., 2015 JMR;
# Keller 1993; Romaniuk 2018): preserves Marka Takımı institutional memory across sessions.

BRAND_BRAIN_DIR = "brand_brains"


def _brand_slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", _fold(name)).strip("-") or "brand"


def cmd_brand_init(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    bdir = state_dir / BRAND_BRAIN_DIR
    bdir.mkdir(parents=True, exist_ok=True)
    slug = _brand_slug(args.brand)
    path = bdir / f"{slug}.json"
    if path.is_file() and not args.force:
        raise WorkbenchError("BRAND_BRAIN_EXISTS", f"Brand Brain for '{args.brand}' already exists (pass --force to overwrite).")
    profile = {
        "brand": args.brand.strip(),
        "slug": slug,
        "category": args.category.strip(),
        "voice_tone": args.voice_tone.strip(),
        "locked_dbas": [x.strip() for x in (args.dba or []) if x.strip()],
        "banned_cliches": [x.strip() for x in (args.ban_cliche or []) if x.strip()],
        "real_verbatims": [x.strip() for x in (args.verbatim or []) if x.strip()],
        "rok_sensitivities": [x.strip() for x in (args.rok_note or []) if x.strip()],
        "history": [],
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, profile)
    return {
        "status": "OK",
        "brand": profile["brand"],
        "slug": slug,
        "path": str(path),
        "hebbian_note": "Persistent Brand Brain locks associative memory weights (Chen et al., 2015 JMR) so Marka Takımı never resets consumer mental structures.",
    }


def cmd_brand_load(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    bdir = state_dir / BRAND_BRAIN_DIR
    if args.list:
        files = sorted(bdir.glob("*.json")) if bdir.is_dir() else []
        return {"status": "OK", "brands": [load_json(f, {}).get("brand", f.stem) for f in files]}
    if not args.brand:
        raise WorkbenchError("MISSING_BRAND", "Specify --brand NAME or --list.")
    path = bdir / f"{_brand_slug(args.brand)}.json"
    if not path.is_file():
        raise WorkbenchError("BRAND_NOT_FOUND", f"No Brand Brain found for '{args.brand}'. Create one via brand-init.")
    profile = load_json(path, {})
    return {"status": "OK", "profile": profile}


def cmd_brand_log_win(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / BRAND_BRAIN_DIR / f"{_brand_slug(args.brand)}.json"
    if not path.is_file():
        raise WorkbenchError("BRAND_NOT_FOUND", f"No Brand Brain found for '{args.brand}'. Create one via brand-init.")
    profile = load_json(path, {})
    entry = {
        "id": f"H{len(profile.get('history', [])) + 1}",
        "campaign": args.campaign.strip(),
        "outcome": args.outcome,
        "lesson": args.lesson.strip(),
        "metric": (args.metric or "").strip() or None,
        "logged_at": utc_now_iso(),
    }
    profile.setdefault("history", []).append(entry)
    profile["updated_at"] = utc_now_iso()
    save_json(path, profile)
    return {"status": "OK", "brand": profile["brand"], "entry": entry, "history_count": len(profile["history"])}


# ----------------------------------------------- as-newbiz-chemistry-radar
# Proactive outbound CMO chemistry & verified Karbonat Ödül Müzesi matcher
# (189 awards across 30 brands: 38 Felis, 24 Kristal Elma, 10 Brandverse, 2 Effie).

NEWBIZ_LEDGER_NAME = "newbiz_ledger.json"
NEWBIZ_NEEDS = ("integrated", "brand-strategy", "ai-production", "audio-radio", "social-growth", "low-budget-impact")

KARBONAT_PROOF_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "KP1", "brand": "PizzaLazza", "campaign": "Kıran Kırana Mücadele",
        "categories": ["qsr", "food", "retail", "gaming", "fmcg"],
        "needs": ["low-budget-impact", "social-growth", "integrated"],
        "awards": "Altın Felis (Digital & Mobile), Brandverse Gold (Mobile-First) & Silver (Branded Games), IMA Gold (Low-Budget Digital)",
        "proof_angle": "Outsized digital & mobile engagement on disciplined media budgets.",
    },
    {
        "id": "KP2", "brand": "Nestlé SMA", "campaign": "Ninni Haberler & Uyuyan Oyuncaklar",
        "categories": ["healthcare", "baby", "fmcg", "parenting", "wellness"],
        "needs": ["ai-production", "brand-strategy", "integrated"],
        "awards": "Altın Felis (Healthcare & Wellness + Print/Publishing), IMA Gold (Digital Health)",
        "proof_angle": "Human-empathy AI & regulated-category creative rigor that wins juries and parents.",
    },
    {
        "id": "KP3", "brand": "Pimapen", "campaign": "Şehri Sessize Alın",
        "categories": ["durables", "home", "construction", "b2c"],
        "needs": ["audio-radio", "brand-strategy", "integrated"],
        "awards": "2× Gümüş Kristal Elma (Radio & Audio), IMA Gold (Radio/Digital Audio)",
        "proof_angle": "Turning a functional product benefit (acoustic insulation) into memorable craft.",
    },
    {
        "id": "KP4", "brand": "Subway", "campaign": "Cocolimo / Aşkımızın Meyvesi",
        "categories": ["qsr", "food", "retail", "youth"],
        "needs": ["ai-production", "social-growth"],
        "awards": "2× IMA Gold (Social Media / Multi-Platform AI Series)",
        "proof_angle": "High-velocity AI-native TikTok/Instagram storytelling without losing brand distinctiveness.",
    },
    {
        "id": "KP5", "brand": "Yerim", "campaign": "Karışan Yemekler",
        "categories": ["delivery", "food", "app", "tech"],
        "needs": ["ai-production", "low-budget-impact"],
        "awards": "IMA Gold (AI Creative Design)",
        "proof_angle": "Turning a real consumer pain point into award-winning AI visual craft.",
    },
    {
        "id": "KP6", "brand": "Pierre Cardin", "campaign": "Her Mevsim Yenilen",
        "categories": ["fashion", "apparel", "retail", "lifestyle"],
        "needs": ["integrated", "brand-strategy"],
        "awards": "Full-funnel ATL, digital & OOH flagship seasonal platform",
        "proof_angle": "One unified Marka Takımı running TV film, digital, and OOH under a single idea.",
    },
    {
        "id": "KP7", "brand": "Fakir Hausgeräte", "campaign": "İlk Kelimemiz, Annemiz",
        "categories": ["appliances", "durables", "electronics", "home"],
        "needs": ["brand-strategy", "integrated"],
        "awards": "Emotion-led integrated seasonal campaign breaking category clichés",
        "proof_angle": "Replacing feature-spec appliance clichés with sharp Turkish human truth.",
    },
    {
        "id": "KP8", "brand": "Nesine", "campaign": "Bahsin Adı Nesine",
        "categories": ["sports", "betting", "fintech", "app", "regulated"],
        "needs": ["integrated", "social-growth", "brand-strategy"],
        "awards": "Long-term category-leader brand platform under strict regulatory guardrails",
        "proof_angle": "Sustained cultural relevance & fast-turnaround Marka Takımı velocity.",
    },
]


def _load_newbiz_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    path = state_dir / NEWBIZ_LEDGER_NAME
    if not path.is_file():
        raise WorkbenchError("NO_NEWBIZ_SCAN", "Start with biz-scan first.")
    return path, load_json(path, {})


def cmd_biz_scan(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / NEWBIZ_LEDGER_NAME
    if path.is_file() and not args.force:
        raise WorkbenchError("NEWBIZ_EXISTS", "A new-business target is already active (pass --force to replace).")
    ledger = {
        "prospect": args.prospect.strip(),
        "category": args.category.strip(),
        "cmo_name": (args.cmo_name or "CMO / Marketing Director").strip(),
        "rival_cliche": args.rival_cliche.strip(),
        "whitespace_angle": args.whitespace_angle.strip(),
        "trigger_event": args.trigger_event.strip(),
        "matched_proofs": [],
        "chemistry": None,
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "prospect": ledger["prospect"],
        "next": "Match verified Karbonat Ödül Müzesi proof points with biz-proof-match, then stage biz-chemistry.",
    }


def cmd_biz_proof_match(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_newbiz_ledger(Path(args.state_dir))
    cat_q = _fold(args.category or ledger["category"])
    need = args.need
    scored: List[Tuple[int, Dict[str, Any]]] = []
    for item in KARBONAT_PROOF_CATALOG:
        score = 0
        if need in item["needs"]:
            score += 3
        if any(c in cat_q or cat_q in c for c in item["categories"]):
            score += 2
        if score > 0:
            scored.append((score, item))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    top = [x[1] for x in scored[:3]] or KARBONAT_PROOF_CATALOG[:2]
    ledger["matched_proofs"] = top
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "museum_summary": "189 awards across 30 brands (38 Felis, 24 Kristal Elma, 10 Brandverse, 2 Effie, IMA Golds)",
        "matched_count": len(top),
        "matched_proofs": top,
    }


def cmd_biz_chemistry(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_newbiz_ledger(Path(args.state_dir))
    blockers: List[str] = []
    if args.includes_free_creative_concepts:
        blockers.append("FREE_SPEC_TRAP_BLOCKED: Chemistry meetings sell diagnostic sharpness, strategic provocation & Marka Takımı stability — never give away unpaid campaign scripts.")
    chem = {
        "meeting_goal": args.meeting_goal.strip(),
        "provocation_question": args.provocation_question.strip(),
        "marka_takimi_pitch": args.marka_takimi_pitch.strip(),
        "no_free_spec_boundary": args.no_free_spec_boundary.strip(),
        "includes_free_creative_concepts": bool(args.includes_free_creative_concepts),
        "blockers": blockers,
        "updated_at": utc_now_iso(),
    }
    ledger["chemistry"] = chem
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "FAIL" if blockers else "PASS",
        "chemistry": chem,
        "next": "Run biz-door-opener to generate the 1-page CMO_DOOR_OPENER.md brief.",
    }


def cmd_biz_door_opener(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_newbiz_ledger(Path(args.state_dir))
    state_dir = Path(args.state_dir)
    out = Path(args.output) if args.output else (state_dir / "CMO_DOOR_OPENER.md")
    chem = ledger.get("chemistry") or {}
    if chem.get("blockers"):
        return {
            "status": "FAIL",
            "gate": "FREE_SPEC_TRAP_BLOCKED",
            "blockers": chem["blockers"],
        }
    lines = [
        f"# 1-Page CMO Door-Opener — {ledger['prospect']} ({ledger['category']})",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Prepared for:** {ledger['cmo_name']} | **Trigger:** {ledger['trigger_event']}",
        f"- **Category Sea of Sameness:** {ledger['rival_cliche']}",
        f"- **Karbonat Whitespace Thesis:** {ledger['whitespace_angle']}",
        "",
        "## Verified Karbonat Ödül Müzesi Proof Points (189 Awards · 30 Brands)",
    ]
    for p in ledger["matched_proofs"]:
        lines.append(f"- **{p['brand']} — \"{p['campaign']}\"** ({p['awards']}): {p['proof_angle']}")
    if chem:
        lines += [
            "",
            "## 30-Minute Chemistry Meeting Architecture (Zero Unpaid Spec)",
            f"- **Meeting Goal:** {chem['meeting_goal']}",
            f"- **Opening Provocation Question:** {chem['provocation_question']}",
            f"- **Why Karbonat's Marka Takımı Wins:** {chem['marka_takimi_pitch']}",
            f"- **Anti-Free-Spec Boundary:** {chem['no_free_spec_boundary']}",
        ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "PASS",
        "gate": "READY_FOR_CMO_OUTREACH",
        "report": str(out),
        "matched_proof_ids": [p["id"] for p in ledger["matched_proofs"]],
    }


# ----------------------------------------------- as-cfo-effectiveness-lab
# Grounded in IPA / Les Binet & Peter Field (Effectiveness in Context, eSOV),
# Ehrenberg-Bass (When Brands Go Dark -16%/-25%/-36%), and System1 / Orlando Wood
# (Star/Spike/Brand Fluency + Right-Brain vs Left-Brain "Cost of Dull" audit).

EFF_LEDGER_NAME = "effectiveness_ledger.json"

IPA_SPLITS: Dict[str, Dict[str, Any]] = {
    "finance": {"brand": 80, "activation": 20, "source": "IPA Effectiveness in Context (2018)",
                "note": "High trust & frictionless digital lead capture; most over-activated sector in practice."},
    "online-subscription": {"brand": 74, "activation": 26, "source": "IPA Effectiveness in Context (2018)",
                            "note": "Digital paradox: frictionless PPC starves future demand unless heavily balanced with brand building."},
    "leader": {"brand": 72, "activation": 28, "source": "IPA Effectiveness in Context (2018, Fig. 67)",
               "note": "Market leaders need heavier broad-reach memory reinforcement to defend share."},
    "durables": {"brand": 69, "activation": 31, "source": "IPA Effectiveness in Context (2018)",
                 "note": "Infrequent, high-ticket purchases require deep pre-existing mental availability."},
    "retail": {"brand": 64, "activation": 36, "source": "IPA Effectiveness in Context (2018)",
               "note": "Emotional store equity paired with localized/promotional footfall triggers."},
    "fmcg": {"brand": 60, "activation": 40, "source": "IPA Effectiveness in Context (2018)",
             "note": "Habitual, low-research purchases; classic 60:40 IPA baseline."},
    "offline": {"brand": 55, "activation": 45, "source": "IPA Effectiveness in Context (2018)",
                "note": "Physical distribution carries part of conversion load."},
    "b2b": {"brand": 46, "activation": 54, "source": "Binet & Field / LinkedIn B2B Institute (2019)",
            "note": "Complex rational pipelines still require ~half of budget on brand building for the 95% out-of-market buyers."},
    "startup": {"brand": 35, "activation": 65, "source": "IPA Effectiveness in Context (2018)",
                "note": "Years 1-2 exception for cash-flow survival; pivot rapidly back toward 57:43+ after Year 1."},
}

GOING_DARK_DECAY = {1: -16.0, 2: -25.0, 3: -36.0}
RIGHT_BRAIN_FEATURES = ("character-agency", "dialogue-betweenness", "narrative-arc", "vivid-place", "melodic-music", "wit-humor")
LEFT_BRAIN_TRAPS = ("talking-head-lecture", "disembodied-vo", "flat-placeless", "disembodied-hands", "rhythmic-no-melody", "late-logo-reveal")


def cmd_eff_budget(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / EFF_LEDGER_NAME
    ledger = load_json(path, {})
    bench = IPA_SPLITS[args.category]
    cur_brand = args.current_brand_pct
    if not (0 <= cur_brand <= 100):
        raise WorkbenchError("INVALID_PCT", "--current-brand-pct must be 0..100.")
    gap = cur_brand - bench["brand"]
    dark_yrs = max(0, min(3, args.going_dark_years or 0))
    dark_loss = GOING_DARK_DECAY.get(dark_yrs, 0.0)
    warnings: List[str] = []
    if gap <= -15:
        warnings.append(f"SEVERE_OVER_ACTIVATION: Brand share is {abs(gap)} pts below IPA {args.category} benchmark ({bench['brand']}:{bench['activation']}) — risking rising CAC & price sensitivity.")
    elif gap < -5:
        warnings.append(f"MODERATE_UNDER_BRANDING: Brand share is {abs(gap)} pts below optimal ({bench['brand']}:{bench['activation']}).")
    if dark_yrs >= 1:
        warnings.append(f"GOING_DARK_EROSION: Ehrenberg-Bass empirical average sales loss after {dark_yrs} yr(s) dark is {dark_loss}%.")
    rec = {
        "brand": args.brand.strip(),
        "category": args.category,
        "optimal_split": {"brand_pct": bench["brand"], "activation_pct": bench["activation"]},
        "current_split": {"brand_pct": cur_brand, "activation_pct": 100 - cur_brand},
        "brand_gap_pts": gap,
        "going_dark_years": dark_yrs,
        "expected_going_dark_sales_delta_pct": dark_loss,
        "source": bench["source"],
        "driver": bench["note"],
        "warnings": warnings,
        "updated_at": utc_now_iso(),
    }
    ledger["budget"] = rec
    save_json(path, ledger)
    return {"status": "WARN" if warnings else "OK", "budget": rec}


def cmd_eff_esov(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / EFF_LEDGER_NAME
    ledger = load_json(path, {})
    esov = round(args.sov - args.som, 2)
    alpha_map = {"average": 0.055, "leader": 0.14, "challenger": 0.04}
    alpha = alpha_map[args.brand_tier]
    base_delta = round((esov / 10.0) * (alpha * 10.0), 3)  # exact alpha * esov
    cmult = max(1.0, min(10.0, float(args.creative_multiplier or 1.0)))
    creative_delta = round(base_delta * cmult, 3)
    rec = {
        "sov_pct": args.sov,
        "som_pct": args.som,
        "esov_pts": esov,
        "brand_tier": args.brand_tier,
        "annual_efficiency_alpha": alpha,
        "baseline_annual_share_delta_pct": base_delta,
        "creative_multiplier": cmult,
        "creative_amplified_share_delta_pct": creative_delta,
        "recession_arbitrage_note": (
            "Positive eSOV during a downturn correlates with ~5x more very large business effects (IPA Databank)."
            if esov > 0 else "Negative eSOV signals quiet market-share erosion over 12-24 months."
        ),
        "updated_at": utc_now_iso(),
    }
    ledger["esov"] = rec
    save_json(path, ledger)
    return {"status": "WARN" if esov < 0 else "OK", "esov": rec}


def cmd_eff_pretest(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / EFF_LEDGER_NAME
    ledger = load_json(path, {})
    rb = sorted(set(args.right_brain or []))
    lb = sorted(set(args.left_brain or []))
    raw_star = 2.0 + (0.65 * len(rb)) - (0.45 * len(lb))
    star = round(max(1.0, min(5.9, raw_star)), 2)
    fluency = "STRONG" if args.early_dba_3s else "WEAK_LATE_BRANDING"
    blockers: List[str] = []
    warnings: List[str] = []
    if star < 2.5:
        blockers.append(f"COST_OF_DULL_RISK: Predicted System1 Star ({star}/5.9) signals dull/left-brain execution — rewrite for characters, narrative arc & emotional melody before shoot spend.")
    elif star < 3.5:
        warnings.append(f"MODEST_EMOTIONAL_PULL: Predicted Star ({star}/5.9); add right-brain wit, character agency or melodic score.")
    if not args.early_dba_3s:
        blockers.append("LATE_BRANDING_LEAK: Embed Distinctive Brand Assets (color/sonic/pack/character) inside first 2-3 seconds so emotional credit does not transfer to rivals (Kantar/System1).")
    if not args.cep_visible:
        warnings.append("MISSING_CEP_LINK: Show a clear Category Entry Point buying situation to build Mental Availability.")
    rec = {
        "concept": args.concept.strip(),
        "right_brain_features": rb,
        "left_brain_traps": lb,
        "predicted_star_band": star,
        "early_dba_3s": bool(args.early_dba_3s),
        "cep_visible": bool(args.cep_visible),
        "brand_fluency_outlook": fluency,
        "blockers": blockers,
        "warnings": warnings,
        "updated_at": utc_now_iso(),
    }
    ledger["pretest"] = rec
    save_json(path, ledger)
    return {"status": "FAIL" if blockers else ("WARN" if warnings else "PASS"), "pretest": rec}


def cmd_eff_memo(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / EFF_LEDGER_NAME
    ledger = load_json(path, {})
    if not ledger:
        raise WorkbenchError("NO_EFFECTIVENESS_DATA", "Run eff-budget, eff-esov or eff-pretest before eff-memo.")
    out = Path(args.output) if args.output else (state_dir / "CFO_EFFECTIVENESS_MEMO.md")
    b = ledger.get("budget")
    e = ledger.get("esov")
    p = ledger.get("pretest")
    lines = [
        "# Boardroom Effectiveness & CFO CapEx Defense Memo",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        "*Grounded in IPA / Binet & Field (Effectiveness in Context), Ehrenberg-Bass (When Brands Go Dark), and System1 / Kantar Pre-Testing.*",
        "",
    ]
    if b:
        lines += [
            f"## 1. Optimal Brand vs. Activation Split — {b['brand']} ({b['category']})",
            f"- **IPA Benchmark:** **{b['optimal_split']['brand_pct']}% Brand / {b['optimal_split']['activation_pct']}% Activation** ({b['source']})",
            f"- **Current Split:** {b['current_split']['brand_pct']}% Brand / {b['current_split']['activation_pct']}% Activation (Gap: `{b['brand_gap_pts']:+d}` pts)",
            f"- **Why It Matters:** {b['driver']}",
            f"- **Going Dark Risk ({b['going_dark_years']} yr):** Expected sales delta `{b['expected_going_dark_sales_delta_pct']}%` (Ehrenberg-Bass: -16% Y1 / -25% Y2 / -36% Y3).",
            "",
        ]
    if e:
        lines += [
            "## 2. Excess Share of Voice (eSOV) & Downturn Arbitrage",
            f"- **SOV:** {e['sov_pct']}% | **SOM:** {e['som_pct']}% | **eSOV:** `{e['esov_pts']:+.2f}` pts ({e['brand_tier']})",
            f"- **Projected Annual Share Growth:** `{e['baseline_annual_share_delta_pct']:+.3f}%` baseline (`{e['creative_amplified_share_delta_pct']:+.3f}%` at {e['creative_multiplier']}x creative fame multiplier)",
            f"- **Strategic Note:** {e['recession_arbitrage_note']}",
            "",
        ]
    if p:
        lines += [
            f"## 3. System1 / Orlando Wood Creative Pre-Test — {p['concept']}",
            f"- **Predicted Star Band:** `{p['predicted_star_band']} / 5.9` | **Brand Fluency Outlook:** `{p['brand_fluency_outlook']}`",
            f"- **Right-Brain 5-Star Drivers:** {', '.join(p['right_brain_features']) or 'none'}",
            f"- **Left-Brain Cost-of-Dull Traps:** {', '.join(p['left_brain_traps']) or 'none'}",
        ]
    na = ledger.get("neuro_audit")
    if na:
        lines += [
            "",
            f"## 4. Consumer Neuroscience & Anti-Pseudoscience Audit — {na['concept']}",
            f"- **Attention Window:** `{na['active_attention_sec']}s` (Threshold: `{na['threshold_sec']}s` with DBA=`{na['strong_dba_early']}`) | **Gate:** `{na['gate']}`",
            f"- **Branding Timing:** `{na['branding_timing']}` | **Dual-Coding Sonic Cue:** `{na['sonic_cue_present']}` | **Visual Clutter:** `{na['visual_clutter']}`",
        ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"status": "PASS", "report": str(out)}


# ----------------------------------------------- v5.8.0 Karbonat Full-Agency OS
# Covers all 3 phases: (1) COO Ops / HHI / QBR / AI Rights Contract Governor,
# (2) Talent Vampire / Triple-Bid / PPM / Sonic Audio / Turkish Verbal Studio,
# (3) B2B2C Multi-Stakeholder Matrix / Media Attention Referee / Procurement
#     Give-Get Room & Category Semiotic Codes.

def cmd_agency_ops_hhi(args: argparse.Namespace) -> Dict[str, Any]:
    """COO Marka Takımı Ops: Client Revenue Concentration (HHI + >20% fragility),
    top-1 loss runway stress test, revision-fatigue & SPI 75% utilization / 15% EBITDA gate."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    revs: Dict[str, float] = {}
    for entry in (args.client_rev or []):
        if ":" not in entry:
            raise WorkbenchError("INVALID_CLIENT_REV", f"Expected 'Client:Amount', got '{entry}'.")
        c, val = entry.rsplit(":", 1)
        revs[c.strip()] = float(val.strip())
    if not revs:
        raise WorkbenchError("NO_CLIENTS", "Provide at least one --client-rev 'Client:Amount'.")
    total_rev = sum(revs.values())
    if total_rev <= 0:
        raise WorkbenchError("INVALID_REVENUE", "Total revenue must be > 0.")
    shares = {c: round((v / total_rev) * 100.0, 2) for c, v in revs.items()}
    hhi = round(sum(s * s for s in shares.values()), 1)  # 0..10000
    top_client, top_share = max(shares.items(), key=lambda kv: kv[1])
    remaining_rev = round(total_rev - revs[top_client], 2)
    fixed_cost = float(args.monthly_fixed_cost or 0.0)
    top1_surplus = round(remaining_rev - fixed_cost, 2) if fixed_cost > 0 else None

    blockers: List[str] = []
    warnings: List[str] = []
    if top_share > 20.0:
        blockers.append(f"CLIENT_CONCENTRATION_FRAGILITY: '{top_client}' is {top_share}% of agency revenue (>20% single-client fragility threshold; HHI={hhi}).")
    if top1_surplus is not None and top1_surplus < 0:
        blockers.append(f"TOP1_LOSS_DEFICIT: Losing '{top_client}' leaves a monthly deficit of {top1_surplus:,.2f} against fixed costs.")
    if args.utilization_pct is not None and args.utilization_pct < 75.0:
        warnings.append(f"SPI_UTILIZATION_LOW: Utilization {args.utilization_pct}% is below SPI healthy floor (75%; 2026 avg 67.6%).")
    if args.ebitda_pct is not None and args.ebitda_pct < 15.0:
        warnings.append(f"SPI_EBITDA_LOW: EBITDA {args.ebitda_pct}% is below healthy independent floor (15%; 2026 avg 9.9%).")
    if args.revision_rounds is not None and args.revision_rounds > 3:
        blockers.append(f"REVISION_CREEP_CHANGE_ORDER: {args.revision_rounds} revision rounds (>3 cap) — issue formal Change Order before next round.")
    if args.weekend_overtime_weeks and args.weekend_overtime_weeks >= 2:
        warnings.append(f"TURNOVER_RISK_SIGNAL: {args.weekend_overtime_weeks} consecutive overtime weeks threatens Karbonat's low-turnover Marka Takımı advantage (IPA 2025 creative turnover 27.6%).")

    out = Path(args.output) if args.output else (state_dir / "COO_OPS_DASHBOARD.md")
    lines = [
        "# COO Marka Takımı Operations & Concentration Dashboard",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Total Monthly Revenue:** `{total_rev:,.2f}` | **HHI Concentration:** `{hhi}` | **Top Client:** `{top_client}` (`{top_share}%`)",
        f"- **Top-1 Loss Stress Surplus:** `{top1_surplus:,.2f}`" if top1_surplus is not None else "- **Top-1 Loss Stress:** provide `--monthly-fixed-cost` to model cash buffer",
        f"- **Ops Gate:** `{'OPS_HEALTHY' if not blockers else 'OPS_RED_ALERT'}`",
    ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "hhi": hhi, "top_client": top_client, "top_share_pct": top_share,
        "top1_loss_surplus": top1_surplus, "shares": shares,
        "blockers": blockers, "warnings": warnings, "report": str(out),
    }


def cmd_agency_qbr_shield(args: argparse.Namespace) -> Dict[str, Any]:
    """Account Health & CMO Transition QBR Shield (ANA 7.3-8.1yr tenure vs $204k pitch cost)."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    proofs = [p.strip() for p in (args.value_proof or []) if p.strip()]
    blockers: List[str] = []
    warnings: List[str] = []
    if args.senior_contacts < 3 and args.cmo_tenure_months >= 30:
        blockers.append(f"CMO_TRANSITION_CHURN_RISK: Only {args.senior_contacts} senior contacts (<3) while CMO tenure is {args.cmo_tenure_months} months (>=30m transition zone) — single-champion risk.")
    elif args.senior_contacts < 3:
        warnings.append(f"THIN_RELATIONSHIP_DEPTH: Expand to >=3 senior client contacts (have {args.senior_contacts}).")
    if len(proofs) < 5:
        blockers.append(f"THIN_VALUE_LEDGER: QBR needs >=5 cold-readable 12-month commercial/brand proofs for an incoming CMO (have {len(proofs)}).")
    out = Path(args.output) if args.output else (state_dir / "ACCOUNT_QBR_SHIELD.md")
    lines = [
        f"# Account Health & CMO Transition QBR Shield — {args.client.strip()}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Senior Contacts:** `{args.senior_contacts}` | **CMO Tenure:** `{args.cmo_tenure_months}` months | **12-Month Value Proofs:** `{len(proofs)}/5`",
        f"- **Retention Gate:** `{'RETENTION_SHIELDED' if not blockers else 'ACCOUNT_AT_RISK'}`",
        "",
        "## Cold-Readable Value Ledger",
    ] + [f"- {p}" for p in proofs]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "gate": "RETENTION_SHIELDED" if not blockers else "ACCOUNT_AT_RISK",
        "blockers": blockers, "warnings": warnings, "report": str(out),
    }


def cmd_agency_ai_contract_lint(args: argparse.Namespace) -> Dict[str, Any]:
    """AI Rights, EU AI Act Article 50 (2 Aug 2026) & MSA Indemnity Contract Linter."""
    fp = Path(args.file)
    if not fp.is_file():
        raise WorkbenchError("FILE_NOT_FOUND", f"Contract file not found: {fp}")
    text = _fold(fp.read_text(encoding="utf-8", errors="replace"))
    required_clauses = {
        "ai_tool_disclosure": (r"(?:ai\s+tool|yapay\s+zeka\s+ara[cç]|synthetic\s+tool|generative\s+model)", "Missing AI tool disclosure clause."),
        "indemnity_cap": (r"(?:cap(?:ped)?\s+(?:at|to)|tazminat\s+[uü]st\s+s[iı]n[iı]r|liability\s+limit|sorumluluk\s+s[iı]n[iı]r)", "Missing liability/indemnity cap (refuse uncapped AI indemnity)."),
        "no_model_training": (r"(?:no\s+(?:model\s+)?training|model\s+e[gğ]itiminde\s+kullan[iı]lmayacak|zero\s+retention)", "Missing guarantee that client brand data will not train third-party models."),
        "talent_clone_limit": (r"(?:voice|likeness|ses\s+ve\s+y[uü]z|klonlama|muvafakat)", "Missing actor/celebrity voice & likeness cloning scope/duration limit."),
        "article50_labeling": (r"(?:article\s+50|madde\s+50|machine[- ]readable|makine\s+okunabilir|deepfake\s+(?:label|beyan)|ai\s+disclosure)", "Missing EU AI Act Art. 50 / TR synthetic labeling responsibility."),
        "ai_revision_ip": (r"(?:copyright|telif\s+sahipli[gğ]i|ip\s+ownership|fikri\s+m[uü]lkiyet)", "Missing AI-assisted revision IP ownership boundary."),
    }
    missing = [msg for _, (pat, msg) in required_clauses.items() if not re.search(pat, text, re.I)]
    if re.search(r"(?:unlimited\s+indemnit|s[iı]n[iı]rs[iı]z\s+tazminat|uncapped\s+liability)", text, re.I):
        missing.insert(0, "UNCAPPED_INDEMNITY_DETECTED: Contract contains unlimited/uncapped indemnity — hard reject before signing.")
    return {
        "status": "PASS" if not missing else "FAIL",
        "gate": "CONTRACT_SAFE" if not missing else "CONTRACT_RISK_BLOCKED",
        "missing_count": len(missing),
        "issues": missing,
    }


def cmd_price_procurement_room(args: argparse.Namespace) -> Dict[str, Any]:
    """Procurement Negotiation Give-Get Room (extension to as-agency-pricing-architect):
    bans unilateral discounts without scope/term/payment trade-offs and protects floor margin."""
    orig = float(args.proposed_fee)
    req_disc = float(args.requested_discount_pct)
    floor_margin = float(args.floor_margin_pct)
    delivery = float(args.delivery_cost)
    discounted_fee = round(orig * (1.0 - req_disc / 100.0), 2)
    margin_after = round(((discounted_fee - delivery) / max(1.0, discounted_fee)) * 100.0, 2)
    gets = [g.strip() for g in (args.get_concession or []) if g.strip()]
    blockers: List[str] = []
    if req_disc > 0 and not gets:
        blockers.append("UNILATERAL_DISCOUNT_BLOCKED: Never grant a procurement discount without a concrete Give-Get trade-off (scope trim, 24-month lock, 15-day payment, or case-study rights).")
    if margin_after < floor_margin:
        blockers.append(f"FLOOR_MARGIN_BREACHED: {req_disc}% discount drops margin to {margin_after}% (below {floor_margin}% floor) — cut deliverables proportionally instead of cutting rate.")
    return {
        "status": "PASS" if not blockers else "FAIL",
        "gate": "GIVE_GET_APPROVED" if not blockers else "REJECT_UNILATERAL_DISCOUNT",
        "discounted_fee": discounted_fee,
        "margin_after_pct": margin_after,
        "get_concessions": gets,
        "blockers": blockers,
    }


def cmd_strat_semiotics_codes(args: argparse.Namespace) -> Dict[str, Any]:
    """Category Visual & Cultural Semiotic Code Map (extension to as-brand-strategy-architect):
    classifies Residual / Dominant / Emergent category codes to find Von Restorff whitespace."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    res = [x.strip() for x in (args.residual or []) if x.strip()]
    dom = [x.strip() for x in (args.dominant or []) if x.strip()]
    emg = [x.strip() for x in (args.emergent or []) if x.strip()]
    if not (dom and emg):
        raise WorkbenchError("INCOMPLETE_SEMIOTICS", "Provide at least one --dominant code (category cliché) and one --emergent code (ownable territory).")
    out = Path(args.output) if args.output else (state_dir / "SEMIOTIC_CODES.md")
    lines = [
        f"# Category Semiotic & Cultural Code Map — {args.category.strip()}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Residual Codes (Fading clichés):** {', '.join(res) or 'none logged'}",
        f"- **Dominant Codes (Sea-of-Sameness traps to break):** {', '.join(dom)}",
        f"- **Emergent Codes (Ownable whitespace territories):** {', '.join(emg)}",
    ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"status": "PASS", "dominant_count": len(dom), "emergent_count": len(emg), "report": str(out)}


# ----------------------------------------------- as-talent-sonic-production
# Covers Karbonat's celebrity/director hero films (Nesine, Pizza Lazza, atyarışı),
# Triple-Bid production comparison, PPM lint, and award-winning Audio/Sonic craft
# (Effie x System1 Cannes 2026 +75% profit / +81% trust / 9x SoundOut brand-name).

def cmd_talent_vampire_check(args: argparse.Namespace) -> Dict[str, Any]:
    """Celebrity Congruence & Vampire-Effect Gate (Scientific Reports Feb 2026; JAMS 46-study meta)."""
    score = round(
        (0.35 * args.brand_congruence * 10.0)
        + (0.25 * (10 - min(10, args.other_brand_deals_12m * 2)) * 10.0)
        + (0.20 * (10 - args.scandal_risk) * 10.0)
        + (0.20 * (10 if args.idea_survives_without_celebrity else 2) * 10.0),
        1,
    )
    blockers: List[str] = []
    if not args.idea_survives_without_celebrity:
        blockers.append("VAMPIRE_EFFECT_TRAP: Idea collapses without the celebrity — high risk of celebrity stealing brand memory (Scientific Reports Feb 2026).")
    if args.brand_congruence < 6:
        blockers.append("LOW_PRODUCT_CONGRUENCE: JAMS 46-study meta-analysis shows celebrity ROI drops near zero without strong brand-celebrity fit.")
    if args.other_brand_deals_12m >= 4:
        blockers.append(f"OVEREXPOSED_TALENT: {args.other_brand_deals_12m} brand deals in last 12 months dilutes attribution.")
    if score < 60.0:
        blockers.append(f"TALENT_SCORE_BELOW_60: Weighted fit score {score}/100 < 60 threshold.")
    return {
        "status": "PASS" if not blockers else "FAIL",
        "talent": args.talent.strip(),
        "brand": args.brand.strip(),
        "fit_score": score,
        "gate": "APPROVE_TALENT" if not blockers else "REJECT_VAMPIRE_RISK",
        "blockers": blockers,
    }


def cmd_prod_triple_bid(args: argparse.Namespace) -> Dict[str, Any]:
    """Normalize 2-3 production house JSON/CSV bids & flag >=20% outliers or missing rights."""
    if len(args.bid_file or []) < 2:
        raise WorkbenchError("INSUFFICIENT_BIDS", "Provide at least 2 --bid-file JSON files to compare.")
    bids = []
    for bf in args.bid_file:
        p = Path(bf)
        if not p.is_file():
            raise WorkbenchError("FILE_NOT_FOUND", f"Bid file not found: {p}")
        bids.append(json.loads(p.read_text(encoding="utf-8")))
    keys = ("director", "dop", "casting", "set_art", "post_vfx", "music_rights", "producer_fee")
    outliers: List[str] = []
    missing_items: List[str] = []
    totals = {}
    for b in bids:
        house = b.get("house", "Unknown")
        totals[house] = sum(float(b.get(k, 0) or 0) for k in keys)
        for k in ("music_rights", "revision_rounds_included"):
            if b.get(k) in (None, 0, ""):
                missing_items.append(f"{house}: missing or zero '{k}' — hidden cost trap.")
    for k in keys:
        vals = [float(b.get(k, 0) or 0) for b in bids if float(b.get(k, 0) or 0) > 0]
        if len(vals) >= 2:
            avg = sum(vals) / len(vals)
            for b in bids:
                v = float(b.get(k, 0) or 0)
                if avg > 0 and abs(v - avg) / avg >= 0.20:
                    outliers.append(f"{b.get('house')}.{k}: {v:,.0f} deviates >=20% from avg {avg:,.0f}")
    return {
        "status": "WARN" if (outliers or missing_items) else "PASS",
        "totals": totals,
        "outliers_20pct": outliers,
        "missing_scope_traps": missing_items,
    }


def cmd_prod_ppm_lint(args: argparse.Namespace) -> Dict[str, Any]:
    """Pre-Production Meeting (PPM) Mandatory Sign-Off Linter."""
    checks = {
        "cast_options_locked": args.cast_options_locked,
        "usage_rights_duration_media": args.usage_rights_locked,
        "product_beauty_shot_sec_locked": args.beauty_shot_locked,
        "audio_vo_plan_locked": args.audio_plan_locked,
        "ai_synthetic_consent_cleared": args.ai_consent_cleared,
    }
    missing = [k for k, ok in checks.items() if not ok]
    return {
        "status": "PASS" if not missing else "FAIL",
        "gate": "PPM_CLEARED_FOR_SHOOT" if not missing else "PPM_HOLD_MISSING_SIGNOFFS",
        "missing": missing,
    }


def cmd_sonic_audio_audit(args: argparse.Namespace) -> Dict[str, Any]:
    """Audio, Radio & Sonic Branding Gate (Effie x System1 Cannes 2026 +75% profit;
    SoundOut 9x brand-name sonic logo; Turkish 30s radio pacing 60-75 words)."""
    script = args.script.strip()
    words = re.findall(r"[a-zA-Z0-9çğıöşüÇĞİÖŞÜ]+", script)
    wc = len(words)
    dur = max(5, int(args.duration_sec))
    max_words = round(dur * 2.5)  # 75 words for 30s Turkish radio
    brand_folded = _fold(args.brand)
    folded_words = [_fold(w) for w in words]
    brand_mentions = sum(1 for w in folded_words if brand_folded in w)
    first_10s_idx = max(1, round(len(folded_words) * min(1.0, 10.0 / dur)))
    brand_early = any(brand_folded in w for w in folded_words[:first_10s_idx])
    blockers: List[str] = []
    warnings: List[str] = []
    if wc > max_words:
        blockers.append(f"AUDIO_OVERPACKED_PACING: {wc} words in {dur}s exceeds {max_words}-word ceiling (2.5 words/sec) — rushed radio kills processing fluency.")
    if brand_mentions == 0:
        blockers.append(f"NO_BRAND_NAME_IN_AUDIO: Brand '{args.brand}' never spoken — SoundOut 2025 shows brand-name sonic cues are 9x more effective.")
    elif not brand_early:
        blockers.append(f"LATE_BRAND_MENTION: '{args.brand}' does not appear in the first 10s — risking zero attribution.")
    if not args.sonic_hook_first_5s:
        warnings.append("MISSING_5S_SONIC_HOOK: Add an unmistakable acoustic/SFX hook in the opening 5 seconds.")
    if not args.brand_name_in_sonic_logo:
        warnings.append("SONIC_LOGO_OPPORTUNITY: Pairing brand name with melodic sonic logo boosts long-term recall 9x (SoundOut).")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "word_count": wc, "max_words": max_words, "brand_mentions": brand_mentions,
        "brand_in_first_10s": brand_early,
        "gate": "AUDIO_READY" if not blockers else "REWRITE_AUDIO_SCRIPT",
        "blockers": blockers, "warnings": warnings,
    }


# ----------------------------------------------- as-turkish-copy-verbal-studio
# Dedicated Copywriter Desk: persistent verbal-identity.json per brand, OOH 7-word
# limit, Turkish cliché ratio (>15% FAIL), regulated-category claim pre-filter.

VERBAL_DIR = "verbal_identities"
TR_COPY_CLICHES = (
    "essiz", "yenilikci", "hayatiniza deger", "fark yaratan", "en iyisi", "mukemmel deneyim",
    "sinirlari asan", "gelecegi sekillendiren", "kalitenin adresi", "vazgecilmez", "guvenilir cozum",
)
REGULATED_CLAIM_RE = re.compile(
    r"(?:kesin\s+kazanc|garanti\s+kazan|hastaligi\s+iyilestir|anne\s+sutunden\s+(?:iyi|ustun)|%100\s+tedavi|sifir\s+risk)",
    re.I,
)


def cmd_copy_verbal_init(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    vdir = state_dir / VERBAL_DIR
    vdir.mkdir(parents=True, exist_ok=True)
    slug = _brand_slug(args.brand)
    path = vdir / f"{slug}.json"
    profile = {
        "brand": args.brand.strip(), "addressing": args.addressing,
        "tone": args.tone.strip(),
        "banned_cliches": [c.strip() for c in (args.ban_cliche or []) if c.strip()],
        "regulated_category": args.regulated_category,
        "updated_at": utc_now_iso(),
    }
    save_json(path, profile)
    return {"status": "OK", "brand": profile["brand"], "path": str(path)}


def cmd_copy_lint(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    prof = {}
    if args.brand:
        p = state_dir / VERBAL_DIR / f"{_brand_slug(args.brand)}.json"
        if p.is_file():
            prof = load_json(p, {})
    text = args.copy_text.strip()
    folded = _fold(text)
    words = re.findall(r"[a-z0-9çğıöşü]+", folded)
    wc = max(1, len(words))
    cliche_list = list(TR_COPY_CLICHES) + [_fold(c) for c in prof.get("banned_cliches", [])]
    hits = [c for c in cliche_list if c and c in folded]
    cliche_word_count = sum(len(c.split()) for c in hits)
    cliche_pct = round((cliche_word_count / wc) * 100.0, 1)
    blockers: List[str] = []
    if args.format == "ooh" and wc > 7:
        blockers.append(f"OOH_WORD_LIMIT_EXCEEDED: Billboard/OOH copy has {wc} words (hard cap: 7 words for 2-second comprehension).")
    if cliche_pct > 15.0:
        blockers.append(f"CLICHE_RATIO_OVER_15PCT: {cliche_pct}% cliché noise ({', '.join(hits)}) — rewrite with concrete Turkish idiom/contrast.")
    if REGULATED_CLAIM_RE.search(folded):
        blockers.append("REGULATED_CLAIM_BLOCKED: Prohibited medical/baby-formula/guaranteed-betting claim detected — fails RÖK & 6502.")
    return {
        "status": "PASS" if not blockers else "FAIL",
        "format": args.format, "word_count": wc, "est_read_sec": round(wc / 2.5, 1),
        "cliche_hits": hits, "cliche_pct": cliche_pct,
        "gate": "COPY_APPROVED" if not blockers else "COPY_REWRITE_REQUIRED",
        "blockers": blockers,
    }


# ----------------------------------------------- as-stakeholder-media-architect
# Covers Karbonat's B2B2C building-materials/fintech stakeholder chain (Egepen,
# Kuzeyboru, Payten) + COM-B barrier check + Cross-Media / Retail Media Referee.

def cmd_b2b2c_matrix_check(args: argparse.Namespace) -> Dict[str, Any]:
    """Multi-Stakeholder B2B2C Message Matrix & COM-B Behavior-Barrier Gate."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    rows = []
    for raw in (args.stakeholder or []):
        parts = [x.strip() for x in raw.split("|")]
        if len(parts) < 3:
            raise WorkbenchError("INVALID_STAKEHOLDER", f"Use 'Role|ProofPoint|Channel', got '{raw}'.")
        rows.append({"role": parts[0], "proof": parts[1], "channel": parts[2]})
    blockers: List[str] = []
    warnings: List[str] = []
    if len(rows) < 3:
        blockers.append(f"INCOMPLETE_DECISION_CHAIN: B2B2C matrix requires >=3 decision stakeholders (e.g. consumer, installer/usta, dealer/bayi; have {len(rows)}).")
    if any(not r["proof"] or not r["channel"] for r in rows):
        blockers.append("EMPTY_STAKEHOLDER_PROOF_OR_CHANNEL: Every stakeholder must have a concrete proof point and channel.")
    if args.behavior_barrier == "opportunity" and args.proposed_tactic == "awareness-film-only":
        blockers.append("COM_B_BARRIER_MISMATCH: Problem is an Opportunity barrier (distribution/price/installer friction) — an awareness-film-only tactic will fail without dealer/channel enablement.")
    out = Path(args.output) if args.output else (state_dir / "B2B2C_STAKEHOLDER_MATRIX.md")
    lines = [
        f"# B2B2C Multi-Stakeholder & Behavior Architecture — {args.brand.strip()}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Unified Brand Promise:** {args.brand_promise.strip()}",
        f"- **COM-B Barrier:** `{args.behavior_barrier}` | **Tactic:** `{args.proposed_tactic}` | **Gate:** `{'MATRIX_VALID' if not blockers else 'MATRIX_GAPS_BLOCKED'}`",
        "",
        "| Stakeholder | Role-Specific Proof Point | Primary Channel |",
        "|---|---|---|",
    ] + [f"| {r['role']} | {r['proof']} | {r['channel']} |" for r in rows]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "gate": "MATRIX_VALID" if not blockers else "MATRIX_GAPS_BLOCKED",
        "stakeholders": rows, "blockers": blockers, "warnings": warnings, "report": str(out),
    }


def cmd_media_attention_referee(args: argparse.Namespace) -> Dict[str, Any]:
    """Cross-Media, CTV & Retail Media Referee (deduplication >100% check, narrow-targeting
    plateau alert per WARC Multiplier Effect 2025, and upper-to-retail DBA coherence)."""
    ch_reach: Dict[str, float] = {}
    for entry in (args.channel_reach or []):
        if ":" not in entry:
            raise WorkbenchError("INVALID_CHANNEL_REACH", f"Expected 'Channel:ReachPct', got '{entry}'.")
        ch, pct = entry.rsplit(":", 1)
        ch_reach[ch.strip().lower()] = float(pct.strip())
    if not ch_reach:
        raise WorkbenchError("NO_CHANNELS", "Provide --channel-reach 'tv:65' etc.")
    naive_sum = round(sum(ch_reach.values()), 1)
    # Sainsbury / independent deduplicated reach estimate: 1 - prod(1 - r_i)
    dedup = round((1.0 - math.prod(max(0.0, 1.0 - min(1.0, r / 100.0)) for r in ch_reach.values())) * 100.0, 1)
    blockers: List[str] = []
    warnings: List[str] = []
    if args.claimed_total_reach_pct is not None and args.claimed_total_reach_pct > 100.0:
        blockers.append(f"REACH_OVER_100_DEDUP_ERROR: Media plan naively summed channel reach to {args.claimed_total_reach_pct}% (>100%) without deduplication (est. net reach ~{dedup}%).")
    elif args.claimed_total_reach_pct is not None and args.claimed_total_reach_pct > dedup + 15.0:
        warnings.append(f"INFLATED_REACH_CLAIM: Plan claims {args.claimed_total_reach_pct}% vs Sainsbury net estimate {dedup}% — demand deduplication methodology.")
    if args.performance_share_pct > 65.0:
        warnings.append(f"PERFORMANCE_PLATEAU_RISK: {args.performance_share_pct}% performance/retail-media share risks WARC Multiplier Effect plateau without upper-funnel brand reach.")
    if args.avg_frequency > 8.0 and dedup < 50.0:
        blockers.append(f"OVER_TARGETED_FREQUENCY_WASTE: Narrow reach ({dedup}%) hit at {args.avg_frequency}x frequency wastes budget on the same small cohort.")
    if args.retail_media_dba_match_score < 7:
        warnings.append("RETAIL_DBA_DISCONNECT: Retail-media creatives do not visibly carry upper-funnel Distinctive Brand Assets — losing point-of-sale memory transfer.")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "naive_reach_sum_pct": naive_sum,
        "estimated_dedup_reach_pct": dedup,
        "gate": "MEDIA_PLAN_SOUND" if not blockers else "CHALLENGE_MEDIA_PLAN",
        "blockers": blockers, "warnings": warnings,
    }


# Peer-Reviewed Neuro-Advertising & Anti-Pseudoscience Gate
# Grounded in Nelson-Field (2.5s / 1.5s DBA), Silberstein et al. (2020, Frontiers
# in Neuroscience, FC5 Conceptual Closure r=0.52), Pieters et al. (2010, JM),
# Paivio (1986), Poldrack (2006/2011), Ariely & Berns (2010), Cesario et al. (2020).

_NEURO_PSEUDOSCIENCE_RE = re.compile(
    r"(?:surungen\s+beyin|reptilian\s+brain|croc\s+brain|buy\s+button|satin\s+alma\s+dugmesi|subliminal\s+(?:mind|control|bilincalti\s+zorla)|region\s+\w+\s+lit\s+up\s+proves)",
    re.I,
)


def cmd_eff_neuro_audit(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / EFF_LEDGER_NAME
    ledger = load_json(path, {})
    threshold = 1.5 if args.strong_dba_early else 2.5
    att = float(args.active_attention_sec)
    blockers: List[str] = []
    warnings: List[str] = []

    if args.pitch_claims and _NEURO_PSEUDOSCIENCE_RE.search(_fold(args.pitch_claims)):
        blockers.append("NEURO_PSEUDOSCIENCE_BLOCKED: Discredited 'reptilian/croc brain' (Cesario et al., 2020), 'buy button' (Ariely & Berns, 2010), or reverse-inference hype (Poldrack, 2011) detected — replace with peer-reviewed attention/fluency/memory encoding terms.")
    if att < threshold:
        blockers.append(f"ATTENTION_THRESHOLD_MISS: {att:.1f}s active attention is below the {threshold:.1f}s memory-encoding threshold (Nelson-Field; Rossiter et al., 2001) — embed strong DBAs inside 1.5s or shift to higher-attention format.")
    if args.branding_timing == "post-resolution-endcard":
        blockers.append("CONCEPTUAL_CLOSURE_TRAP: Isolating branding after narrative resolution collides with the FC5 memory-encoding trough (r=0.52; Silberstein et al., 2020) — anchor branding at the emotional peak before story closure.")
    if args.visual_clutter == "HIGH":
        warnings.append("PROCESSING_DISFLUENCY: High feature clutter degrades brand attention, comprehension and perceived truth (Pieters et al., 2010 JM; Reber et al., 2004).")
    if not args.sonic_cue_present:
        warnings.append("SINGLE_CHANNEL_CODING: Adding a congruent sonic logo/melodic cue unlocks auditory+visual Dual Coding (Paivio, 1986; Krishnan et al., 2012).")

    gate = "NEURO_READY" if not blockers else "NEURO_FIX_REQUIRED"
    rec = {
        "concept": args.concept.strip(),
        "active_attention_sec": att,
        "strong_dba_early": bool(args.strong_dba_early),
        "threshold_sec": threshold,
        "branding_timing": args.branding_timing,
        "visual_clutter": args.visual_clutter,
        "sonic_cue_present": bool(args.sonic_cue_present),
        "gate": gate,
        "blockers": blockers,
        "warnings": warnings,
        "checked_at": utc_now_iso(),
    }
    ledger["neuro_audit"] = rec
    save_json(path, ledger)
    return {"status": "FAIL" if blockers else ("WARN" if warnings else "PASS"), "neuro_audit": rec}


# ----------------------------------------------- as-turkey-risk-shield
# Grounded in Turkey's 1 August 2026 Ticaret Bakanlığı Reklam Kurulu statutory
# overhaul (Resmî Gazete 1 Jul 2026 No. 33297; 6502 Madde 77/12 2026 fine bands)
# and verified 2023-2026 Turkish social media "Linç" / cultural backlash cases.

TR_SHIELD_LEDGER = "turkey_risk_shield.json"

TR_2026_FINE_BANDS: Dict[str, Dict[str, Any]] = {
    "internet-social": {"min_tl": 1083706, "max_tl": 10837065, "sanction": "Stop order + corrective ad + 24h access block"},
    "national-tv": {"min_tl": 3991652, "max_tl": 39916524, "sanction": "Up to 3-month broadcast suspension"},
    "national-print": {"min_tl": 1995826, "max_tl": 19958262, "sanction": "Stop / corrective order"},
    "national-radio": {"min_tl": 1083706, "max_tl": 10837065, "sanction": "Stop / corrective order"},
    "sms": {"min_tl": 505729, "max_tl": 5057297, "sanction": "Stop order"},
    "ooh": {"min_tl": 108370, "max_tl": 1083706, "sanction": "Stop order"},
}

TR_GREENWASH_TERMS = ("yeşil", "doğa dostu", "sürdürülebilir", "eko", "karbon nötr", "sıfır karbon", "%100 geri dönüştürülebilir", "eco-friendly", "carbon neutral")
TR_AI_SUPERLATIVE_RE = re.compile(r"(?:chatgpt|yapay\s*zek[aâ]|ai)\s*(?:'?y[ea]|ile|according to).*(?:en\s+iyi|en\s+büyük|bir\s+numara|#1|best)", re.I)
TR_SPECIAL_DAYS = ("none", "10-kasim", "8-mart", "anneler-gunu", "29-ekim", "ramazan-bayram")


def cmd_tr_reklam_audit(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / TR_SHIELD_LEDGER
    ledger = load_json(path, {})
    band = TR_2026_FINE_BANDS[args.channel]
    copy_text = (args.copy_text or "").strip()
    folded = _fold(copy_text)
    blockers: List[str] = []

    if args.uses_ai_deepfake:
        blockers.append("RK_AI_DEEPFAKE_HARD_BAN: 1 Aug 2026 Regulation strictly prohibits AI digital replicas of real people endorsing products.")
    if args.uses_synthetic_model and not args.ai_label_present:
        blockers.append("RK_SYNTHETIC_MEDIA_UNDISCLOSED: 1 Aug 2026 Regulation mandates clear consumer disclosure on synthetic/virtual AI models (--ai-label-present).")
    if TR_AI_SUPERLATIVE_RE.search(copy_text):
        blockers.append("RK_CHATGPT_SUPERLATIVE_BAN: Reklam Kurulu sanctions unsubstantiated 'according to ChatGPT/AI #1' claims.")
    gw_hits = [t for t in TR_GREENWASH_TERMS if _fold(t) in folded]
    if (gw_hits or args.green_claim) and not args.lca_proof:
        blockers.append(f"RK_GREENWASHING_UNSUBSTANTIATED: Environmental claim ({', '.join(gw_hits) or 'green-claim'}) requires scoped lifecycle & accredited/university LCA proof (--lca-proof).")
    if args.discount_claim and not args.prior_30d_lowest_verified:
        blockers.append("RK_FAKE_DISCOUNT_TRAP: 95.2% of 2026 discount files were fined — verify genuine prior 30-day lowest price (--prior-30d-lowest-verified).")
    if args.dark_pattern_flag:
        blockers.append("RK_DARK_PATTERN_VIOLATION: Pre-checked add-ons, fake FOMO timers, or cancel friction trigger immediate fines (BluTV/TOD TV precedent).")
    if args.health_claim and not args.health_ministry_approved:
        blockers.append("RK_UNAUTHORIZED_HEALTH_CLAIM: Health claims drove ~38% of 2025 fines — require formal authorization (--health-ministry-approved).")

    rec = {
        "campaign": args.campaign.strip(),
        "channel": args.channel,
        "fine_exposure_tl": band if blockers else {"min_tl": 0, "max_tl": 0, "sanction": "None if blockers remain clear"},
        "statutory_band_reference": band,
        "blockers": blockers,
        "gate": "LEGAL_CLEAR" if not blockers else "REKLAM_KURULU_FINE_RISK",
        "checked_at": utc_now_iso(),
    }
    ledger["reklam_audit"] = rec
    save_json(path, ledger)
    return {"status": "PASS" if not blockers else "FAIL", "reklam_audit": rec}


def cmd_tr_linc_scan(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / TR_SHIELD_LEDGER
    ledger = load_json(path, {})
    blockers: List[str] = []
    warnings: List[str] = []

    if args.special_day == "10-kasim" and args.has_commercial_cta:
        blockers.append("LINC_10_KASIM_EXPLOITATION: Commercial CTAs, discounts or product promos on 10 Kasım trigger instant nationwide backlash.")
    if args.special_day == "8-mart" and args.has_commercial_cta:
        blockers.append("LINC_8_MART_PINKWASHING: Commercial 'Women's Day discount' promos provoke fierce X/Ekşi Sözlük backlash; lead with non-opportunistic action.")
    if args.special_day == "anneler-gunu" and args.global_mismatch_risk:
        blockers.append("LINC_ANNELER_GUNU_DOUBLE_STANDARD: Dual-front sensitivity + Europe-vs-Turkey creative double standards risk RTÜK inquiry (Bosch May 2026 precedent).")
    if args.obvious_ai_slop:
        blockers.append("LINC_AI_SLOP_SINCERITY_CRISIS: Obvious uncanny GenAI reads on Turkish X/Ekşi Sözlük as 'ruhsuz/ucuz/tembellik' — apply Karbonat hybrid craft standard.")
    if args.shrinkflation_or_price_hike and not args.empathy_value_proof:
        warnings.append("LINC_INFLATION_TONE_DEAFNESS: Audience crowdsources gramaj/price comparisons under glossy ads — ground copy in real consumer value empathy.")
    if args.defensive_crisis_tone:
        blockers.append("LINC_PATISWISS_ESCALATION_RISK: Defensive/condescending social replies escalate to retail delistings within 48h (Patiswiss precedent).")

    verdict = "HALT_CRISIS_RISK" if blockers else ("REVISE_TONE_OR_PROOF" if warnings else "CLEAR_TO_AIR")
    rec = {
        "campaign": args.campaign.strip(),
        "special_day": args.special_day,
        "verdict": verdict,
        "blockers": blockers,
        "warnings": warnings,
        "checked_at": utc_now_iso(),
    }
    ledger["linc_scan"] = rec
    save_json(path, ledger)
    return {"status": "FAIL" if blockers else ("WARN" if warnings else "PASS"), "linc_scan": rec}


def cmd_tr_shield_report(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / TR_SHIELD_LEDGER
    ledger = load_json(path, {})
    if not ledger:
        raise WorkbenchError("NO_TR_SHIELD_DATA", "Run tr-reklam-audit or tr-linc-scan first.")
    out = Path(args.output) if args.output else (state_dir / "TURKEY_RISK_SHIELD.md")
    rk = ledger.get("reklam_audit")
    lc = ledger.get("linc_scan")
    has_block = bool((rk and rk.get("blockers")) or (lc and lc.get("blockers")))
    lines = [
        "# Turkey Legal & Cultural Risk Shield (1 Aug 2026 Reklam Kurulu + Social Linç Pre-Flight)",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Overall Release Gate:** `{'HALT_AND_FIX' if has_block else 'CLEAR_TO_AIR'}`",
        "",
    ]
    if rk:
        fe = rk["fine_exposure_tl"]
        lines += [
            f"## 1. Ticaret Bakanlığı Reklam Kurulu Audit — {rk['campaign']} (`{rk['channel']}`)",
            f"- **Gate:** `{rk['gate']}`",
            f"- **2026 Statutory Fine Exposure (6502 Madde 77/12):** `{fe['min_tl']:,} TL – {fe['max_tl']:,} TL` ({fe['sanction']})",
            f"- **Blockers:** {len(rk['blockers'])}",
        ]
        for b in rk["blockers"]:
            lines.append(f"  - ❌ {b}")
        lines.append("")
    if lc:
        lines += [
            f"## 2. Turkish Social Media 'Linç' & Cultural Backlash Scan — {lc['campaign']}",
            f"- **Verdict:** `{lc['verdict']}` | **Special Day:** `{lc['special_day']}`",
        ]
        for b in lc["blockers"]:
            lines.append(f"  - ❌ {b}")
        for w in lc["warnings"]:
            lines.append(f"  - ⚠️ {w}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"status": "FAIL" if has_block else "PASS", "report": str(out)}


# Active Crisis De-Escalation Desk (Brady et al., 2017 PNAS +20%/moral-emotional
# word; Crockett, 2017 Nature Human Behaviour; Brady et al., 2021 Science Advances
# reinforcement->norm shift; Lieberman et al., 2007 Affect Labeling rVLPFC->amygdala).

_DEFENSIVE_CRISIS_RE = re.compile(
    r"(?:avukat|dava\s+acar|hukuki\s+surec\s+baslat|karalama\s+kampanyasi|kasitli|sizin\s+(?:ev|saklama)|nemli\s+ortam|bize\s+karsi|dev\s+marka|sue|lawyers|false\s+accusation|your\s+fault)",
    re.I,
)
_MORAL_FUEL_WORDS = (
    "skandal", "ihanet", "rezalet", "utanç", "ahlaksız", "saldırı", "düşman", "yalan", "kumpas",
    "outrage", "shame", "disgrace", "betrayal", "attack", "lies", "malicious",
)


def cmd_tr_crisis_playbook(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / TR_SHIELD_LEDGER
    ledger = load_json(path, {})
    draft = (args.draft_reply or "").strip()
    folded = _fold(draft)
    blockers: List[str] = []
    warnings: List[str] = []

    if draft and _DEFENSIVE_CRISIS_RE.search(folded):
        blockers.append("PATISWISS_DEFENSIVE_ESCALATION: Draft reply contains legal threats, customer blame, or corporate flexing — triggers status threat & zero-cost moral pile-on (Crockett, 2017; Patiswiss Apr 2024 precedent).")
    moral_hits = [w for w in _MORAL_FUEL_WORDS if _fold(w) in folded]
    if moral_hits:
        blockers.append(f"MORAL_CONTAGION_FUEL: Draft contains moral-emotional word(s) ({', '.join(moral_hits)}) — each adds ~+20% viral diffusion (Brady et al., 2017 PNAS).")
    if draft and not args.acknowledges_emotion:
        warnings.append("MISSING_AFFECT_LABELING: Open with plain, non-defensive acknowledgment of the customer's frustration to activate rVLPFC amygdala down-regulation (Lieberman et al., 2007 Psych. Science).")
    if not args.concrete_remediation:
        blockers.append("MISSING_CONCRETE_REMEDIATION: Specify exact operational fix (batch audit, refund/recall, direct contact) to starve the bystander outrage loop.")

    sev = args.severity
    action_mode = (
        "IMMEDIATE_PUBLIC_AFFECT_LABEL_AND_FIX" if sev in {"S3", "S4"}
        else ("DIRECT_1TO1_FAST_RESOLUTION" if sev == "S2" else "MONITOR_NO_AMPLIFICATION")
    )
    out = Path(args.output) if args.output else (state_dir / "CRISIS_PLAYBOOK.md")
    lines = [
        f"# Active Crisis De-Escalation Playbook — {args.brand.strip()} (`{sev}`)",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Trigger Incident:** {args.incident.strip()}",
        f"- **Recommended Posture:** `{action_mode}` (intervene before reinforcement learning tips into network norm learning — Brady et al., 2021)",
        f"- **Draft Safety Gate:** `{'SAFE_TO_PUBLISH' if not blockers else 'HALT_REWRITE_DRAFT'}`",
        "",
        "## 3-Channel First-Response Architecture (Neurologically Grounded)",
        "1. **Social Media (X / Instagram / LinkedIn):** Zero legal threats, zero moral-emotional adjectives; open with plain **Affect Labeling** + exact operational fix + single dedicated resolution channel.",
        "2. **Press / Trade & Regulator Readiness:** Short factual timeline, verifiable QA/batch audit proof, and spokesperson single-voice discipline.",
        "3. **Internal Team / Retail & Dealer Network:** Proactive briefing so store staff and retail partners (Migros/CarrefourSA/dealers) receive clear refund/exchange instructions before escalation.",
        f"- **Committed Remediation:** {args.concrete_remediation or 'MISSING — REQUIRED'}",
    ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    rec = {
        "brand": args.brand.strip(), "severity": sev, "action_mode": action_mode,
        "moral_fuel_hits": moral_hits, "blockers": blockers, "warnings": warnings,
        "gate": "SAFE_TO_PUBLISH" if not blockers else "HALT_REWRITE_DRAFT",
        "report": str(out),
    }
    ledger["crisis_playbook"] = rec
    save_json(path, ledger)
    return {"status": "FAIL" if blockers else ("WARN" if warnings else "PASS"), "crisis_playbook": rec}


# ----------------------------------------------- as-agency-pricing-architect
# Solves the AI Efficiency Paradox (Blair Enns 3-Option Value Ladder), AMI
# 55/25/20 AGI Margin discipline, and Turkey high-inflation TÜFE/ÜFE/FX MSA
# retainer indexation & value-anchored renegotiation.

PRICING_LEDGER = "pricing_architect_ledger.json"
INTERNAL_COST_EXCUSE_RE = re.compile(
    r"\b(?:rent|kira|ofis\s+gider|salary\s+cost|maa[şs]\s+zamm|overhead|saas\s+license|elektrik|our\s+costs\s+went\s+up|maliyetlerimiz\s+artt[ıi])\b",
    re.I,
)


def cmd_price_agi(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / PRICING_LEDGER
    ledger = load_json(path, {})
    agi = round(float(args.gross_revenue) - float(args.pass_throughs or 0.0), 2)
    if agi <= 0:
        raise WorkbenchError("INVALID_AGI", "Agency Gross Income (gross_revenue - pass_throughs) must be > 0.")
    deliv_pct = round((float(args.delivery_cost) / agi) * 100.0, 2)
    oh_pct = round((float(args.overhead_cost) / agi) * 100.0, 2)
    net_profit = round(agi - float(args.delivery_cost) - float(args.overhead_cost), 2)
    net_pct = round((net_profit / agi) * 100.0, 2)
    flags: List[str] = []
    if deliv_pct > 55.0:
        flags.append(f"AMI_DELIVERY_BREACH: Delivery cost is {deliv_pct}% of AGI (AMI target <=55%).")
    if oh_pct > 25.0:
        flags.append(f"AMI_OVERHEAD_BREACH: Overhead is {oh_pct}% of AGI (AMI target <=25%).")
    if net_pct < 20.0:
        flags.append(f"AMI_PROFIT_BELOW_TARGET: Net margin is {net_pct}% of AGI (AMI healthy target >=20%).")
    critical = deliv_pct > 60.0 or net_pct < 12.0
    rec = {
        "client": args.client.strip(),
        "agi": agi,
        "delivery_pct": deliv_pct,
        "overhead_pct": oh_pct,
        "net_profit": net_profit,
        "net_margin_pct": net_pct,
        "ami_benchmark": "55% delivery / 25% overhead / 20% net profit",
        "health": "MARGIN_EROSION_CRITICAL" if critical else ("WATCH" if flags else "HEALTHY_AMI"),
        "flags": flags,
        "updated_at": utc_now_iso(),
    }
    ledger["agi"] = rec
    save_json(path, ledger)
    return {"status": "FAIL" if critical else ("WARN" if flags else "PASS"), "agi_audit": rec}


def cmd_price_ai_options(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / PRICING_LEDGER
    ledger = load_json(path, {})
    legacy = float(args.legacy_monthly_fee)
    ai_cut = max(0.0, min(90.0, float(args.ai_hours_reduction_pct)))
    hourly_paradox_loss = round(legacy * (ai_cut / 100.0), 2)
    opt1 = round(legacy * 0.95, 2)
    opt2 = round(legacy * 1.18, 2)
    opt3 = round(legacy * 1.55, 2)
    options = [
        {"tier": "Option 1 — Base Bounded Retainer", "monthly_fee": opt1,
         "structure": "Fixed monthly deliverables with strict out-of-scope addendum wall (zero rollover)."},
        {"tier": "Option 2 — Target-Margin AI-Velocity Subscription (Recommended)", "monthly_fee": opt2,
         "structure": f"Output-based deliverables + Karbonat Marka Takımı & proprietary AI-hybrid workflow ({ai_cut:.0f}% faster turnaround priced on velocity, not hours)."},
        {"tier": "Option 3 — High Anchor Value + Outcome Hybrid", "monthly_fee": opt3,
         "structure": "Full 4-pillar Brand Architecture + guaranteed senior Head of Strategy access + KPI upside bonus."},
    ]
    rec = {
        "client": args.client.strip(),
        "currency": args.currency.upper(),
        "legacy_monthly_fee": legacy,
        "ai_hours_reduction_pct": ai_cut,
        "hourly_paradox_revenue_lost_per_month": hourly_paradox_loss,
        "blair_enns_3_options": options,
        "updated_at": utc_now_iso(),
    }
    ledger["ai_options"] = rec
    save_json(path, ledger)
    return {"status": "OK", "pricing_options": rec}


def cmd_price_inflation_msa(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / PRICING_LEDGER
    ledger = load_json(path, {})
    base = float(args.base_monthly_fee)
    tufe = float(args.annual_tufe_pct)
    fx = float(args.annual_fx_pct or 0.0)
    composite_annual = round((0.65 * tufe) + (0.35 * fx), 2) if fx > 0 else round(tufe, 2)
    periods = 4 if args.cadence == "quarterly" else 2
    step_pct = round(composite_annual / periods, 2)
    adjusted_next = round(base * (1.0 + step_pct / 100.0), 2)
    clauses = [
        f"Automatic {args.cadence} fee indexation tied to official TÜFE ({tufe}%)" + (f" / FX ({fx}%) 65:35 composite (+{step_pct}%/period)." if fx > 0 else f" (+{step_pct}%/period)."),
        "No Rollover Hours: Unused monthly capacity does not carry forward.",
        "IP & Source-File Transfer Only Upon Full Payment of all invoices.",
        "60-day written termination notice + kill-fee protection for active production.",
        "Karbonat Policy: Retainer partnership min. 12 months; zero unpaid project-based pitches.",
    ]
    rec = {
        "client": args.client.strip(),
        "cadence": args.cadence,
        "base_monthly_fee": base,
        "composite_annual_index_pct": composite_annual,
        "per_period_step_pct": step_pct,
        "next_period_fee": adjusted_next,
        "mandatory_msa_clauses": clauses,
        "updated_at": utc_now_iso(),
    }
    ledger["inflation_msa"] = rec
    save_json(path, ledger)
    return {"status": "OK", "inflation_msa": rec}


def cmd_price_renegotiate(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / PRICING_LEDGER
    ledger = load_json(path, {})
    rationale = args.value_rationale.strip()
    if INTERNAL_COST_EXCUSE_RE.search(rationale):
        return {
            "status": "FAIL",
            "error_code": "INTERNAL_COST_EXCUSE_BLOCKED",
            "message": "AMI / Blair Enns Rule: NEVER justify a fee increase by citing internal rent, salaries, or overhead. Re-anchor strictly on delivered client outcomes, AI speed-to-market, and senior Marka Takımı access.",
        }
    out = Path(args.output) if args.output else (state_dir / "PRICING_ARCHITECTURE.md")
    agi = ledger.get("agi")
    opts = ledger.get("ai_options")
    msa = ledger.get("inflation_msa")
    lines = [
        f"# Agency Pricing & Retainer Renegotiation Brief — {args.client.strip()}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Runway Notice:** `{args.notice_days}` days before renewal (AMI target: 30–60 days)",
        f"- **Value-Anchored Narrative (Zero Internal-Cost Excuses):** {rationale}",
        f"- **Delivered Commercial Outcomes:** {args.delivered_outcomes.strip()}",
        "",
    ]
    if agi:
        lines += [
            "## 1. AMI 55/25/20 AGI Margin Audit",
            f"- **AGI:** `{agi['agi']:,.2f}` | **Delivery:** `{agi['delivery_pct']}%` | **Overhead:** `{agi['overhead_pct']}%` | **Net Margin:** `{agi['net_margin_pct']}%` (`{agi['health']}`)",
            "",
        ]
    if opts:
        lines += [
            f"## 2. Solving the AI Efficiency Paradox (Blair Enns 3-Option Ladder · {opts['currency']})",
            f"- **Hourly Billing Trap Loss ({opts['ai_hours_reduction_pct']}% AI speed gain):** `-{opts['hourly_paradox_revenue_lost_per_month']:,.2f} {opts['currency']}/mo` if billed hourly!",
        ]
        for o in opts["blair_enns_3_options"]:
            lines.append(f"- **{o['tier']} — `{o['monthly_fee']:,.2f} {opts['currency']}/mo`:** {o['structure']}")
        lines.append("")
    if msa:
        lines += [
            f"## 3. High-Inflation MSA Guardrails ({msa['cadence'].title()} Indexation)",
            f"- **Base:** `{msa['base_monthly_fee']:,.2f}` → **Next Period (`+{msa['per_period_step_pct']}%`):** `{msa['next_period_fee']:,.2f}`",
        ]
        for c in msa["mandatory_msa_clauses"]:
            lines.append(f"- {c}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"status": "PASS", "gate": "READY_FOR_RENEWAL_MEETING", "report": str(out)}


# ----------------------------------------------- as-idea-divergence-engine
# Anti-Mode-Collapse Creative Territory Engine grounded in Goldenberg, Mazursky
# & Solomon (Marketing Science 1999: 6 templates / 16 sub-versions explaining
# 89% of award-winning ads vs 2.5% control), Koestler Bisociation, Zhang et al.
# (2025) Verbalized Tail Sampling, Porter Trade-Offs & ESOMAR synthetic guard.

IDEA_LEDGER = "idea_divergence_ledger.json"

GOLDENBERG_TEMPLATES: Dict[str, List[str]] = {
    "pictorial-analogy": ["replacement", "extreme-analogy"],
    "extreme-situation": ["absurd-alternative", "extreme-attribute", "extreme-worth"],
    "consequences": ["extreme-consequences", "inverted-consequences"],
    "competition": ["attribute-in-competition", "worth-in-competition", "uncommon-use"],
    "interactive-experiment": ["activation", "imaginary-experiment"],
    "dimensionality-alteration": ["new-parameter-connection", "multiplication", "division", "time-leap"],
}


def _token_set(text: str) -> set:
    return {w for w in re.findall(r"[a-z0-9çğıöşü]+", _fold(text)) if len(w) >= 3}


def cmd_idea_box(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / IDEA_LEDGER
    if path.is_file() and not args.force:
        raise WorkbenchError("IDEA_BOX_EXISTS", "An ideation box is already open (pass --force to replace).")
    ledger = {
        "brand": args.brand.strip(),
        "brief_tension": args.brief_tension.strip(),
        "banned_cliches": [c.strip() for c in (args.ban_cliche or []) if c.strip()],
        "seeds": [],
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {
        "status": "OK",
        "brand": ledger["brand"],
        "goldenberg_templates": GOLDENBERG_TEMPLATES,
        "next": "Add 3-6 orthogonal seeds via idea-seed using distinct Goldenberg templates, Koestler matrices & tail probabilities (p < 0.20), then run idea-novelty.",
    }


def cmd_idea_seed(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / IDEA_LEDGER
    if not path.is_file():
        raise WorkbenchError("NO_IDEA_BOX", "Open a morphological box with idea-box first.")
    ledger = load_json(path, {})
    tpl = args.template
    valid_subs = GOLDENBERG_TEMPLATES[tpl]
    sub = args.sub_version or valid_subs[0]
    if sub not in valid_subs:
        raise WorkbenchError("INVALID_SUB_VERSION", f"Sub-version '{sub}' is not valid for '{tpl}'.", {"valid": valid_subs})
    if args.synthetic_persona_claim and not args.verbatim_grounded:
        raise WorkbenchError(
            "UNGROUNDED_SYNTHETIC_PERSONA",
            "Zero-shot demographic personas collapse to ~55% parity & flatten identity (Wang et al. 2025). Pass --verbatim-grounded with real interview/verbatim evidence (ESOMAR Phase 1 Hypothesis).",
        )
    warnings: List[str] = []
    if args.typicality_prob >= 0.30:
        warnings.append(f"HIGH_TYPICALITY_MODE_RISK: p={args.typicality_prob:.2f} sits near the RLHF statistical mode — resample from the tail (p < 0.20).")
    folded_concept = _fold(f"{args.headline} {args.mechanic}")
    hit_cliches = [c for c in ledger.get("banned_cliches", []) if _fold(c) in folded_concept]
    if hit_cliches:
        warnings.append(f"BANNED_CLICHE_HIT: concept uses banned category cliché(s): {', '.join(hit_cliches)}.")
    sid = f"T{len(ledger['seeds']) + 1}"
    seed = {
        "id": sid,
        "headline": args.headline.strip(),
        "template": tpl,
        "sub_version": sub,
        "koestler_matrix": args.koestler_matrix.strip(),
        "mechanic": args.mechanic.strip(),
        "porter_tradeoff": args.porter_tradeoff.strip(),
        "typicality_prob": round(float(args.typicality_prob), 3),
        "verbatim_grounded": bool(args.verbatim_grounded),
        "warnings": warnings,
        "added_at": utc_now_iso(),
    }
    ledger["seeds"].append(seed)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "WARN" if warnings else "OK", "seed": seed, "seed_count": len(ledger["seeds"]), "warnings": warnings}


def cmd_idea_novelty(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / IDEA_LEDGER
    if not path.is_file():
        raise WorkbenchError("NO_IDEA_BOX", "Open an ideation box with idea-box first.")
    ledger = load_json(path, {})
    seeds = ledger.get("seeds", [])
    if len(seeds) < 3:
        raise WorkbenchError("INSUFFICIENT_SEEDS", f"Add at least 3 seeds before idea-novelty (have {len(seeds)}).")
    collisions: List[Dict[str, Any]] = []
    blockers: List[str] = []
    for i in range(len(seeds)):
        for j in range(i + 1, len(seeds)):
            a, b = seeds[i], seeds[j]
            ta = _token_set(a["headline"] + " " + a["mechanic"])
            tb = _token_set(b["headline"] + " " + b["mechanic"])
            jaccard = round(len(ta & tb) / max(1, len(ta | tb)), 3)
            if jaccard >= 0.50:
                collisions.append({"pair": [a["id"], b["id"]], "jaccard": jaccard, "reason": "HIVEMIND_LEXICAL_OVERLAP"})
                blockers.append(f"HIVEMIND_MODE_COLLAPSE: {a['id']} and {b['id']} overlap too closely (Jaccard={jaccard} >= 0.50) — resample one with a taboo list.")
    unique_templates = {s["template"] for s in seeds}
    if len(unique_templates) < min(3, len(seeds)):
        blockers.append(f"TEMPLATE_COLLAPSE: {len(seeds)} seeds only cover {len(unique_templates)} Goldenberg template(s) — enforce >=3 distinct templates.")
    out = Path(args.output) if args.output else (state_dir / "IDEA_TERRITORIES.md")
    lines = [
        f"# Divergent Creative Territories — {ledger['brand']}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Brief Tension:** {ledger['brief_tension']}",
        f"- **Distinct Goldenberg Templates Covered:** `{len(unique_templates)} / 6` | **Novelty Gate:** `{'ORTHOGONAL_PASS' if not blockers else 'MODE_COLLAPSE_DETECTED'}`",
        "",
        "| ID | Headline | Goldenberg Template (Sub) | Koestler Matrix | Tail p | Porter Explicit Trade-Off |",
        "|---|---|---|---|---|---|",
    ]
    for s in seeds:
        lines.append(f"| {s['id']} | {s['headline']} | `{s['template']}` ({s['sub_version']}) | {s['koestler_matrix']} | {s['typicality_prob']} | {s['porter_tradeoff']} |")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "PASS" if not blockers else "FAIL",
        "gate": "ORTHOGONAL_PASS" if not blockers else "MODE_COLLAPSE_DETECTED",
        "unique_templates": len(unique_templates),
        "collisions": collisions,
        "blockers": blockers,
        "report": str(out),
    }


# ----------------------------------------------- as-strategy-concept-comparator
# Debiased side-by-side strategy & concept comparison: Zheng et al. (NeurIPS 2023)
# position-swapped pairwise matches + Bradley-Terry MLE ranking + Pugh Matrix
# vs Datum + Wardley evolution + Roger Martin WWHTBT falsification tests.

CMP_LEDGER = "concept_comparator_ledger.json"
CMP_CRITERIA = ("originality", "strategic-advantage", "cultural-consonance", "feasibility")
WARDLEY_STAGES = ("genesis", "custom", "product", "commodity")


def _bradley_terry_mle(ids: List[str], wins: Dict[Tuple[str, str], float], iters: int = 80) -> Dict[str, float]:
    """Pure-stdlib Minorization-Maximization Bradley-Terry MLE latent strength solver."""
    p = {i: 1.0 for i in ids}
    totals: Dict[str, float] = {i: 0.0 for i in ids}
    n_pairs: Dict[Tuple[str, str], float] = {}
    for (a, b), w in wins.items():
        totals[a] = totals.get(a, 0.0) + w
        key = (a, b) if a < b else (b, a)
        n_pairs[key] = n_pairs.get(key, 0.0) + w
    for _ in range(iters):
        new_p: Dict[str, float] = {}
        for i in ids:
            denom = 0.0
            for j in ids:
                if i == j:
                    continue
                key = (i, j) if i < j else (j, i)
                nij = n_pairs.get(key, 0.0)
                if nij > 0:
                    denom += nij / (p[i] + p[j])
            new_p[i] = (totals[i] + 0.05) / (denom + 0.05)
        geo = math.exp(sum(math.log(max(v, 1e-9)) for v in new_p.values()) / max(1, len(new_p)))
        p = {k: v / geo for k, v in new_p.items()}
    return {k: round(math.log(max(v, 1e-9)), 3) for k, v in p.items()}


def cmd_cmp_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / CMP_LEDGER
    if path.is_file() and not args.force:
        raise WorkbenchError("CMP_EXISTS", "A comparison tournament is already open (pass --force to replace).")
    ledger = {
        "question": args.question.strip(),
        "datum_id": (args.datum_id or "C1").strip(),
        "candidates": {},
        "matches": [],
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {"status": "OK", "question": ledger["question"], "datum_id": ledger["datum_id"]}


def cmd_cmp_add(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / CMP_LEDGER
    if not path.is_file():
        raise WorkbenchError("NO_CMP", "Initialize a comparison via cmp-open first.")
    ledger = load_json(path, {})
    cid = f"C{len(ledger['candidates']) + 1}"
    summary = args.summary.strip()
    wc = len(summary.split())
    warnings: List[str] = []
    if wc > 220 or wc < 15:
        warnings.append(f"VERBOSITY_SKEW_WARNING: summary is {wc} words — normalize all candidates to similar length to prevent verbosity bias.")
    cand = {
        "id": cid,
        "name": args.name.strip(),
        "summary": summary,
        "word_count": wc,
        "tradeoff": args.tradeoff.strip(),
        "wardley_stage": args.wardley_stage,
        "wwhtbt": args.wwhtbt.strip(),
        "cheapest_test": args.cheapest_test.strip(),
    }
    ledger["candidates"][cid] = cand
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "WARN" if warnings else "OK", "candidate": cand, "warnings": warnings}


def cmd_cmp_match(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / CMP_LEDGER
    if not path.is_file():
        raise WorkbenchError("NO_CMP", "Initialize a comparison via cmp-open first.")
    ledger = load_json(path, {})
    a, b = args.candidate_a.strip(), args.candidate_b.strip()
    if a == b or a not in ledger["candidates"] or b not in ledger["candidates"]:
        raise WorkbenchError("INVALID_CANDIDATE", f"Both '{a}' and '{b}' must be distinct registered candidate IDs.")
    w_ab, w_ba = args.order_ab_winner, args.order_ba_winner
    if w_ab == "A" and w_ba == "A":
        sa, sb, flipped = 1.0, 0.0, False
    elif w_ab == "B" and w_ba == "B":
        sa, sb, flipped = 0.0, 1.0, False
    elif w_ab == "TIE" and w_ba == "TIE":
        sa, sb, flipped = 0.5, 0.5, False
    else:
        sa, sb, flipped = 0.5, 0.5, True  # position flip neutralized to 0.5-0.5 tie
    rec = {
        "a": a, "b": b, "criterion": args.criterion,
        "order_ab_winner": w_ab, "order_ba_winner": w_ba,
        "score_a": sa, "score_b": sb, "position_flipped": flipped,
        "rationale": (args.rationale or "").strip(),
    }
    ledger["matches"].append(rec)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "WARN" if flipped else "OK", "match": rec, "position_flipped": flipped}


def cmd_cmp_rank(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / CMP_LEDGER
    if not path.is_file():
        raise WorkbenchError("NO_CMP", "Initialize a comparison via cmp-open first.")
    ledger = load_json(path, {})
    cands = ledger["candidates"]
    matches = ledger["matches"]
    if len(cands) < 2 or not matches:
        raise WorkbenchError("INSUFFICIENT_MATCHES", "Register >=2 candidates and >=1 position-swapped match before cmp-rank.")
    ids = sorted(cands.keys())
    overall_wins: Dict[Tuple[str, str], float] = {}
    crit_wins: Dict[str, Dict[Tuple[str, str], float]] = {c: {} for c in CMP_CRITERIA}
    flips = sum(1 for m in matches if m["position_flipped"])
    flip_rate = round((flips / len(matches)) * 100.0, 1)
    for m in matches:
        a, b = m["a"], m["b"]
        overall_wins[(a, b)] = overall_wins.get((a, b), 0.0) + m["score_a"]
        overall_wins[(b, a)] = overall_wins.get((b, a), 0.0) + m["score_b"]
        cw = crit_wins[m["criterion"]]
        cw[(a, b)] = cw.get((a, b), 0.0) + m["score_a"]
        cw[(b, a)] = cw.get((b, a), 0.0) + m["score_b"]
    bt_overall = _bradley_terry_mle(ids, overall_wins)
    bt_by_crit = {c: _bradley_terry_mle(ids, crit_wins[c]) for c in CMP_CRITERIA}
    ranked = sorted(ids, key=lambda x: (-bt_overall[x], x))
    datum = ledger["datum_id"] if ledger["datum_id"] in cands else ranked[-1]

    # Pugh matrix (+ / 0 / - relative to Datum per criterion)
    pugh: Dict[str, Dict[str, str]] = {}
    for cid in ranked:
        row: Dict[str, str] = {}
        for cr in CMP_CRITERIA:
            diff = bt_by_crit[cr][cid] - bt_by_crit[cr][datum]
            row[cr] = "0" if cid == datum else ("+" if diff > 0.15 else ("-" if diff < -0.15 else "0"))
        pugh[cid] = row

    # Pareto-diverse Parent B selection (beats Parent A on A's weakest criterion if possible)
    parent_a = ranked[0]
    a_weakest_crit = min(CMP_CRITERIA, key=lambda cr: bt_by_crit[cr][parent_a])
    others = [c for c in ranked if c != parent_a]
    parent_b = max(others, key=lambda c: (bt_by_crit[a_weakest_crit][c] - bt_by_crit[a_weakest_crit][parent_a], bt_overall[c]))

    warnings = [f"HIGH_POSITION_FLIP_BIAS: {flip_rate}% of matches flipped on order swap (>25%) — sharpen candidate contrast."] if flip_rate > 25.0 else []
    out = Path(args.output) if args.output else (state_dir / "CONCEPT_COMPARISON.md")
    lines = [
        f"# Debiased Strategy & Concept Comparison — {ledger['question']}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Matches Evaluated:** `{len(matches)}` | **Position-Flip Rate:** `{flip_rate}%` | **Datum:** `{datum}`",
        f"- **Bradley-Terry #1 (Parent A):** `{parent_a}` ({cands[parent_a]['name']}) · **Pareto-Diverse Parent B (strongest on A's weakest axis `{a_weakest_crit}`):** `{parent_b}` ({cands[parent_b]['name']})",
        "",
        "## Bradley-Terry Ranking & Pugh Matrix (vs. Datum)",
        "| Rank | ID | Concept | BT Score | Originality | Advantage | Consonance | Feasibility | Wardley | Explicit Trade-Off |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for idx, cid in enumerate(ranked, 1):
        c = cands[cid]
        pr = pugh[cid]
        lines.append(f"| {idx} | {cid} | {c['name']} | `{bt_overall[cid]:+.3f}` | {pr['originality']} | {pr['strategic-advantage']} | {pr['cultural-consonance']} | {pr['feasibility']} | `{c['wardley_stage']}` | {c['tradeoff']} |")
    lines += ["", "## Roger Martin WWHTBT Falsification Matrix"]
    for cid in ranked[:4]:
        c = cands[cid]
        lines.append(f"- **{cid} ({c['name']}):** *Must Be True:* {c['wwhtbt']} → *Cheapest 7-Day Test:* {c['cheapest_test']}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "WARN" if warnings else "PASS",
        "ranking": [{"id": cid, "name": cands[cid]["name"], "bt_score": bt_overall[cid], "pugh": pugh[cid]} for cid in ranked],
        "parent_a": parent_a,
        "parent_b": parent_b,
        "parent_a_weakest_criterion": a_weakest_crit,
        "position_flip_rate_pct": flip_rate,
        "warnings": warnings,
        "report": str(out),
    }


# ----------------------------------------------- as-integrative-synthesizer
# Roger Martin & Jennifer Riel Integrative Thinking (Hidden Gem, Double Down,
# Decomposition) + Anti-Compromise Circuit Breaker (Hybrid C graduates ONLY if
# it beats BOTH Parent A and Parent B in position-swapped matches).

SYN_LEDGER = "integrative_synthesis_ledger.json"
SYN_PATHWAYS = ("hidden-gem", "double-down", "decomposition")


def cmd_syn_open(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / SYN_LEDGER
    if path.is_file() and not args.force:
        raise WorkbenchError("SYN_EXISTS", "An integrative synthesis session is already open (pass --force to replace).")
    ledger = {
        "parent_a": args.parent_a.strip(),
        "parent_b": args.parent_b.strip(),
        "core_tension": args.core_tension.strip(),
        "hybrids": [],
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    return {"status": "OK", "core_tension": ledger["core_tension"],
            "next": "Draft candidate hybrids via syn-draft (hidden-gem | double-down | decomposition), then gate via syn-verify."}


def cmd_syn_draft(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / SYN_LEDGER
    if not path.is_file():
        raise WorkbenchError("NO_SYN", "Initialize synthesis with syn-open first.")
    ledger = load_json(path, {})
    tradeoff = args.porter_tradeoff.strip()
    if len(tradeoff.split()) < 4:
        raise WorkbenchError("MISSING_TRADEOFF", "Hybrid must declare an explicit Porter trade-off (>=4 words stating what it deliberately refuses to do).")
    hid = f"HC{len(ledger['hybrids']) + 1}"
    rec = {
        "id": hid,
        "pathway": args.pathway,
        "title": args.title.strip(),
        "gem_from_a": args.gem_from_a.strip(),
        "gem_from_b": args.gem_from_b.strip(),
        "unifying_mechanism": args.unifying_mechanism.strip(),
        "porter_tradeoff": tradeoff,
        "verification": None,
    }
    ledger["hybrids"].append(rec)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "OK", "hybrid": rec}


def cmd_syn_verify(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / SYN_LEDGER
    if not path.is_file():
        raise WorkbenchError("NO_SYN", "Initialize synthesis with syn-open first.")
    ledger = load_json(path, {})
    target = next((h for h in ledger["hybrids"] if h["id"] == args.hybrid_id), None)
    if not target:
        raise WorkbenchError("UNKNOWN_HYBRID", f"Hybrid '{args.hybrid_id}' not found.")
    va = float(args.win_rate_vs_a)
    vb = float(args.win_rate_vs_b)
    blockers: List[str] = []
    if va <= 50.0:
        blockers.append(f"LOST_TO_PARENT_A: Hybrid win rate vs Parent A is {va}% (must be >50% after position-swapped judging).")
    if vb <= 50.0:
        blockers.append(f"LOST_TO_PARENT_B: Hybrid win rate vs Parent B is {vb}% (must be >50% after position-swapped judging).")
    if not args.rumelt_consistent:
        blockers.append("RUMELT_CONSISTENCY_FAIL: Hybrid introduces contradictory tone, channel, or budget policies.")
    if args.new_fatal_flaw:
        blockers.append("NEW_FATAL_FEASIBILITY_FLAW: Synthesis introduced a fatal feasibility or compliance risk.")
    gate = "SYNTHESIS_GRADUATED" if not blockers else "COMPROMISE_REJECTED_KEEP_PARENT_A"
    target["verification"] = {
        "win_rate_vs_a": va, "win_rate_vs_b": vb,
        "rumelt_consistent": bool(args.rumelt_consistent),
        "new_fatal_flaw": bool(args.new_fatal_flaw),
        "gate": gate, "blockers": blockers, "checked_at": utc_now_iso(),
    }
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {"status": "PASS" if not blockers else "FAIL", "hybrid_id": target["id"], "gate": gate, "blockers": blockers}


def cmd_syn_report(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / SYN_LEDGER
    if not path.is_file():
        raise WorkbenchError("NO_SYN", "Initialize synthesis with syn-open first.")
    ledger = load_json(path, {})
    out = Path(args.output) if args.output else (state_dir / "INTEGRATIVE_SYNTHESIS.md")
    graduated = [h for h in ledger["hybrids"] if (h.get("verification") or {}).get("gate") == "SYNTHESIS_GRADUATED"]
    lines = [
        "# Integrative Strategy & Concept Synthesis (A + B → Verified Hybrid C)",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Parent A:** {ledger['parent_a']}",
        f"- **Parent B:** {ledger['parent_b']}",
        f"- **Either/Or Strategic Tension:** {ledger['core_tension']}",
        f"- **Outcome:** `{'HYBRID_GRADUATED' if graduated else 'KEEP_PARENT_A_NO_VALID_HYBRID'}`",
        "",
        "| ID | Pathway | Hybrid Title | Gem A | Gem B | Explicit Trade-Off | Verification Gate |",
        "|---|---|---|---|---|---|---|",
    ]
    for h in ledger["hybrids"]:
        vg = (h.get("verification") or {}).get("gate", "UNVERIFIED")
        lines.append(f"| {h['id']} | `{h['pathway']}` | {h['title']} | {h['gem_from_a']} | {h['gem_from_b']} | {h['porter_tradeoff']} | `{vg}` |")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"status": "PASS" if graduated else "WARN", "graduated_count": len(graduated), "report": str(out)}


# ----------------------------------------------- as-geo-share-of-model
# Grounded in Princeton KDD 2024 GEO (Aggarwal et al.: +40.9% quotes, +30.6%
# stats, +28.0% fluency, +27.5% citations, -8.3% keyword stuffing), Muck Rack
# (82-89% earned media), Ahrefs (0.664 mentions vs 0.218 backlinks), Profound
# (11% ChatGPT<->Answer-Engine overlap) & Jellyfish Share of Model™.

GEO_LEDGER = "geo_share_of_model.json"
GEO_ENGINES = ("chatgpt", "answer-engine", "gemini", "claude")


def cmd_geo_audit(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / GEO_LEDGER
    ledger = load_json(path, {"brand": args.brand.strip(), "category": args.category.strip(), "engines": {}})
    ledger["brand"] = args.brand.strip()
    ledger["category"] = args.category.strip()
    if not (0 <= args.client_som_pct <= 100) or not (0 <= args.leader_som_pct <= 100):
        raise WorkbenchError("INVALID_PCT", "Share of Model percentages must be 0..100.")
    gap = round(args.client_som_pct - args.leader_som_pct, 1)
    rec = {
        "engine": args.engine,
        "client_som_pct": args.client_som_pct,
        "leader_name": args.leader_name.strip(),
        "leader_som_pct": args.leader_som_pct,
        "som_gap_pts": gap,
        "hallucination_detected": bool(args.hallucination_detected),
        "dominant_citation_surface": (args.dominant_citation_surface or "editorial/wikipedia/community").strip(),
        "updated_at": utc_now_iso(),
    }
    ledger["engines"][args.engine] = rec
    save_json(path, ledger)
    warnings: List[str] = []
    if args.hallucination_detected:
        warnings.append(f"LLM_HALLUCINATION_ALERT: {args.engine} reports inaccurate facts/pricing for {ledger['brand']} — prioritize Wikidata/schema & authoritative proof-hub repair.")
    if len(ledger["engines"]) == 1:
        warnings.append("SINGLE_ENGINE_BLIND_SPOT: Only ~11% of cited domains overlap between conversational and citation-first AI answer engines (Profound) — audit at least 2-4 engines.")
    return {"status": "WARN" if warnings else "OK", "engine_audit": rec, "engines_audited": sorted(ledger["engines"].keys()), "warnings": warnings}


def cmd_geo_proof_check(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / GEO_LEDGER
    ledger = load_json(path, {})
    if args.file:
        fp = Path(args.file)
        if not fp.is_file():
            raise WorkbenchError("FILE_NOT_FOUND", f"Content file not found: {fp}")
        text = fp.read_text(encoding="utf-8", errors="replace")
    else:
        text = (args.text or "").strip()
    if not text:
        raise WorkbenchError("EMPTY_CONTENT", "Provide --file or --text for GEO proof-block auditing.")
    words = [w for w in re.findall(r"[a-z0-9çğıöşü]+", _fold(text)) if len(w) >= 4]
    total_w = max(1, len(words))
    freq: Dict[str, int] = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    top_word, top_cnt = max(freq.items(), key=lambda kv: kv[1]) if freq else ("", 0)
    top_density = round((top_cnt / total_w) * 100.0, 2)
    has_quotes = bool(re.search(r"[\"“”«»][^\"“”«»]{15,}[\"“”«»]", text))
    has_stats = bool(re.search(r"\b\d+(?:[.,]\d+)?\s*(?:%|(?:tl|usd|eur|milyon|milyar|x|kat)\b)", text, re.I))
    has_citations = bool(re.search(r"(?:https?://|\[[^\]]+\]\([^)]+\)|\((?:[A-Z][a-z]+|IPA|IAB|TÜİK|Deloitte|Kantar)[^)]*\d{4}\))", text))
    blockers: List[str] = []
    warnings: List[str] = []
    if top_density > 4.5 and top_cnt >= 5:
        blockers.append(f"GEO_KEYWORD_STUFFING_PENALTY: '{top_word}' repeats at {top_density}% density — Princeton KDD 2024 proved keyword stuffing HURTS AI visibility (-8.3%).")
    if not has_quotes:
        warnings.append("MISSING_EXPERT_QUOTES: Princeton KDD 2024 found Quotation Addition is the #1 visibility lever (+40.9% PAWC lift).")
    if not has_stats:
        warnings.append("MISSING_STATISTICS: Adding concrete sourced statistics lifts AI visibility +30.6%.")
    if not has_citations:
        warnings.append("MISSING_SOURCE_CITATIONS: Explicit inline citations lift AI visibility +27.5% (+115% for #5 challengers).")
    score = (35 if has_quotes else 0) + (30 if has_stats else 0) + (25 if has_citations else 0) + (10 if not blockers else 0)
    rec = {
        "geo_readiness_score": score,
        "has_expert_quotes": has_quotes,
        "has_statistics": has_stats,
        "has_citations": has_citations,
        "max_keyword_density_pct": top_density,
        "top_repeated_term": top_word,
        "blockers": blockers,
        "warnings": warnings,
    }
    ledger["proof_check"] = rec
    save_json(path, ledger)
    return {"status": "FAIL" if blockers else ("WARN" if warnings else "PASS"), "proof_check": rec}


def cmd_geo_playbook(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / GEO_LEDGER
    ledger = load_json(path, {})
    if not ledger:
        raise WorkbenchError("NO_GEO_DATA", "Run geo-audit or geo-proof-check first.")
    out = Path(args.output) if args.output else (state_dir / "GEO_SHARE_OF_MODEL.md")
    lines = [
        f"# GEO / AEO Share-of-Model™ Strategy — {ledger.get('brand', 'Client Brand')} ({ledger.get('category', 'Category')})",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        "*Grounded in Princeton KDD 2024 GEO, Muck Rack (82–89% earned media), Ahrefs (0.664 mentions vs 0.218 backlinks) & Profound (11% cross-engine domain overlap).*",
        "",
    ]
    if ledger.get("engines"):
        lines += [
            "## 1. Multi-Engine Share-of-Model™ Competitive Audit",
            "| Engine | Client SoM % | Category Leader | Leader SoM % | Gap | Hallucination | Dominant Citation Surface |",
            "|---|---|---|---|---|---|---|",
        ]
        for eng, r in sorted(ledger["engines"].items()):
            lines.append(f"| `{eng}` | {r['client_som_pct']}% | {r['leader_name']} | {r['leader_som_pct']}% | `{r['som_gap_pts']:+.1f}` | {'YES' if r['hallucination_detected'] else 'No'} | {r['dominant_citation_surface']} |")
        lines.append("")
    if ledger.get("proof_check"):
        pc = ledger["proof_check"]
        lines += [
            "## 2. Princeton KDD 2024 Proof-Block Readiness",
            f"- **GEO Readiness Score:** `{pc['geo_readiness_score']} / 100` | **Max Term Density:** `{pc['max_keyword_density_pct']}%` (`{pc['top_repeated_term']}`)",
            f"- **Levers Present:** Expert Quotes (`+40.9%`): `{pc['has_expert_quotes']}` · Sourced Stats (`+30.6%`): `{pc['has_statistics']}` · Citations (`+27.5%`): `{pc['has_citations']}`",
            "",
        ]
    lines += [
        "## 3. Creative & Brand Strategy Retainer Actions (Not a Plugin SEO Checklist)",
        "1. **CEP → Conversational Prompt Ownership:** Map every buying situation into natural-language prompts and front-load 40–60 word answer blocks.",
        "2. **Surround-Sound Earned Consensus (82–89% of Citations):** Orchestrate tier-1 press, YouTube creator reviews (0.737 correlation), Wikipedia/Wikidata entity hygiene, and authentic Turkish community/review resolution.",
        "3. **Agentic Commerce SKU Readiness:** Expose structured pricing, specs, warranty & return JSON-LD + `/llms.txt` so AI shopping agents can recommend the brand frictionlessly.",
    ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"status": "PASS", "report": str(out)}


# ----------------------------------------------- v5.8.0 Karbonat Full-Agency OS
# Covers all 3 phases: (1) COO Ops / HHI / QBR / AI Rights Contract Governor,
# (2) Talent Vampire / Triple-Bid / PPM / Sonic Audio / Turkish Verbal Studio,
# (3) B2B2C Multi-Stakeholder Matrix / Media Attention Referee / Procurement
#     Give-Get Room & Category Semiotic Codes.

def cmd_agency_ops_hhi(args: argparse.Namespace) -> Dict[str, Any]:
    """COO Marka Takımı Ops: Client Revenue Concentration (HHI + >20% fragility),
    top-1 loss runway stress test, revision-fatigue & SPI 75% utilization / 15% EBITDA gate."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    revs: Dict[str, float] = {}
    for entry in (args.client_rev or []):
        if ":" not in entry:
            raise WorkbenchError("INVALID_CLIENT_REV", f"Expected 'Client:Amount', got '{entry}'.")
        c, val = entry.rsplit(":", 1)
        revs[c.strip()] = float(val.strip())
    if not revs:
        raise WorkbenchError("NO_CLIENTS", "Provide at least one --client-rev 'Client:Amount'.")
    total_rev = sum(revs.values())
    if total_rev <= 0:
        raise WorkbenchError("INVALID_REVENUE", "Total revenue must be > 0.")
    shares = {c: round((v / total_rev) * 100.0, 2) for c, v in revs.items()}
    hhi = round(sum(s * s for s in shares.values()), 1)  # 0..10000
    top_client, top_share = max(shares.items(), key=lambda kv: kv[1])
    remaining_rev = round(total_rev - revs[top_client], 2)
    fixed_cost = float(args.monthly_fixed_cost or 0.0)
    top1_surplus = round(remaining_rev - fixed_cost, 2) if fixed_cost > 0 else None

    blockers: List[str] = []
    warnings: List[str] = []
    if top_share > 20.0:
        blockers.append(f"CLIENT_CONCENTRATION_FRAGILITY: '{top_client}' is {top_share}% of agency revenue (>20% single-client fragility threshold; HHI={hhi}).")
    if top1_surplus is not None and top1_surplus < 0:
        blockers.append(f"TOP1_LOSS_DEFICIT: Losing '{top_client}' leaves a monthly deficit of {top1_surplus:,.2f} against fixed costs.")
    if args.utilization_pct is not None and args.utilization_pct < 75.0:
        warnings.append(f"SPI_UTILIZATION_LOW: Utilization {args.utilization_pct}% is below SPI healthy floor (75%; 2026 avg 67.6%).")
    if args.ebitda_pct is not None and args.ebitda_pct < 15.0:
        warnings.append(f"SPI_EBITDA_LOW: EBITDA {args.ebitda_pct}% is below healthy independent floor (15%; 2026 avg 9.9%).")
    if args.revision_rounds is not None and args.revision_rounds > 3:
        blockers.append(f"REVISION_CREEP_CHANGE_ORDER: {args.revision_rounds} revision rounds (>3 cap) — issue formal Change Order before next round.")
    if args.weekend_overtime_weeks and args.weekend_overtime_weeks >= 2:
        warnings.append(f"TURNOVER_RISK_SIGNAL: {args.weekend_overtime_weeks} consecutive overtime weeks threatens Karbonat's low-turnover Marka Takımı advantage (IPA 2025 creative turnover 27.6%).")

    out = Path(args.output) if args.output else (state_dir / "COO_OPS_DASHBOARD.md")
    lines = [
        "# COO Marka Takımı Operations & Concentration Dashboard",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Total Monthly Revenue:** `{total_rev:,.2f}` | **HHI Concentration:** `{hhi}` | **Top Client:** `{top_client}` (`{top_share}%`)",
        f"- **Top-1 Loss Stress Surplus:** `{top1_surplus:,.2f}`" if top1_surplus is not None else "- **Top-1 Loss Stress:** provide `--monthly-fixed-cost` to model cash buffer",
        f"- **Ops Gate:** `{'OPS_HEALTHY' if not blockers else 'OPS_RED_ALERT'}`",
    ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "hhi": hhi, "top_client": top_client, "top_share_pct": top_share,
        "top1_loss_surplus": top1_surplus, "shares": shares,
        "blockers": blockers, "warnings": warnings, "report": str(out),
    }


def cmd_agency_qbr_shield(args: argparse.Namespace) -> Dict[str, Any]:
    """Account Health & CMO Transition QBR Shield (ANA 7.3-8.1yr tenure vs $204k pitch cost)."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    proofs = [p.strip() for p in (args.value_proof or []) if p.strip()]
    blockers: List[str] = []
    warnings: List[str] = []
    if args.senior_contacts < 3 and args.cmo_tenure_months >= 30:
        blockers.append(f"CMO_TRANSITION_CHURN_RISK: Only {args.senior_contacts} senior contacts (<3) while CMO tenure is {args.cmo_tenure_months} months (>=30m transition zone) — single-champion risk.")
    elif args.senior_contacts < 3:
        warnings.append(f"THIN_RELATIONSHIP_DEPTH: Expand to >=3 senior client contacts (have {args.senior_contacts}).")
    if len(proofs) < 5:
        blockers.append(f"THIN_VALUE_LEDGER: QBR needs >=5 cold-readable 12-month commercial/brand proofs for an incoming CMO (have {len(proofs)}).")
    out = Path(args.output) if args.output else (state_dir / "ACCOUNT_QBR_SHIELD.md")
    lines = [
        f"# Account Health & CMO Transition QBR Shield — {args.client.strip()}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Senior Contacts:** `{args.senior_contacts}` | **CMO Tenure:** `{args.cmo_tenure_months}` months | **12-Month Value Proofs:** `{len(proofs)}/5`",
        f"- **Retention Gate:** `{'RETENTION_SHIELDED' if not blockers else 'ACCOUNT_AT_RISK'}`",
        "",
        "## Cold-Readable Value Ledger",
    ] + [f"- {p}" for p in proofs]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "gate": "RETENTION_SHIELDED" if not blockers else "ACCOUNT_AT_RISK",
        "blockers": blockers, "warnings": warnings, "report": str(out),
    }


def cmd_agency_ai_contract_lint(args: argparse.Namespace) -> Dict[str, Any]:
    """AI Rights, EU AI Act Article 50 (2 Aug 2026) & MSA Indemnity Contract Linter."""
    fp = Path(args.file)
    if not fp.is_file():
        raise WorkbenchError("FILE_NOT_FOUND", f"Contract file not found: {fp}")
    text = _fold(fp.read_text(encoding="utf-8", errors="replace"))
    required_clauses = {
        "ai_tool_disclosure": (r"(?:ai\s+tool|yapay\s+zeka\s+ara[cç]|synthetic\s+tool|generative\s+model)", "Missing AI tool disclosure clause."),
        "indemnity_cap": (r"(?:cap(?:ped)?\s+(?:at|to)|tazminat\s+[uü]st\s+s[iı]n[iı]r|liability\s+limit|sorumluluk\s+s[iı]n[iı]r)", "Missing liability/indemnity cap (refuse uncapped AI indemnity)."),
        "no_model_training": (r"(?:no\s+(?:model\s+)?training|model\s+e[gğ]itiminde\s+kullan[iı]lmayacak|zero\s+retention)", "Missing guarantee that client brand data will not train third-party models."),
        "talent_clone_limit": (r"(?:voice|likeness|ses\s+ve\s+y[uü]z|klonlama|muvafakat)", "Missing actor/celebrity voice & likeness cloning scope/duration limit."),
        "article50_labeling": (r"(?:article\s+50|madde\s+50|machine[- ]readable|makine\s+okunabilir|deepfake\s+(?:label|beyan)|ai\s+disclosure)", "Missing EU AI Act Art. 50 / TR synthetic labeling responsibility."),
        "ai_revision_ip": (r"(?:copyright|telif\s+sahipli[gğ]i|ip\s+ownership|fikri\s+m[uü]lkiyet)", "Missing AI-assisted revision IP ownership boundary."),
    }
    missing = [msg for _, (pat, msg) in required_clauses.items() if not re.search(pat, text, re.I)]
    if re.search(r"(?:unlimited\s+indemnit|s[iı]n[iı]rs[iı]z\s+tazminat|uncapped\s+liability)", text, re.I):
        missing.insert(0, "UNCAPPED_INDEMNITY_DETECTED: Contract contains unlimited/uncapped indemnity — hard reject before signing.")
    return {
        "status": "PASS" if not missing else "FAIL",
        "gate": "CONTRACT_SAFE" if not missing else "CONTRACT_RISK_BLOCKED",
        "missing_count": len(missing),
        "issues": missing,
    }


def cmd_price_procurement_room(args: argparse.Namespace) -> Dict[str, Any]:
    """Procurement Negotiation Give-Get Room (extension to as-agency-pricing-architect):
    bans unilateral discounts without scope/term/payment trade-offs and protects floor margin."""
    orig = float(args.proposed_fee)
    req_disc = float(args.requested_discount_pct)
    floor_margin = float(args.floor_margin_pct)
    delivery = float(args.delivery_cost)
    discounted_fee = round(orig * (1.0 - req_disc / 100.0), 2)
    margin_after = round(((discounted_fee - delivery) / max(1.0, discounted_fee)) * 100.0, 2)
    gets = [g.strip() for g in (args.get_concession or []) if g.strip()]
    blockers: List[str] = []
    if req_disc > 0 and not gets:
        blockers.append("UNILATERAL_DISCOUNT_BLOCKED: Never grant a procurement discount without a concrete Give-Get trade-off (scope trim, 24-month lock, 15-day payment, or case-study rights).")
    if margin_after < floor_margin:
        blockers.append(f"FLOOR_MARGIN_BREACHED: {req_disc}% discount drops margin to {margin_after}% (below {floor_margin}% floor) — cut deliverables proportionally instead of cutting rate.")
    return {
        "status": "PASS" if not blockers else "FAIL",
        "gate": "GIVE_GET_APPROVED" if not blockers else "REJECT_UNILATERAL_DISCOUNT",
        "discounted_fee": discounted_fee,
        "margin_after_pct": margin_after,
        "get_concessions": gets,
        "blockers": blockers,
    }


def cmd_strat_semiotics_codes(args: argparse.Namespace) -> Dict[str, Any]:
    """Category Visual & Cultural Semiotic Code Map (extension to as-brand-strategy-architect):
    classifies Residual / Dominant / Emergent category codes to find Von Restorff whitespace."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    res = [x.strip() for x in (args.residual or []) if x.strip()]
    dom = [x.strip() for x in (args.dominant or []) if x.strip()]
    emg = [x.strip() for x in (args.emergent or []) if x.strip()]
    if not (dom and emg):
        raise WorkbenchError("INCOMPLETE_SEMIOTICS", "Provide at least one --dominant code (category cliché) and one --emergent code (ownable territory).")
    out = Path(args.output) if args.output else (state_dir / "SEMIOTIC_CODES.md")
    lines = [
        f"# Category Semiotic & Cultural Code Map — {args.category.strip()}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Residual Codes (Fading clichés):** {', '.join(res) or 'none logged'}",
        f"- **Dominant Codes (Sea-of-Sameness traps to break):** {', '.join(dom)}",
        f"- **Emergent Codes (Ownable whitespace territories):** {', '.join(emg)}",
    ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"status": "PASS", "dominant_count": len(dom), "emergent_count": len(emg), "report": str(out)}


# ----------------------------------------------- as-talent-sonic-production
# Covers Karbonat's celebrity/director hero films (Nesine, Pizza Lazza, atyarışı),
# Triple-Bid production comparison, PPM lint, and award-winning Audio/Sonic craft
# (Effie x System1 Cannes 2026 +75% profit / +81% trust / 9x SoundOut brand-name).

def cmd_talent_vampire_check(args: argparse.Namespace) -> Dict[str, Any]:
    """Celebrity Congruence & Vampire-Effect Gate (Scientific Reports Feb 2026; JAMS 46-study meta)."""
    score = round(
        (0.35 * args.brand_congruence * 10.0)
        + (0.25 * (10 - min(10, args.other_brand_deals_12m * 2)) * 10.0)
        + (0.20 * (10 - args.scandal_risk) * 10.0)
        + (0.20 * (10 if args.idea_survives_without_celebrity else 2) * 10.0),
        1,
    )
    blockers: List[str] = []
    if not args.idea_survives_without_celebrity:
        blockers.append("VAMPIRE_EFFECT_TRAP: Idea collapses without the celebrity — high risk of celebrity stealing brand memory (Scientific Reports Feb 2026).")
    if args.brand_congruence < 6:
        blockers.append("LOW_PRODUCT_CONGRUENCE: JAMS 46-study meta-analysis shows celebrity ROI drops near zero without strong brand-celebrity fit.")
    if args.other_brand_deals_12m >= 4:
        blockers.append(f"OVEREXPOSED_TALENT: {args.other_brand_deals_12m} brand deals in last 12 months dilutes attribution.")
    if score < 60.0:
        blockers.append(f"TALENT_SCORE_BELOW_60: Weighted fit score {score}/100 < 60 threshold.")
    return {
        "status": "PASS" if not blockers else "FAIL",
        "talent": args.talent.strip(),
        "brand": args.brand.strip(),
        "fit_score": score,
        "gate": "APPROVE_TALENT" if not blockers else "REJECT_VAMPIRE_RISK",
        "blockers": blockers,
    }


def cmd_prod_triple_bid(args: argparse.Namespace) -> Dict[str, Any]:
    """Normalize 2-3 production house JSON/CSV bids & flag >=20% outliers or missing rights."""
    if len(args.bid_file or []) < 2:
        raise WorkbenchError("INSUFFICIENT_BIDS", "Provide at least 2 --bid-file JSON files to compare.")
    bids = []
    for bf in args.bid_file:
        p = Path(bf)
        if not p.is_file():
            raise WorkbenchError("FILE_NOT_FOUND", f"Bid file not found: {p}")
        bids.append(json.loads(p.read_text(encoding="utf-8")))
    keys = ("director", "dop", "casting", "set_art", "post_vfx", "music_rights", "producer_fee")
    outliers: List[str] = []
    missing_items: List[str] = []
    totals = {}
    for b in bids:
        house = b.get("house", "Unknown")
        totals[house] = sum(float(b.get(k, 0) or 0) for k in keys)
        for k in ("music_rights", "revision_rounds_included"):
            if b.get(k) in (None, 0, ""):
                missing_items.append(f"{house}: missing or zero '{k}' — hidden cost trap.")
    for k in keys:
        vals = [float(b.get(k, 0) or 0) for b in bids if float(b.get(k, 0) or 0) > 0]
        if len(vals) >= 2:
            avg = sum(vals) / len(vals)
            for b in bids:
                v = float(b.get(k, 0) or 0)
                if avg > 0 and abs(v - avg) / avg >= 0.20:
                    outliers.append(f"{b.get('house')}.{k}: {v:,.0f} deviates >=20% from avg {avg:,.0f}")
    return {
        "status": "WARN" if (outliers or missing_items) else "PASS",
        "totals": totals,
        "outliers_20pct": outliers,
        "missing_scope_traps": missing_items,
    }


def cmd_prod_ppm_lint(args: argparse.Namespace) -> Dict[str, Any]:
    """Pre-Production Meeting (PPM) Mandatory Sign-Off Linter."""
    checks = {
        "cast_options_locked": args.cast_options_locked,
        "usage_rights_duration_media": args.usage_rights_locked,
        "product_beauty_shot_sec_locked": args.beauty_shot_locked,
        "audio_vo_plan_locked": args.audio_plan_locked,
        "ai_synthetic_consent_cleared": args.ai_consent_cleared,
    }
    missing = [k for k, ok in checks.items() if not ok]
    return {
        "status": "PASS" if not missing else "FAIL",
        "gate": "PPM_CLEARED_FOR_SHOOT" if not missing else "PPM_HOLD_MISSING_SIGNOFFS",
        "missing": missing,
    }


def cmd_sonic_audio_audit(args: argparse.Namespace) -> Dict[str, Any]:
    """Audio, Radio & Sonic Branding Gate (Effie x System1 Cannes 2026 +75% profit;
    SoundOut 9x brand-name sonic logo; Turkish 30s radio pacing 60-75 words)."""
    script = args.script.strip()
    words = re.findall(r"[a-zA-Z0-9çğıöşüÇĞİÖŞÜ]+", script)
    wc = len(words)
    dur = max(5, int(args.duration_sec))
    max_words = round(dur * 2.5)  # 75 words for 30s Turkish radio
    brand_folded = _fold(args.brand)
    folded_words = [_fold(w) for w in words]
    brand_mentions = sum(1 for w in folded_words if brand_folded in w)
    first_10s_idx = max(1, round(len(folded_words) * min(1.0, 10.0 / dur)))
    brand_early = any(brand_folded in w for w in folded_words[:first_10s_idx])
    blockers: List[str] = []
    warnings: List[str] = []
    if wc > max_words:
        blockers.append(f"AUDIO_OVERPACKED_PACING: {wc} words in {dur}s exceeds {max_words}-word ceiling (2.5 words/sec) — rushed radio kills processing fluency.")
    if brand_mentions == 0:
        blockers.append(f"NO_BRAND_NAME_IN_AUDIO: Brand '{args.brand}' never spoken — SoundOut 2025 shows brand-name sonic cues are 9x more effective.")
    elif not brand_early:
        blockers.append(f"LATE_BRAND_MENTION: '{args.brand}' does not appear in the first 10s — risking zero attribution.")
    if not args.sonic_hook_first_5s:
        warnings.append("MISSING_5S_SONIC_HOOK: Add an unmistakable acoustic/SFX hook in the opening 5 seconds.")
    if not args.brand_name_in_sonic_logo:
        warnings.append("SONIC_LOGO_OPPORTUNITY: Pairing brand name with melodic sonic logo boosts long-term recall 9x (SoundOut).")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "word_count": wc, "max_words": max_words, "brand_mentions": brand_mentions,
        "brand_in_first_10s": brand_early,
        "gate": "AUDIO_READY" if not blockers else "REWRITE_AUDIO_SCRIPT",
        "blockers": blockers, "warnings": warnings,
    }


# ----------------------------------------------- as-turkish-copy-verbal-studio
# Dedicated Copywriter Desk: persistent verbal-identity.json per brand, OOH 7-word
# limit, Turkish cliché ratio (>15% FAIL), regulated-category claim pre-filter.

VERBAL_DIR = "verbal_identities"
TR_COPY_CLICHES = (
    "essiz", "yenilikci", "hayatiniza deger", "fark yaratan", "en iyisi", "mukemmel deneyim",
    "sinirlari asan", "gelecegi sekillendiren", "kalitenin adresi", "vazgecilmez", "guvenilir cozum",
)
REGULATED_CLAIM_RE = re.compile(
    r"(?:kesin\s+kazanc|garanti\s+kazan|hastaligi\s+iyilestir|anne\s+sutunden\s+(?:iyi|ustun)|%100\s+tedavi|sifir\s+risk)",
    re.I,
)


def cmd_copy_verbal_init(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    vdir = state_dir / VERBAL_DIR
    vdir.mkdir(parents=True, exist_ok=True)
    slug = _brand_slug(args.brand)
    path = vdir / f"{slug}.json"
    profile = {
        "brand": args.brand.strip(), "addressing": args.addressing,
        "tone": args.tone.strip(),
        "banned_cliches": [c.strip() for c in (args.ban_cliche or []) if c.strip()],
        "regulated_category": args.regulated_category,
        "updated_at": utc_now_iso(),
    }
    save_json(path, profile)
    return {"status": "OK", "brand": profile["brand"], "path": str(path)}


def cmd_copy_lint(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    prof = {}
    if args.brand:
        p = state_dir / VERBAL_DIR / f"{_brand_slug(args.brand)}.json"
        if p.is_file():
            prof = load_json(p, {})
    text = args.copy_text.strip()
    folded = _fold(text)
    words = re.findall(r"[a-z0-9çğıöşü]+", folded)
    wc = max(1, len(words))
    cliche_list = list(TR_COPY_CLICHES) + [_fold(c) for c in prof.get("banned_cliches", [])]
    hits = [c for c in cliche_list if c and c in folded]
    cliche_word_count = sum(len(c.split()) for c in hits)
    cliche_pct = round((cliche_word_count / wc) * 100.0, 1)
    blockers: List[str] = []
    if args.format == "ooh" and wc > 7:
        blockers.append(f"OOH_WORD_LIMIT_EXCEEDED: Billboard/OOH copy has {wc} words (hard cap: 7 words for 2-second comprehension).")
    if cliche_pct > 15.0:
        blockers.append(f"CLICHE_RATIO_OVER_15PCT: {cliche_pct}% cliché noise ({', '.join(hits)}) — rewrite with concrete Turkish idiom/contrast.")
    if REGULATED_CLAIM_RE.search(folded):
        blockers.append("REGULATED_CLAIM_BLOCKED: Prohibited medical/baby-formula/guaranteed-betting claim detected — fails RÖK & 6502.")
    return {
        "status": "PASS" if not blockers else "FAIL",
        "format": args.format, "word_count": wc, "est_read_sec": round(wc / 2.5, 1),
        "cliche_hits": hits, "cliche_pct": cliche_pct,
        "gate": "COPY_APPROVED" if not blockers else "COPY_REWRITE_REQUIRED",
        "blockers": blockers,
    }


# ----------------------------------------------- as-stakeholder-media-architect
# Covers Karbonat's B2B2C building-materials/fintech stakeholder chain (Egepen,
# Kuzeyboru, Payten) + COM-B barrier check + Cross-Media / Retail Media Referee.

def cmd_b2b2c_matrix_check(args: argparse.Namespace) -> Dict[str, Any]:
    """Multi-Stakeholder B2B2C Message Matrix & COM-B Behavior-Barrier Gate."""
    state_dir = ensure_state_dir(Path(args.state_dir))
    rows = []
    for raw in (args.stakeholder or []):
        parts = [x.strip() for x in raw.split("|")]
        if len(parts) < 3:
            raise WorkbenchError("INVALID_STAKEHOLDER", f"Use 'Role|ProofPoint|Channel', got '{raw}'.")
        rows.append({"role": parts[0], "proof": parts[1], "channel": parts[2]})
    blockers: List[str] = []
    warnings: List[str] = []
    if len(rows) < 3:
        blockers.append(f"INCOMPLETE_DECISION_CHAIN: B2B2C matrix requires >=3 decision stakeholders (e.g. consumer, installer/usta, dealer/bayi; have {len(rows)}).")
    if any(not r["proof"] or not r["channel"] for r in rows):
        blockers.append("EMPTY_STAKEHOLDER_PROOF_OR_CHANNEL: Every stakeholder must have a concrete proof point and channel.")
    if args.behavior_barrier == "opportunity" and args.proposed_tactic == "awareness-film-only":
        blockers.append("COM_B_BARRIER_MISMATCH: Problem is an Opportunity barrier (distribution/price/installer friction) — an awareness-film-only tactic will fail without dealer/channel enablement.")
    out = Path(args.output) if args.output else (state_dir / "B2B2C_STAKEHOLDER_MATRIX.md")
    lines = [
        f"# B2B2C Multi-Stakeholder & Behavior Architecture — {args.brand.strip()}",
        "",
        "> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*",
        "",
        f"- **Unified Brand Promise:** {args.brand_promise.strip()}",
        f"- **COM-B Barrier:** `{args.behavior_barrier}` | **Tactic:** `{args.proposed_tactic}` | **Gate:** `{'MATRIX_VALID' if not blockers else 'MATRIX_GAPS_BLOCKED'}`",
        "",
        "| Stakeholder | Role-Specific Proof Point | Primary Channel |",
        "|---|---|---|",
    ] + [f"| {r['role']} | {r['proof']} | {r['channel']} |" for r in rows]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "gate": "MATRIX_VALID" if not blockers else "MATRIX_GAPS_BLOCKED",
        "stakeholders": rows, "blockers": blockers, "warnings": warnings, "report": str(out),
    }


def cmd_media_attention_referee(args: argparse.Namespace) -> Dict[str, Any]:
    """Cross-Media, CTV & Retail Media Referee (deduplication >100% check, narrow-targeting
    plateau alert per WARC Multiplier Effect 2025, and upper-to-retail DBA coherence)."""
    ch_reach: Dict[str, float] = {}
    for entry in (args.channel_reach or []):
        if ":" not in entry:
            raise WorkbenchError("INVALID_CHANNEL_REACH", f"Expected 'Channel:ReachPct', got '{entry}'.")
        ch, pct = entry.rsplit(":", 1)
        ch_reach[ch.strip().lower()] = float(pct.strip())
    if not ch_reach:
        raise WorkbenchError("NO_CHANNELS", "Provide --channel-reach 'tv:65' etc.")
    naive_sum = round(sum(ch_reach.values()), 1)
    # Sainsbury / independent deduplicated reach estimate: 1 - prod(1 - r_i)
    dedup = round((1.0 - math.prod(max(0.0, 1.0 - min(1.0, r / 100.0)) for r in ch_reach.values())) * 100.0, 1)
    blockers: List[str] = []
    warnings: List[str] = []
    if args.claimed_total_reach_pct is not None and args.claimed_total_reach_pct > 100.0:
        blockers.append(f"REACH_OVER_100_DEDUP_ERROR: Media plan naively summed channel reach to {args.claimed_total_reach_pct}% (>100%) without deduplication (est. net reach ~{dedup}%).")
    elif args.claimed_total_reach_pct is not None and args.claimed_total_reach_pct > dedup + 15.0:
        warnings.append(f"INFLATED_REACH_CLAIM: Plan claims {args.claimed_total_reach_pct}% vs Sainsbury net estimate {dedup}% — demand deduplication methodology.")
    if args.performance_share_pct > 65.0:
        warnings.append(f"PERFORMANCE_PLATEAU_RISK: {args.performance_share_pct}% performance/retail-media share risks WARC Multiplier Effect plateau without upper-funnel brand reach.")
    if args.avg_frequency > 8.0 and dedup < 50.0:
        blockers.append(f"OVER_TARGETED_FREQUENCY_WASTE: Narrow reach ({dedup}%) hit at {args.avg_frequency}x frequency wastes budget on the same small cohort.")
    if args.retail_media_dba_match_score < 7:
        warnings.append("RETAIL_DBA_DISCONNECT: Retail-media creatives do not visibly carry upper-funnel Distinctive Brand Assets — losing point-of-sale memory transfer.")
    return {
        "status": "FAIL" if blockers else ("WARN" if warnings else "PASS"),
        "naive_reach_sum_pct": naive_sum,
        "estimated_dedup_reach_pct": dedup,
        "gate": "MEDIA_PLAN_SOUND" if not blockers else "CHALLENGE_MEDIA_PLAN",
        "blockers": blockers, "warnings": warnings,
    }


# ------------------------------------------------------------ playbooks
# Orchestration without a state machine: pre-composed skill chains for the
# recurring work shapes. Each step names the skill, what it contributes, and
# the gate that must pass before the next step starts. Deterministic — the
# same playbook always renders the same chain.

PLAYBOOKS: Dict[str, Dict[str, Any]] = {
    "decide": {
        "purpose": "Options on the table, a commitment to make — from vague ask to journaled decision",
        "steps": [
            {"skill": "as-question-contract",
             "does": "pin the question, the decision it informs, the consumer, decided vs open",
             "gate": "qc-check returns READY — never compare options for an unpinned question"},
            {"skill": "as-decision-review",
             "does": "score the 2-3 real options on 3-5 weighted criteria; name the reversibility class",
             "gate": "the winning option is known and the flip criterion is named"},
            {"skill": "as-wide-search",
             "does": "optional: comparison table when option facts are thin (every cell sourced or a declared gap)",
             "gate": "no ? cells left in the matrix feeding the decision"},
            {"skill": "as-get-more-perspective",
             "does": "convene the advisory panel on the leading option: five independent lenses, evidence-mandated skeptic and finance seats, cross-examination",
             "gate": "panel-synth verdict recorded — a split goes back to as-decision-review, a dissent goes to as-devil-advocate"},

            {"skill": "as-devil-advocate",
             "does": "attack the WINNER: plan, premortem, outside view, challenges, consequences",
             "gate": "verdict is not BLOCK — open SERIOUS challenges become guards on record"},
            {"skill": "as-decision-journal",
             "does": "log the decision with its falsifiable prediction, confidence and review date",
             "gate": "the entry exists and its mind-changer is named"},
            {"skill": "as-artifact-studio",
             "does": "write the ADR: options, decision, guards as rollback triggers, kill criteria",
             "gate": "adr-check passes on the written ADR"},
        ],
    },
    "investigate": {
        "purpose": "A question that needs evidence, not opinion — from topic to cited synthesis",
        "steps": [
            {"skill": "as-question-contract",
             "does": "pin the question and the decision it informs; budget the queries",
             "gate": "qc-check returns READY"},
            {"skill": "as-web-search",
             "does": "the whole playbook if the question is one fact needing 1-3 sources",
             "gate": "one authoritative page opened and quoted verbatim — else escalate down"},
            {"skill": "as-deep-research",
             "does": "sub-questions, ledger, sources, claims with quotes, contradictions, gaps",
             "gate": "query budget respected; gaps declared instead of silently narrowed"},
            {"skill": "as-evidence-audit",
             "does": "every claim in the draft maps to an opened source with a quote",
             "gate": "audit-report PASS — deliver nothing on FAIL"},
            {"skill": "as-artifact-studio",
             "does": "the report: answer first, evidence behind, gaps stated",
             "gate": "report reads answer-first for the named consumer"},
            {"skill": "as-knowledge-capture",
             "does": "save the reusable Q&A so this research is never done twice",
             "gate": "kb-search finds the entry on the obvious keywords"},
        ],
    },
    "build": {
        "purpose": "Make a thing — from request to delivered, verified work",
        "steps": [
            {"skill": "as-question-contract",
             "does": "pin the goal, non-goals and the consumer of the result",
             "gate": "qc-check READY — non-goals exist (a build without non-goals grows until it dies)"},
            {"skill": "as-spec-builder",
             "does": "stories into Given/When/Then criteria; tasks that verify criteria",
             "gate": "spec-check PASS before any implementation"},
            {"skill": "as-delivery-verify",
             "does": "prove it works at the level the claim requires",
             "gate": "'done' is never said above the observed level"},
            {"skill": "as-knowledge-capture",
             "does": "save the decisions and gotchas the next builder needs",
             "gate": "kb-search hits on the obvious keywords"},
        ],
    },
    "launch": {
        "purpose": "Put something in front of real users — with the failure story written first",
        "steps": [
            {"skill": "as-question-contract",
             "does": "pin the launch question, the success metric and the audience",
             "gate": "qc-check READY"},
            {"skill": "as-delivery-verify",
             "does": "prove the thing works before anyone argues about launching it",
             "gate": "verification at the level the launch claim implies"},
            {"skill": "as-devil-advocate",
             "does": "archetype launch: premortem (day-three screenshot), outside view, demand evidence",
             "gate": "verdict is not BLOCK; guards and kill criteria on record"},
            {"skill": "as-decision-journal",
             "does": "log the adoption prediction with confidence and the review date",
             "gate": "kill criteria double as the review trigger — dated and owned"},
            {"skill": "as-artifact-studio",
             "does": "the announcement: what it is, for whom, what changes for them",
             "gate": "reads in 60 seconds by the named audience"},
            {"skill": "as-knowledge-capture",
             "does": "post-launch: what the first users actually did vs the prediction",
             "gate": "the journal entry gets resolved on evidence, on its date"},
        ],
    },
    "forge-idea": {
        "purpose": "Turn a raw idea, topic or strategy into a hardened, battle-tested v2+ thesis",
        "steps": [
            {"skill": "as-skill-evolve",
             "does": "adapt downstream skills to the request's exact domain and stakes without touching base SKILL.md",
             "gate": "evolve-adapt brief written with base SHA-256 pinned and guardrails preserved"},
            {"skill": "as-question-contract",
             "does": "pin the real question, decision informed, consumer and scope boundaries",
             "gate": "qc-check returns READY"},
            {"skill": "as-grill-improve",
             "does": "extract Rumelt kernel, map danger-zone assumptions, run frontier grilling rounds, pin Double Crux, synthesize v2+",
             "gate": "grill-synthesize returns HARDENED (no open DANGER_ZONE nodes, Double Crux pinned)"},
            {"skill": "as-get-more-perspective",
             "does": "convene an adaptive panel (--preset idea or strategy), run cross-exam, Delphi R2 revisions and blindspot audit",
             "gate": "panel-synth recorded; splits stay visible and blindspots are logged"},
            {"skill": "as-devil-advocate",
             "does": "red-team the upgraded thesis (--archetype idea|strategy) with premortem, bias audit and rival counter-thesis",
             "gate": "verdict is not BLOCK; guards and kill criteria survive into the plan"},
            {"skill": "as-decision-journal",
             "does": "log the commitment with a falsifiable prediction, confidence and review date",
             "gate": "journal entry exists with mind-changer named"},
        ],
    },
    "stress-test-strategy": {
        "purpose": "Pressure-test an existing strategy under uncertainty, rival moves and cognitive biases",
        "steps": [
            {"skill": "as-skill-evolve",
             "does": "specialize panel and red-team lenses to the industry/market domain ephemerally",
             "gate": "evolve-adapt brief generated; base SKILL.md untouched"},
            {"skill": "as-competing-hypotheses",
             "does": "test competing market/causal theses via disconfirmation matrix and linchpin sensitivity",
             "gate": "ach-report ranked with active disconfirming checks (no confirmation-bias warning)"},
            {"skill": "as-get-more-perspective",
             "does": "convene --preset strategy panel (competitor, regulator, operator, customer-advocate, skeptic) + Delphi R2 + blindspots",
             "gate": "panel-synth recorded with dissents and blindspots preserved"},
            {"skill": "as-devil-advocate",
             "does": "run --archetype strategy: premortem, outside view, devil-bias, devil-counter, challenges and mechanical verdict",
             "gate": "verdict is not BLOCK; rival counter-thesis answered or guarded"},
            {"skill": "as-grill-improve",
             "does": "sublate surviving flaws via dialectic synthesis into a hardened v2 Rumelt strategy kernel",
             "gate": "grill-synthesize HARDENED"},
            {"skill": "as-decision-journal",
             "does": "record leading-indicator predictions and review date to calibrate strategic judgment",
             "gate": "journal entry logged"},
        ],
    },
    "evolve-and-run": {
        "purpose": "Execute any complex request with non-destructive runtime skill evolution and gated learning",
        "steps": [
            {"skill": "as-prompt-fixer",
             "does": "optional: repair messy/scattered prompts into a clean executable brief first",
             "gate": "intent, constraints and deliverable are unambiguous"},
            {"skill": "as-skill-evolve",
             "does": "run evolve-adapt on the routed skill: pin base SHA-256, hydrate active deltas, add request-specific lenses/checks",
             "gate": "evolved brief written under .local-workbench/evolved_skills/ with Safety Monotonicity intact"},
            {"skill": "as-local-advisor",
             "does": "execute the routed skill following the evolved brief while preserving all base stop rules",
             "gate": "routed skill's own mechanical gate passes"},
            {"skill": "as-skill-evolve",
             "does": "optional post-run: if a repeatable failure mode emerged, log a typed SEPO delta (evolve-reflect) and gate promotion via evolve-probe",
             "gate": "base SKILL.md verified untouched (evolve-verify PASS); ties/regressions never promoted"},
        ],
    },
    "win-pitch": {
        "purpose": "Karbonat new-business pitch chain — Go/No-Go ROI gate -> deconstructed brief -> sharpened platform idea -> pitch panel -> red-team",
        "steps": [
            {"skill": "as-agency-president",
             "does": "run agency-pitch-gate to test Expected Pitch ROI, spec-work trap and Marka Takimi load",
             "gate": "decision is GO or CONDITIONAL_GO — never burn Brand Team hours on a NO_GO spec trap"},
            {"skill": "as-brief-deconstructor",
             "does": "uncover the real commercial business problem, consumer tension and cross-channel platform idea",
             "gate": "brief-check returns READY_FOR_CREATIVE"},
            {"skill": "as-grill-improve",
             "does": "grill the pitch strategy & platform idea via frontier rounds and Double Crux into hardened v2",
             "gate": "grill-synthesize returns HARDENED"},
            {"skill": "as-get-more-perspective",
             "does": "convene --preset pitch (procurement-skeptic, cmo-buyer, rival-agency, finance, creative-director)",
             "gate": "panel-synth recorded; rival territory and procurement objections addressed"},
            {"skill": "as-devil-advocate",
             "does": "run --archetype agency-pitch with cognitive bias audit and rival counter-thesis",
             "gate": "verdict is not BLOCK before walking into the client room"},
        ],
    },
    "launch-campaign": {
        "purpose": "Karbonat integrated campaign chain — brief -> creative & AI/hybrid/shoot production + RÖK gate -> agency panel -> red-team -> journal",
        "steps": [
            {"skill": "as-brief-deconstructor",
             "does": "pin business problem, consumer tension, platform idea and Marka Takimi scope boundaries",
             "gate": "brief-check READY_FOR_CREATIVE"},
            {"skill": "as-creative-director-review",
             "does": "score routes across 6 axes, validate Full-Shoot vs Hybrid AI-CGI vs Full-AI tier, run RÖK & IP pre-flight",
             "gate": "cd-verdict GREENLIGHT (zero RÖK/IP blockers, logo-swap passed)"},
            {"skill": "as-get-more-perspective",
             "does": "convene --preset agency (client-cmo, creative-director, brand-strategist, executive-producer, consumer-voice)",
             "gate": "panel-synth recorded with consumer gut reaction and CMO KPI alignment visible"},
            {"skill": "as-devil-advocate",
             "does": "run --archetype campaign for cultural backlash, sea-of-sameness and commercial disconnect",
             "gate": "verdict is not BLOCK"},
            {"skill": "as-decision-journal",
             "does": "log measurable brand-lift / conversion prediction and post-campaign review date",
             "gate": "journal entry logged"},
        ],
    },
    "protect-retainer": {
        "purpose": "Protect long-term client partnerships & Karbonat's low-turnover Marka Takimi model",
        "steps": [
            {"skill": "as-agency-president",
             "does": "run agency-retainer-health (burn %, effective hourly rate, scope creep) and agency-team-check",
             "gate": "over-servicing and burnout signals quantified on record"},
            {"skill": "as-competing-hypotheses",
             "does": "diagnose why account friction or scope creep escalated without confirmation bias",
             "gate": "ach-report isolates leading cause"},
            {"skill": "as-devil-advocate",
             "does": "stress-test the fee renegotiation or scope-reset plan (--archetype pricing)",
             "gate": "verdict is not BLOCK; churn-cliff kill criteria set"},
            {"skill": "as-decision-journal",
             "does": "log renewal/margin prediction and 60-day check-in date",
             "gate": "journal entry logged"},
        ],
    },
    "build-pitch-deck": {
        "purpose": "Claude Desktop agency pitch deck pipeline — deconstruct brief -> sharpen thesis -> AI hero visuals/storyboards -> slide craft & visual QA -> pitch red-team",
        "steps": [
            {"skill": "as-brief-deconstructor",
             "does": "pin real commercial problem, consumer tension and platform idea",
             "gate": "brief-check READY_FOR_CREATIVE"},
            {"skill": "as-grill-improve",
             "does": "harden the pitch thesis and Double Crux into v2",
             "gate": "grill-synthesize HARDENED"},
            {"skill": "as-ai-visual-director",
             "does": "route charts/storyboards to HTML/CSS code and anchor recurring hero characters/packshots before generating",
             "gate": "vis-verify PASS with zero garbled copy or packshot drift"},
            {"skill": "as-pitch-deck-craft",
             "does": "map assertion-led slides (<=65 words/slide), run visual QA loop on renders and scan for leftover placeholders",
             "gate": "deck-check READY_FOR_CLIENT"},
            {"skill": "as-devil-advocate",
             "does": "run --archetype pitch before stepping into the client room",
             "gate": "verdict is not BLOCK"},
        ],
    },
    "win-award": {
        "purpose": "Convert a successful Karbonat campaign into a jury-winning Effie / Felis / Kristal Elma / Brandverse submission with zero disqualification risk",
        "steps": [
            {"skill": "as-award-jury-simulator",
             "does": "open award case (award-open) and log baseline-to-result metrics with sources & confounder isolation (award-evidence)",
             "gate": ">=1 non-vanity sourced metric logged with baseline"},
            {"skill": "as-evidence-audit",
             "does": "verify every claim and number in the case draft against primary sources",
             "gate": "audit-report PASS with zero unsupported numbers"},
            {"skill": "as-award-jury-simulator",
             "does": "score against official Effie/Kristal/Felis/Brandverse rubric (award-score) and run DQ linter (award-audit)",
             "gate": "award-audit SUBMISSION_READY (zero blind leaks, no forbidden Effie case video)"},
            {"skill": "as-devil-advocate",
             "does": "simulate a skeptical RVD client-jury member attacking attribution and confounding variables",
             "gate": "verdict is not BLOCK"},
            {"skill": "as-award-jury-simulator",
             "does": "emit final Effie blind architecture or 2-minute Felis/Kristal case-film script (award-pack)",
             "gate": "AWARD_CASE.md rendered cleanly"},
        ],
    },
    "architect-brand": {
        "purpose": "Cenk's Head of Strategy pipeline — Ehrenberg-Bass CEPs & Distinctive Brand Assets mapped into Karbonat's 4-pillar architecture",
        "steps": [
            {"skill": "as-question-contract",
             "does": "pin the commercial ambition, market scope and decision maker",
             "gate": "qc-check READY"},
            {"skill": "as-brand-strategy-architect",
             "does": "map >=3 Category Entry Points (strat-cep) and audit >=2 Distinctive Brand Assets on Fame x Uniqueness (strat-dba)",
             "gate": "no unapproved PREMATURE_REBRAND_TRAP"},
            {"skill": "as-grill-improve",
             "does": "stress-test the desired territory and Double Crux consumer tension",
             "gate": "grill-synthesize HARDENED"},
            {"skill": "as-brand-strategy-architect",
             "does": "map positioning across Karbonat's 4 pillars (strat-architecture) and run strat-check",
             "gate": "strat-check BOARDROOM_READY -> BRAND_ARCHITECTURE.md"},
            {"skill": "as-brief-deconstructor",
             "does": "cascade the approved brand architecture into the first Marka Takımı campaign brief",
             "gate": "brief-check READY_FOR_CREATIVE"},
        ],
    },
    "hunt-newbiz": {
        "purpose": "Proactive outbound CMO chemistry pipeline — win CMOs with category whitespace & verified 189-award proof before an unpaid 6-agency RFP exists",
        "steps": [
            {"skill": "as-newbiz-chemistry-radar",
             "does": "pin prospect trigger, rival sea-of-sameness cliché and whitespace thesis (biz-scan)",
             "gate": "clear commercial trigger and non-generic angle"},
            {"skill": "as-wide-search",
             "does": "optional: verify top 3-5 rival brand claims & tone in a sourced matrix",
             "gate": "sea-of-sameness evidence backed by live brand messaging"},
            {"skill": "as-newbiz-chemistry-radar",
             "does": "match verified Karbonat Ödül Müzesi proof points (biz-proof-match) and pass Anti-Free-Spec chemistry gate (biz-chemistry)",
             "gate": "biz-door-opener READY_FOR_CMO_OUTREACH -> CMO_DOOR_OPENER.md"},
            {"skill": "as-agency-president",
             "does": "if an RFP follows, run agency-pitch-gate before committing Marka Takımı hours",
             "gate": "GO or CONDITIONAL_GO"},
        ],
    },
    "defend-cfo-budget": {
        "purpose": "Win the CFO/CMO brand-budget debate in inflation/downturns using IPA category splits, eSOV math, Going Dark erosion & System1 pre-testing",
        "steps": [
            {"skill": "as-cfo-effectiveness-lab",
             "does": "benchmark category Brand:Activation split (eff-budget) and model eSOV share growth (eff-esov)",
             "gate": "empirical IPA + Ehrenberg-Bass CapEx case quantified"},
            {"skill": "as-cfo-effectiveness-lab",
             "does": "pre-test hero concept on Orlando Wood right-brain vs left-brain Cost-of-Dull & 3s Brand Fluency (eff-pretest)",
             "gate": "eff-pretest PASS (Star >= 2.5 & early 3s DBA branding)"},
            {"skill": "as-devil-advocate",
             "does": "stress-test CFO counter-arguments (short-term EBITDA pressure, attribution skepticism)",
             "gate": "verdict is not BLOCK"},
            {"skill": "as-cfo-effectiveness-lab",
             "does": "emit CFO_EFFECTIVENESS_MEMO.md ready for boardroom pitch",
             "gate": "eff-memo PASS"},
        ],
    },
    "shield-turkey-launch": {
        "purpose": "Pre-air Turkish legal & cultural shield — 1 Aug 2026 Reklam Kurulu fine bands + social media 'Linç' backlash check + RÖK Madde 23/A",
        "steps": [
            {"skill": "as-turkey-risk-shield",
             "does": "audit claims against 1 Aug 2026 Reklam Kurulu overhaul (AI deepfake, greenwashing, fake discounts, dark patterns) with exact TL fine band (tr-reklam-audit)",
             "gate": "LEGAL_CLEAR (0 statutory blockers)"},
            {"skill": "as-turkey-risk-shield",
             "does": "scan concept for Turkish social media 'Linç' triggers (10 Kasım, 8 Mart, Anneler Günü double-standard, AI-slop, Patiswiss tone) via tr-linc-scan",
             "gate": "CLEAR_TO_AIR (0 crisis blockers)"},
            {"skill": "as-creative-director-review",
             "does": "confirm RÖK Madde 23/A influencer disclosure & IP/likeness sign-off (cd-rok-check)",
             "gate": "cd-rok-check PASS"},
            {"skill": "as-turkey-risk-shield",
             "does": "emit TURKEY_RISK_SHIELD.md sign-off report (tr-shield-report)",
             "gate": "tr-shield-report PASS"},
        ],
    },
    "reprice-ai-retainer": {
        "purpose": "Solve the AI Efficiency Paradox & high-inflation fee erosion — AMI 55/25/20 AGI audit, Blair Enns 3-option value ladder & TÜFE/FX MSA guardrails",
        "steps": [
            {"skill": "as-agency-pricing-architect",
             "does": "audit Account AGI against AMI 55/25/20 delivery/overhead/profit rule (price-agi)",
             "gate": "margin leak quantified"},
            {"skill": "as-agency-pricing-architect",
             "does": "convert hourly scope to Blair Enns 3-Option AI-Velocity & Value ladder (price-ai-options) + TÜFE/FX MSA indexation (price-inflation-msa)",
             "gate": "3 options & inflation clauses staged"},
            {"skill": "as-devil-advocate",
             "does": "run --archetype pricing to prepare for procurement pushback",
             "gate": "verdict is not BLOCK"},
            {"skill": "as-agency-pricing-architect",
             "does": "emit 30-60 day value-anchored PRICING_ARCHITECTURE.md with zero internal-cost excuses (price-renegotiate)",
             "gate": "price-renegotiate PASS"},
        ],
    },
    "diverge-compare-synthesize": {
        "purpose": "End-to-end global-leapfrog creative & strategy pipeline: break LLM mode collapse -> debiased Bradley-Terry tournament -> verified A+B->C hybrid synthesis",
        "steps": [
            {"skill": "as-idea-divergence-engine",
             "does": "generate 4-6 orthogonal territories across distinct Goldenberg 6/16 templates, Koestler matrices & tail sampling (idea-box -> idea-seed -> idea-novelty)",
             "gate": "idea-novelty ORTHOGONAL_PASS (0 hivemind collisions)"},
            {"skill": "as-strategy-concept-comparator",
             "does": "normalize summaries, run position-swapped pairwise matches, compute Bradley-Terry MLE + Pugh Matrix + WWHTBT & select Pareto-diverse Parents A & B (cmp-open -> cmp-rank)",
             "gate": "CONCEPT_COMPARISON.md rendered with Parent A & Parent B"},
            {"skill": "as-integrative-synthesizer",
             "does": "draft Hidden Gem / Double Down / Decomposition hybrids (syn-draft) and run Anti-Compromise Circuit Breaker vs BOTH parents (syn-verify)",
             "gate": "SYNTHESIS_GRADUATED (or keep Parent A intact if hybrid degrades coherence)"},
            {"skill": "as-turkey-risk-shield",
             "does": "screen the winning hybrid against 1 Aug 2026 Reklam Kurulu & Turkish Linç backlash before client pitch",
             "gate": "CLEAR_TO_AIR"},
        ],
    },
    "win-ai-search-geo": {
        "purpose": "Turn Turkey's 74% CMO GEO/AEO demand into a high-margin brand strategy retainer: Share-of-Model™ competitive audit -> Princeton proof-blocks -> earned consensus",
        "steps": [
            {"skill": "as-brand-strategy-architect",
             "does": "map Category Entry Points (CEPs) and Distinctive Brand Assets into natural-language buyer prompts",
             "gate": "strat-check BOARDROOM_READY"},
            {"skill": "as-geo-share-of-model",
             "does": "benchmark client vs 3-5 rivals across ChatGPT/Answer-Engine/Gemini/Claude (geo-audit) and lint content against Princeton KDD 2024 levers (geo-proof-check)",
             "gate": "zero keyword-stuffing penalty & multi-engine coverage"},
            {"skill": "as-geo-share-of-model",
             "does": "emit GEO_SHARE_OF_MODEL.md C-suite retainer roadmap (geo-playbook)",
             "gate": "geo-playbook PASS"},
        ],
    },
    "produce-hero-film": {
        "purpose": "End-to-end Karbonat hero film & audio production chain: celebrity vampire check -> Turkish copy & sonic pacing -> triple-bid normalization -> PPM sign-off -> AI contract lint",
        "steps": [
            {"skill": "as-talent-sonic-production",
             "does": "run celebrity congruence/vampire gate (talent-vampire-check) and sonic/radio pacing audit (sonic-audio-audit)",
             "gate": "APPROVE_TALENT and AUDIO_READY"},
            {"skill": "as-turkish-copy-verbal-studio",
             "does": "lint hero script & OOH headlines against brand verbal-identity.json and regulated claim rules (copy-lint)",
             "gate": "COPY_APPROVED"},
            {"skill": "as-talent-sonic-production",
             "does": "normalize 3 production-house bids (prod-triple-bid) and verify PPM mandatory sign-offs (prod-ppm-lint)",
             "gate": "PPM_CLEARED_FOR_SHOOT"},
            {"skill": "as-agency-president",
             "does": "lint client MSA & talent AI cloning clauses via agency-ai-contract-lint",
             "gate": "CONTRACT_SAFE"},
        ],
    },
    "defend-account-ops": {
        "purpose": "Protect Karbonat's 7.3yr independent tenure & low-turnover Marka Takımı: COO HHI/burnout check -> QBR CMO transition shield -> procurement Give-Get room",
        "steps": [
            {"skill": "as-agency-president",
             "does": "audit client revenue HHI (>20% fragility), SPI utilization/EBITDA & revision creep (agency-ops-hhi)",
             "gate": "no unaddressed OPS_RED_ALERT"},
            {"skill": "as-agency-president",
             "does": "verify >=3 senior contacts & >=5 cold-readable value proofs for CMO transition protection (agency-qbr-shield)",
             "gate": "RETENTION_SHIELDED"},
            {"skill": "as-agency-pricing-architect",
             "does": "if procurement demands discounts, enforce Give-Get trade-offs & floor margin (price-procurement-room)",
             "gate": "GIVE_GET_APPROVED"},
        ],
    },
}


def cmd_playbook_list(args: argparse.Namespace) -> Dict[str, Any]:
    return {
        "status": "OK",
        "playbooks": [
            {"name": name, "purpose": pb["purpose"],
             "steps": [s["skill"] for s in pb["steps"]]}
            for name, pb in sorted(PLAYBOOKS.items())
        ],
        "next": "playbook-show --name NAME renders the chain with gates and handoffs.",
    }


def cmd_playbook_show(args: argparse.Namespace) -> Dict[str, Any]:
    pb = PLAYBOOKS.get(args.name)
    if pb is None:
        raise WorkbenchError("UNKNOWN_PLAYBOOK",
                             f"Unknown playbook '{args.name}'.",
                             {"known": sorted(PLAYBOOKS)})
    lines: List[str] = [
        f"# Playbook: {args.name}",
        "",
        pb["purpose"],
        "",
        "Run the steps in order. A gate that fails stops the chain — fix the gate or "
        "explicitly record why you are skipping the step; a skipped gate silently is "
        "the difference between a pipeline and a vibe.",
        "",
    ]
    for i, step in enumerate(pb["steps"], 1):
        lines.append(f"## {i}. {step['skill']}")
        lines.append(f"- Does: {step['does']}")
        lines.append(f"- Gate: {step['gate']}")
        lines.append("")
    lines.append("## Handoffs that make the chain work")
    lines.append("")
    lines.append("- The contract is every step's intake: no step re-asks what qc-pin settled.")
    lines.append("- Guards and kill criteria from as-devil-advocate land in the ADR's rollback triggers.")
    lines.append("- The journal closes the loop: the prediction written at launch is the lesson read later.")
    return {
        "status": "OK",
        "name": args.name,
        "purpose": pb["purpose"],
        "steps": pb["steps"],
        "handoffs": [
            "the contract is every step's intake",
            "guards and kill criteria land in the ADR rollback triggers",
            "the journal prediction closes the loop",
        ],
        "rendered": "\n".join(lines),
    }


# ------------------------------------------------------ as-question-contract
# Pin the question before spending tokens on it: the decision it informs,
# who consumes the answer, what is already decided and what is genuinely
# open. The most expensive AI failure is a brilliant answer to the wrong
# question, and it is also the most preventable.

def _qc_scan_vague(question: str) -> List[Dict[str, str]]:
    """Deterministic vague-term scan: every vague word found in the pinned
    question, each with the clarifying question it demands."""
    text = " " + question.lower() + " "
    hits: List[Dict[str, str]] = []
    for term, ask in sorted(QC_VAGUE_TERMS.items()):
        pattern = _WORD_START + re.escape(term)
        if re.search(pattern, text):
            hits.append({"term": term, "ask": ask})
    return hits


def _load_qc_ledger(state_dir: Path) -> Tuple[Path, Dict[str, Any]]:
    ensure_state_dir(state_dir)
    path = state_dir / QC_LEDGER_NAME
    if not path.exists():
        raise WorkbenchError(
            "NO_QC_SESSION",
            "No question contract is pinned. Start one: qc-pin --question \"...\" "
            "--decision \"what this answer will inform\".",
        )
    return path, load_json(path, {})


def cmd_qc_pin(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = ensure_state_dir(Path(args.state_dir))
    path = state_dir / QC_LEDGER_NAME
    question = args.question.strip()
    decision = args.decision.strip()
    if len(question) < 15:
        raise WorkbenchError(
            "QUESTION_TOO_SHORT",
            "State the question in at least 15 characters — a question that short is a topic, "
            "not a question, and topics do not have answers.",
        )
    if len(decision) < 10:
        raise WorkbenchError(
            "DECISION_TOO_SHORT",
            "Name the decision this answer will inform in at least 10 characters. If no decision "
            "is informed, the answer is trivia; pin what the answer is FOR.",
        )
    if path.exists() and not args.force:
        raise WorkbenchError(
            "QC_SESSION_EXISTS",
            f"{path} already holds a contract. Pass --force to re-pin (assumptions are wiped).",
        )
    consumer = (args.consumer or "").strip()
    ledger = {
        "question": question,
        "decision": decision,
        "consumer": consumer or None,
        "budget": (args.budget or "").strip() or None,
        "decided": [d.strip() for d in (args.decided or []) if d.strip()],
        "open": [o.strip() for o in (args.open or []) if o.strip()],
        "assumptions": [],
        "status": "OPEN",
        "created_at": utc_now_iso(),
        "updated_at": utc_now_iso(),
    }
    save_json(path, ledger)
    vague = _qc_scan_vague(question)
    result: Dict[str, Any] = {
        "status": "OK",
        "contract": ledger,
        "vague_terms": vague,
        "next": "qc-check (the gate) — then research, analyze or build against the contract.",
    }
    if vague:
        result["note"] = ("Vague terms found in the question. Each one makes the answer "
                          "unjudgeable; ask the single most answer-changing question before "
                          "proceeding, or record assumptions with qc-assume.")
    return result


def cmd_qc_check(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_qc_ledger(Path(args.state_dir))
    missing: List[str] = []
    if len(ledger.get("question", "")) < 15:
        missing.append("question (min 15 chars)")
    if len(ledger.get("decision", "")) < 10:
        missing.append("decision (what this answer informs, min 10 chars)")
    if not ledger.get("consumer"):
        missing.append("consumer (who reads this answer, and in what form)")
    vague = _qc_scan_vague(ledger.get("question", ""))
    ledger["checked_at"] = utc_now_iso()
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    if missing:
        return {
            "status": "FAIL",
            "gate": "NEEDS_INPUT",
            "missing": missing,
            "vague_terms": vague,
            "exit_hint": 2,
            "next": "Ask the user for the missing fields (one message), re-pin with --force, "
                    "or proceed and record the guesses as assumptions with qc-assume.",
        }
    return {
        "status": "OK",
        "gate": "READY",
        "missing": [],
        "vague_terms": vague,
        "clarify_opportunities": [v["ask"] for v in vague][:3],
        "next": "Answer against the contract. If a vague term survives, qc-assume the "
                "interpretation you chose and state it in the answer's caveat.",
    }


def cmd_qc_assume(args: argparse.Namespace) -> Dict[str, Any]:
    path, ledger = _load_qc_ledger(Path(args.state_dir))
    assumptions = [a.strip() for a in (args.assumption or []) if a.strip()]
    if not assumptions:
        raise WorkbenchError(
            "ASSUMPTIONS_REQUIRED",
            "Record at least one assumption (--assumption, repeatable) — the interpretation "
            "you chose where the question was ambiguous.",
        )
    for a in assumptions:
        if len(a) < 10:
            raise WorkbenchError("ASSUMPTION_TOO_SHORT",
                                 f"An assumption is a full statement (min 10 chars): '{a}' is not one.")
    ledger["assumptions"].extend(assumptions)
    ledger["updated_at"] = utc_now_iso()
    save_json(path, ledger)
    return {
        "status": "OK",
        "assumptions": ledger["assumptions"],
        "assumption_count": len(ledger["assumptions"]),
        "next": "State every assumption in the answer's caveat — an unstated assumption is "
                "a landmine the next reader steps on.",
    }


# ---------------------------------------------------------- load-skills
# Deterministic prompt → skill routing. Given the user's request text this
# decides which skills to load and emits the brief the agent should follow:
# read order, template to fill, first command, stop rule. No LLM, no
# network — the same request always routes the same way (testable).

SKILL_ROUTES: Dict[str, Dict[str, Any]] = {
    "as-prompt-fixer": {
        "wants": "Repair a messy, typo-heavy or scattered prompt, then execute the understood task",
        "wants_tr": "Dağınık, hatalı veya parçalı prompt'u onarıp anlaşılan işi yürütme",
        "core": "1) Extract intent, context, scope and the implicit expectation — read meaning, not syntax. 2) Close small gaps with stated assumptions; ask only the ONE question that changes the deliverable. 3) Write the corrected brief, critique it once, then route to the skill the understanding names and execute.",
        "triggers": ["prompt düzelt", "promptu düzelt", "prompt fixer", "prompt-fixer",
                     "fix this prompt", "improve this prompt", "rewrite this prompt",
                     "clean up this prompt", "yazımı düzelt", "promptu iyileştir",
                     "karışık yazdım", "typo", "yazım hatası", "anlaşılmıyor",
                     "ne demek istedin", "prompt yaz", "prompt hazırla"],
        "read": ["SKILL.md", "references/interpretation-rules.md"],
        "template": "templates/prompt-brief.md",
        "first_command": "prompt-fix --prompt ...",
        "stop_rule": "ask at most the questions that change the deliverable; everything else is assumed, marked and proceeded",
        "also_consider": ["as-question-contract", "as-local-advisor"],
    },
    "as-local-advisor": {
        "wants": "Advice, design review, 'what should I do', architecture or planning help",
        "wants_tr": "Danışma, tasarım incelemesi, 'ne yapmalıyım', mimari/planlama yardımı",
        "core": "1) Restate the ask as a decision or design question. 2) Answer from what is already in the conversation: recommendation first, then the top risk and the one fact that would change it. 3) If stakes are high or two options are close, hand off to as-decision-review instead of padding the answer.",
        "triggers": ["advice", "should i", "what should", "recommend", "opinion", "architecture",
                     "planning", "plan for", "make a plan", "create a plan", "plan out",
                     "action plan", "project plan", "game plan", "help me decide how",
                     "roadmap", "design", "client",
                     "customer", "stakeholder", "negotiation", "objection", "counter-offer",
                     "usability", "accessibility", "readable", "ne yapmalı", "öner", "tavsiye",
                     "fikrin", "mimari", "değerlendirir misin", "yapayım mı", "mantıklı mı",
                     "doğru mu", "öncelik", "karar vermeliyim", "değerlendir", "riskli mi",
                     "müşteri", "paydaş", "tasarım", "kullanıcı deneyimi", "kullanılabilirlik",
                     "erişilebilirlik", "okunabilir mi", "karışık mı"],
        "read": ["SKILL.md", "references/advisory-modes.md", "references/answer-standards.md"],
        "template": "templates/advisory-brief.md",
        "first_command": "advise-intake --question ... --context ... --mode planning",
        "stop_rule": "ask one precise question when context is missing; do not scan files by default",
        "also_consider": ["as-question-contract", "as-decision-review", "as-devil-advocate"],
        "fallback": True,
    },
    "as-decision-review": {
        "wants": "Choose between options, an ADR, a trade-off matrix, a pre-mortem",
        "wants_tr": "Seçenekler arasında seçim, ADR, ödünleşim matrisi, ön-ötüp",
        "core": "1) List the options and the hard constraints. 2) Score the top 2-3 options on 3-5 weighted criteria. 3) Name the reversibility class and the single criterion whose score could flip the winner.",
        "triggers": ["choose", "decide", "decision", "adr", "trade-off", "pre-mortem", "options",
                     "option ", "option,", "option.", "which option", "prioritize", "prioritise",
                     "priority call", "kill this", "should we kill", "kill the", "sunset",
                     "hangisini seç", "karar", "kararsız", "tercih etmeli", "seçenek",
                     "önceliklendir", "öncelik ver", "öldürelim mi", "vazgeçelim mi",
                     "sona erdir", "hangisini önce"],
        "read": ["SKILL.md", "references/scoring-guide.md", "references/reversibility-classes.md"],
        "template": "templates/adr.md",
        "first_command": "decision-score --spec-file decision.json",
        "stop_rule": "the decision is not final until the ADR passes adr-check",
        "also_consider": ["as-wide-search", "as-devil-advocate", "as-decision-journal"],
    },
    "as-web-search": {
        "wants": "One factual answer that needs 1-3 sources (version, price, limit, date)",
        "wants_tr": "1-3 kaynak gerektiren tek bilgisel cevap (sürüm, fiyat, limit, tarih)",
        "core": "1) Search once for the exact fact. 2) Open one authoritative page and quote it verbatim. 3) Answer with quote + link, or declare the gap — never cite from memory.",
        "triggers": ["what is the latest", "which version", "how much does", "current price",
                     "release date", "supports", "sürüm", "fiyat", "kaç para", "destekliyor mu",
                     "güncel"],
        "read": ["SKILL.md", "references/quick-verification-protocol.md", "references/host-tools.md"],
        "template": "templates/search-log.md",
        "first_command": "none (use the host's own search tool, then log the query)",
        "stop_rule": "cite a page only after opening it; quote it verbatim in the log",
        "also_consider": ["as-deep-research"],
    },
    "as-deep-research": {
        "wants": "Research with several sources and a synthesis",
        "wants_tr": "Birden çok kaynak ve sentez gerektiren araştırma",
        "core": "1) Split the topic into 3-5 sub-questions with a query budget. 2) For each: search, open the page, register source + claim with its quote. 3) Synthesize only from registered claims; what is missing stays a declared gap.",
        "triggers": ["research", "investigate", "deep dive", "multiple sources", "synthesis",
                     "evidence for", "araştır", "kaynak", "literatür", "derinlemesine",
                     "kanıtlarla"],
        "read": ["SKILL.md", "references/research-protocol.md", "references/source-quality.md",
                 "references/synthesis-standard.md"],
        "template": "templates/research-notebook.md",
        "first_command": "research-init --topic ... --sub-question ... --max-queries 8",
        "stop_rule": "stop at the query budget; record remaining gaps instead of continuing silently",
        "also_consider": ["as-question-contract", "as-web-search", "as-evidence-audit"],
    },
    "as-wide-search": {
        "wants": "Compare many entities across the same fields, as a table",
        "wants_tr": "Birden çok varlığı aynı alanlarda tablo olarak karşılaştırma",
        "core": "1) Fix the entity × field matrix before searching. 2) Fill each cell from a page you actually opened. 3) Every remaining '?' becomes a sourced value or a declared gap.",
        "triggers": ["compare", "comparison", " vs ", "versus", "which is better", "alternatives",
                     "matrix", "karşılaştır", "hangisi daha", "alternatif", "matris",
                     "tablo olarak"],
        "read": ["SKILL.md", "references/matrix-method.md"],
        "template": "templates/wide-comparison-matrix.md",
        "first_command": "research-init --mode wide-matrix --entity ... --field ...",
        "stop_rule": "a ? cell is not acceptable in the final matrix — search, or declare a gap",
        "also_consider": ["as-deep-research", "as-decision-review"],
    },
    "as-evidence-audit": {
        "wants": "Check a draft's sources, numbers and claims",
        "wants_tr": "Bir taslağın kaynaklarını, sayılarını ve iddialarını denetleme",
        "core": "1) Extract every claim and number from the draft. 2) Check each against an opened source (link + verbatim quote). 3) Verdict is PASS only when every claim is grounded; otherwise list exactly what to fix.",
        "triggers": ["audit", "fact-check", "check the claims", "verify sources", "citations",
                     "denetle", "denetim", "iddiaları kontrol", "kaynakları kontrol"],
        "read": ["SKILL.md", "references/audit-rules.md"],
        "template": "templates/audit-verdict.md",
        "first_command": "audit-report --report-file FILE",
        "stop_rule": "deliver only on PASS; a FAIL lists exactly what must be fixed",
        "also_consider": ["as-deep-research"],
    },
    "as-delivery-verify": {
        "wants": "Prove that a change works before saying 'done'",
        "wants_tr": "'Bitti' demeden önce değişikliğin çalıştığını kanıtlama",
        "core": "1) Pick the verification level the claim requires. 2) Run the real command and capture its output. 3) Report at the observed level only — 'tested' means the test ran.",
        "triggers": ["prove", "verify delivery", "does it work", "is it done", "tested",
                     "before merging", "kanıtla", "teslimi kanıtla", "teslim doğrula",
                     "teslim edildi mi", "teslim kontrol", "çalıştığını göster",
                     "test edildi mi"],
        "read": ["SKILL.md", "references/level-selection.md"],
        "template": "templates/delivery-evidence.md",
        "first_command": "verify-delivery --check L2:... --command ...",
        "stop_rule": "never say 'done' or 'tested' above the level you observed",
        "also_consider": ["as-evidence-audit"],
    },
    "as-artifact-studio": {
        "wants": "Write a report, ADR, executive summary, slide outline or data schema",
        "wants_tr": "Rapor, ADR, yönetici özeti, sunum iskeleti veya veri şeması yazma",
        "core": "1) Pick the template matching the artifact type. 2) Fill every section from logged facts. 3) No invented content — sections without material stay marked TODO with the reason.",
        "triggers": ["write a report", "document", "executive summary", "presentation",
                     "postmortem", "data schema", "rapor yaz", "rapor hazırla", "doküman",
                     "özet çıkar", "sunum", "şema"],
        "read": ["SKILL.md", "references/writing-standards.md"],
        "template": "templates/technical-report.md",
        "first_command": "artifact-new --type ... --title ... --output ...",
        "stop_rule": "no pre-written content — the template provides structure, you provide substance",
        "also_consider": ["as-evidence-audit"],
    },
    "as-session-handoff": {
        "wants": "End, switch tools, delegate or resume work",
        "wants_tr": "Oturumu bitirme, araç değiştirme, devretme veya kaldığı yerden devam",
        "core": "1) List the state: done / in flight / blocked, each with file paths and the next command. 2) Write the handoff pack. 3) Reader test: the next agent must be able to start without asking anything.",
        "triggers": ["handoff", "end the session", "switch tools", "resume work",
                     "resume the session", "resume where", "pick up where", "pick up tomorrow",
                     "devir", "devret", "oturumu bitir", "kaldığım yerden", "yarın devam"],
        "read": ["SKILL.md", "references/handoff-protocol.md", "references/state-inventory.md"],
        "template": "templates/handoff-pack.md",
        "first_command": "handoff-pack --title ... --session-status ...",
        "stop_rule": "a handoff that forces the reader to ask 'where is the context?' has failed",
        "also_consider": [],
    },
    "as-spec-builder": {
        "wants": "Turn a request into a testable spec with acceptance criteria",
        "wants_tr": "Bir talebi kabul kriterli, sınanabilir bir tarif dosyasına çevirme",
        "core": "1) Write goal and non-goals as one-liners. 2) Turn stories into Given/When/Then criteria. 3) Break into tasks that each verify at least one criterion; spec-check must pass before code.",
        "triggers": ["spec ", "spec-", "spec:", "a spec", "the spec", "spec this", "spec out",
                     "specification", "acceptance criteria", "user story", "requirements doc",
                     "write requirements", "requirements spec", "spesifikasyon", "kabul kriteri",
                     "gereksinim dokümanı", "gereksinimleri yaz", "istenenleri tarif"],
        "read": ["SKILL.md", "references/acceptance-criteria.md", "references/task-breakdown.md"],
        "template": "templates/spec.md",
        "first_command": "spec-new --goal ... --story ... --non-goal ...",
        "stop_rule": "spec-check must PASS before implementation starts",
        "also_consider": ["as-delivery-verify", "as-devil-advocate"],
    },
    "as-knowledge-capture": {
        "wants": "Save, find and reuse reusable project knowledge as sourced Q&A",
        "wants_tr": "Yeniden kullanılabilir proje bilgisini kaynaklı soru-cevap olarak saklama",
        "core": "1) Write the question as the future user will phrase it. 2) Answer in ≤5 sentences, sourced or explicitly marked assumed. 3) Verify findability: kb-search must hit on the obvious keywords.",
        "triggers": ["remember this", "save this", "knowledge base", "reusable", "we decided",
                     "kaydet", "unutma", "bilgi tabanı", "tekrar kullan", "kararımızı kaydet"],
        "read": ["SKILL.md", "references/entry-standards.md", "references/lifecycle.md"],
        "template": "templates/kb-entry.md",
        "first_command": "kb-add --question ... --answer ... --source-url ...",
        "stop_rule": "entries are sourced or explicitly marked assumed — never present an assumption as fact",
        "also_consider": [],
    },
    "as-data-analysis": {
        "wants": "Analyze a data file the user provides (CSV, TSV, JSON, logs) with traceable numbers",
        "wants_tr": "Kullanıcının verdiği veri dosyasını (CSV, TSV, JSON, log) izlenebilir sayılarla analiz",
        "core": "1) Register the dataset (hash + question). 2) Log every number as a finding with the command or formula that produced it. 3) Answer only with logged findings; declare gaps instead of guessing.",
        "triggers": ["data analysis", "analyze the data", "analyze this file",
                     "analyze this dataset", "veri analizi", "analiz et", "dataset", "csv",
                     "tsv", "json file", "spreadsheet", "data file", "how many rows",
                     "trend in", "veri seti", "verileri", "kaç satır", "excel"],
        "read": ["SKILL.md", "references/dataset-intake.md", "references/computation-ledger.md",
                 "references/pitfalls.md"],
        "template": "templates/analysis-report.md",
        "first_command": "data-register --path FILE --question ...",
        "stop_rule": "never present a number that is not a logged finding — compute it or declare a gap",
        "also_consider": ["as-wide-search", "as-evidence-audit"],
    },
    "as-devil-advocate": {
        "wants": "Stress-test a plan, decision or spec before committing — the adversarial second opinion",
        "wants_tr": "Bir planı, kararı veya spesifikasyonu taahhüt öncesi stres testine sokma — advers ikinci görüş",
        "core": "1) Steelman the plan honestly. 2) Attack the 2-3 load-bearing assumptions, each with severity and what would defeat it. 3) The verdict is mechanical: BLOCK while a FATAL stands, GUARDS while a SERIOUS stands.",
        "triggers": ["devil's advocate", "devil advocate", "play devil", "what could go wrong",
                     "what's wrong with", "poke holes", "stress test", "stress-test",
                     "second opinion", "convince me this is wrong", "challenge this plan",
                     "too good to be true", "şeytanın avukat", "avukatlığını", "avukatını oyna",
                     "delik bul", "delik aç", "stres testi", "ikinci görüş", "neden yanlış",
                     "nereden yanıl", "zayıf nokta", "karşı argüman", "itiraz et"],
        "read": ["SKILL.md", "references/challenge-discipline.md", "references/attack-categories.md",
                 "references/premortem-protocol.md", "references/outside-view.md",
                 "references/cognitive-biases.md"],
        "template": "templates/challenge-report.md",
        "first_command": "devil-plan --archetype build|launch|migrate|hire|buy|process|idea|strategy|pricing|pitch|research-claim, then devil-open --claim \"...\" --steelman \"...\"",
        "stop_rule": "the verdict is BLOCK while any FATAL challenge is unanswered — answer it or change the plan",
        "also_consider": ["as-decision-review", "as-evidence-audit", "as-decision-journal"],
    },
    "as-question-contract": {
        "wants": "Pin what the question actually is — the decision it informs, the consumer, the budget — before research, analysis or building",
        "wants_tr": "Sorunun gerçekte ne olduğunu sabitleme — hangi karara girdi verecek, kim okuyacak, bütçe ne — araştırma/analiz/yapım öncesi",
        "core": "1) Restate the ask as the question, the decision it informs and who consumes the answer. 2) Scan for vague terms; ask the ONE question that would most change the answer, if any. 3) Proceed with qc-assume'd stated assumptions when nobody can answer; never silently guess scope.",
        "triggers": ["clarify", "before we start", "before you research", "what i actually need",
                     "real question", "scope it", "tam olarak ne", "gerçek soru", "önce netleştir",
                     "netleştirir misin", "kapsamı netleştir"],
        "read": ["SKILL.md", "references/contract-fields.md", "references/vague-terms.md"],
        "template": "templates/question-contract.md",
        "first_command": "qc-pin --question \"...\" --decision \"what this answer will inform\"",
        "stop_rule": "never answer a question whose decision and consumer are unpinned; proceed with qc-assume'd assumptions when the user cannot answer",
        "also_consider": ["as-local-advisor", "as-deep-research"],
    },
    "as-decision-journal": {
        "wants": "Log decisions with falsifiable predictions and confidences, resolve them against reality, read the calibration report",
        "wants_tr": "Kararları çürütülebilir tahmin ve güven düzeyiyle kaydetme, gerçeğe göre sonuçlandırma, kalibrasyon raporu okuma",
        "core": "1) Log the decision, its falsifiable prediction, your confidence (0-100) and a review date. 2) On the review date, resolve it HIT/MISS/PARTIAL with the lesson. 3) Read journal-report: confidence minus hit rate over 15 points means you are overconfident — spread your confidences.",
        "triggers": ["journal", "track this decision", "log the prediction", "how good were our calls",
                     "were we right", "calibration", "track record", "karar defteri",
                     "tahmini kaydet", "tahminler ne kadar tuttu", "haklı çıktık mı", "izleme kaydı"],
        "read": ["SKILL.md", "references/journal-discipline.md", "references/calibration.md"],
        "template": "templates/decision-entry.md",
        "first_command": "journal-log --decision ... --prediction ... --confidence N --review-by YYYY-MM-DD",
        "stop_rule": "resolve on evidence, not on hope; an overdue OPEN entry is a debt to reality",
        "also_consider": ["as-decision-review", "as-devil-advocate"],
    },
    "as-get-more-perspective": {
        "wants": "A panel of independent expert perspectives on a decision, strategy or dilemma",
        "wants_tr": "Bir karar, strateji veya ikilem üzerine bağımsız uzman bakış açılarından panel",
        "core": "1) Convene the panel (--preset board|strategy|idea|temporal|hats or custom --roles/--lens). 2) Table evidence before skeptic/finance speak. 3) Independent voices + cross-exam + optional Delphi R2 (panel-revise) + blindspot audit (panel-blindspot). 4) panel-synth decides mechanically without manufacturing agreement.",
        "triggers": ["perspective", "perspectives", "panel of experts", "advisory panel",
                     "virtual board", "board of advisors", "what would experts",
                     "different viewpoints", "points of view", "other perspectives",
                     "run it by a board", "second opinion from experts", "steelman both",
                     "perspektif", "bakış açı", "farklı açıdan", "değişik açıdan",
                     "danışma paneli", "uzmanlar ne düşünür", "uzmanlara sor", "kurul",
                     "heyet topla", "gözünden bak", "bir de şu açıdan"],
        "read": ["SKILL.md", "references/panel-roles.md", "references/delphi-and-lenses.md",
                 "references/synthesis-rules.md", "references/tinyfish-evidence.md"],
        "template": "templates/panel-report.md",
        "first_command": "panel-open --question \"...\" --context \"...\" --preset board|strategy|idea|temporal|hats",
        "stop_rule": "the synthesis is forbidden from manufacturing agreement — a split verdict is a valid answer, not a failed panel",
        "also_consider": ["as-devil-advocate", "as-grill-improve", "as-decision-review",
                          "as-question-contract", "as-decision-journal"],
    },
    "as-skill-evolve": {
        "wants": "Adapt a routed skill to the current request without modifying canonical SKILL.md, and govern gated durable skill overlays",
        "wants_tr": "Orijinal SKILL.md dosyasına dokunmadan skilli gelen talebe göre evrimleştirme ve kapılı overlay belleği yönetme",
        "core": "1) Pin canonical SKILL.md SHA-256 and emit a request-scoped evolved brief via evolve-adapt (never weaken base stop rules). 2) Execute the routed skill from that evolved brief. 3) Optionally log repeatable failure fixes via evolve-reflect and promote only after evolve-probe passes 0-regression + strict held-out gain inside the 5-slot cap.",
        "triggers": ["skill evolve", "skill-evolve", "skillenvolve", "evolve skill", "evolve the skill",
                     "adapt skill", "adapt the skill", "specialize skill", "self-evolving",
                     "skill overlay", "skilli evrim", "skill evrim", "skilli uyarla", "skill uyarla",
                     "talebe göre uyarla", "orijinali kalsın", "orjinali kalsın", "skill geliştir"],
        "read": ["SKILL.md", "references/evolution-protocol.md", "references/evidence-and-limits.md"],
        "template": "templates/evolved-skill-brief.md",
        "first_command": "evolve-adapt --skill <name> --prompt \"...\" --domain ... --stakes medium",
        "stop_rule": "canonical SKILL.md is strictly immutable; never weaken base stop rules or promote ties/regressions or exceed 5 active slots",
        "also_consider": ["as-local-advisor", "as-grill-improve", "as-devil-advocate"],
    },
    "as-grill-improve": {
        "wants": "Relentlessly grill and iteratively upgrade a raw idea, topic or strategy via Rumelt kernel, assumption map, frontier tree, Double Crux and dialectic synthesis",
        "wants_tr": "Ham bir fikri, konuyu veya stratejiyi Sokratik sorgulama, varsayım haritası, Double Crux ve diyalektik sentezle v2+'ya yükseltme",
        "core": "1) Open with thesis + Rumelt kernel (grill-open) and map HIGH-impact/LOW-certainty assumptions (grill-node). 2) Ask the active frontier in rounds (grill-frontier -> grill-answer) until danger-zone branches settle. 3) Pin the Double Crux (grill-crux) and synthesize a hardened v2+ thesis (grill-synthesize).",
        "triggers": ["grill me", "grill this", "grill my", "sharpen this idea", "improve this idea",
                     "improve my idea", "improve this strategy", "refine this strategy",
                     "refine my idea", "dialectic synthesis", "double crux", "rumelt",
                     "fikri geliştir", "fikrimi geliştir", "stratejiyi geliştir", "stratejimi geliştir",
                     "konuyu derinleştir", "sorgula ve geliştir", "fikri sıkıştır", "sıkı sorgula",
                     "fikri olgunlaştır", "stratejiyi keskinleştir", "fikrimi sorgula"],
        "read": ["SKILL.md", "references/rumelt-and-assumptions.md", "references/frontier-grilling.md",
                 "references/dialectic-synthesis.md"],
        "template": "templates/grill-report.md",
        "first_command": "grill-open --kind strategy --thesis \"...\"",
        "stop_rule": "do not call an idea HARDENED while DANGER_ZONE nodes stay open, Double Crux is unpinned, or a killed core premise lacks a pivot",
        "also_consider": ["as-get-more-perspective", "as-devil-advocate", "as-competing-hypotheses",
                          "as-decision-journal"],
    },
    "as-competing-hypotheses": {
        "wants": "Evaluate competing explanations, causal theories or strategic theses using CIA ACH disconfirmation matrix and diagnosticity sensitivity",
        "wants_tr": "Rakip açıklamaları, nedensel teorileri veya stratejik tezleri CIA ACH çürütme matrisiyle değerlendirme",
        "core": "1) List >=2 mutually exclusive hypotheses (ach-init) and all evidence with reliability (ach-evidence). 2) Rate every evidence x hypothesis cell (ach-rate), actively hunting for disconfirmations ('-' / '--'). 3) Run ach-sensitivity to spot linchpins and ach-report to rank by least inconsistent evidence.",
        "triggers": ["competing hypotheses", "analysis of competing hypotheses", "ach matrix",
                     "which hypothesis", "which theory is true", "rival theories", "alternative explanations",
                     "disconfirming evidence", "why is this happening", "rakip hipotez",
                     "alternatif hipotez", "rakip teori", "hangisi doğru teori", "çürütme matrisi",
                     "neden oluyor olabilir"],
        "read": ["SKILL.md", "references/ach-protocol.md"],
        "template": "templates/ach-matrix.md",
        "first_command": "ach-init --question \"...\" --hypothesis \"...\" --hypothesis \"...\"",
        "stop_rule": "rank by least inconsistent evidence, never confirming anecdotes; zero '-'/'--' ratings trigger a confirmation-bias warning",
        "also_consider": ["as-deep-research", "as-devil-advocate", "as-grill-improve"],
    },
    "as-brief-deconstructor": {
        "wants": "Deconstruct a client brief into the real commercial problem, human/consumer tension, platform idea and Marka Takimi scope",
        "wants_tr": "Müşteri brief'ini gerçek iş problemi, tüketici içgörüsü, platform fikri ve Marka Takımı kapsamına ayırma",
        "core": "1) Separate raw client ask from commercial problem (brief-open). 2) Pin human truth, brand truth, consumer tension and platform idea (brief-tension). 3) Lock deliverables, channels and out-of-scope boundaries (brief-scope) and gate via brief-check.",
        "triggers": ["client brief", "creative brief", "deconstruct brief", "platform idea", "consumer tension",
                     "müşteri brief", "brief aç", "brief incele", "briefi çöz", "içgörü", "tüketici içgörüsü",
                     "platform fikri", "marka stratejisi brief"],
        "read": ["SKILL.md", "references/karbonat-brief-craft.md"],
        "template": "templates/creative-brief.md",
        "first_command": "brief-open --client \"...\" --brand \"...\" --raw-brief \"...\" --business-problem \"...\"",
        "stop_rule": "brief-check returns NEEDS_CLIENT_PUSHBACK (exit 2) until commercial KPI, consumer tension, platform idea and out-of-scope are pinned",
        "also_consider": ["as-creative-director-review", "as-grill-improve", "as-get-more-perspective"],
    },
    "as-creative-director-review": {
        "wants": "Creative Director review: 6-axis campaign scoring, Full-Shoot vs Hybrid AI-CGI vs Full-AI production matrix and RÖK pre-flight",
        "wants_tr": "Kreatif Direktör değerlendirmesi: 6 eksenli kampanya puanlama, Çekim / Hibrit AI-CGI / Full-AI prodüksiyon kararı ve RÖK kontrolü",
        "core": "1) Open campaign review (cd-open) and score routes across 6 axes + logo-swap test (cd-score). 2) Validate production tier — full-shoot vs hybrid-ai vs full-ai (cd-production). 3) Run RÖK & AI IP/likeness pre-flight (cd-rok-check) and let cd-verdict gate GREENLIGHT vs REWORK vs KILL.",
        "triggers": ["creative director", "campaign review", "creative review", "logo swap", "hybrid ai",
                     "full ai commercial", "rok check", "kreatif direktör", "kampanya incele", "kampanya değerlendir",
                     "reklam filmi", "prodüksiyon kararı", "hibrit yapay zeka", "rök kontrol", "reklam özdenetim"],
        "read": ["SKILL.md", "references/production-and-rok.md"],
        "template": "templates/cd-review.md",
        "first_command": "cd-open --campaign \"...\" --platform-idea \"...\" --production-tier hybrid-ai",
        "stop_rule": "cd-verdict blocks on logo-swap failure, score <6.0 or open RÖK / AI IP-likeness blockers",
        "also_consider": ["as-brief-deconstructor", "as-devil-advocate", "as-get-more-perspective"],
    },
    "as-agency-president": {
        "wants": "Agency President desk: Pitch Go/No-Go ROI gate, retainer profitability & scope-creep audit, Marka Takimi capacity protection",
        "wants_tr": "Ajans Başkanı masası: Konkür/Pitch Go-NoGo ROI kapısı, retainer kârlılık/kapsam kayması ve Marka Takımı kapasite koruması",
        "core": "1) Gate pitches on Expected ROI, spec-work trap and team load (agency-pitch-gate). 2) Audit retainer burn %, effective hourly rate and scope creep (agency-retainer-health). 3) Protect Marka Takimi balance & low turnover (agency-team-check) and render PRESIDENT_DESK.md.",
        "triggers": ["agency president", "pitch go no-go", "spec pitch", "retainer profitability", "over-servicing",
                     "brand team", "ajans başkanı", "konkür", "konküre girelim mi", "pitch kararı", "retainer kârlılık",
                     "marka takımı", "kapsam kayması", "ekip doluluk"],
        "read": ["SKILL.md", "references/agency-economics.md"],
        "template": "templates/president-desk.md",
        "first_command": "agency-pitch-gate --client \"...\" --annual-fee ... --pitch-cost ... --win-prob ...",
        "stop_rule": "never enter a NO_GO unpaid spec trap or ignore >115% retainer over-servicing / >85% Marka Takimi burnout",
        "also_consider": ["as-brief-deconstructor", "as-devil-advocate", "as-decision-journal"],
    },
    "as-ai-visual-director": {
        "wants": "Vendor-neutral AI visual & video direction for Claude Desktop: code vs generation, reference-first real people, canonical anchors & visual QA loop",
        "wants_tr": "Claude Desktop için AI görsel ve video yönetmenliği: kod-vs-üretim seçimi, referans-öncelikli tutarlılık, storyboard hattı ve görsel doğruluk QA",
        "core": "1) Route asset type via vis-route (exact text/charts/storyboards -> HTML/CSS code; real people -> reference-first). 2) Lock canonical characters/3D packshots via vis-anchor. 3) Stage shots/videos with natural prose (vis-shot) and verify rendered pixels before shipping (vis-verify).",
        "triggers": ["ai visual", "visual direction", "image prompt", "video prompt", "storyboard", "character consistency",
                     "turnaround sheet", "pinned frame", "ai görsel", "görsel prompt", "video prompt", "storyboard hazırla",
                     "karakter tutarlılığı", "sahne tutarlılığı", "yapay zeka görsel", "ai video yönetmeni"],
        "read": ["SKILL.md", "references/visual-consistency-and-video.md"],
        "template": "templates/production-bible.md",
        "first_command": "vis-route --asset-type storyboard --recurring-subject",
        "stop_rule": "never trust raw image models with exact copy/numbers (build in HTML/CSS) and never ship unverified shots",
        "also_consider": ["as-creative-director-review", "as-pitch-deck-craft"],
    },
    "as-pitch-deck-craft": {
        "wants": "Claude Desktop pitch deck, slides & client proposal craft: narrative blueprint, wall-of-text guard, placeholder scan & ruthless Visual QA loop",
        "wants_tr": "Claude Desktop için konkür sunumu, slayt ve müşteri teklif tasarımı: anlatı iskeleti, duvar-yazısı uyarısı, yer tutucu taraması ve görsel QA",
        "core": "1) Pin deck audience, format, palette and slide count (deck-init). 2) Map assertion-led slides keeping pitch density <=65 words (deck-slide) using brand-creative anti-AI-slop rules. 3) Render & inspect slides assuming defects exist (deck-qa) and pass deck-check before client delivery.",
        "triggers": ["pitch deck", "slide deck", "presentation", "pptx", "credentials deck", "client proposal",
                     "visual qa", "sunum hazırla", "konkür sunumu", "slayt", "deck hazırla", "sunum tasarımı",
                     "teklif dokümanı", "slayt kontrol"],
        "read": ["SKILL.md", "references/deck-visual-qa.md", "references/brand-creative-decks.md"],
        "template": "templates/deck-qa.md",
        "first_command": "deck-init --title \"...\" --audience creative-pitch --format pptx --target-slides 15",
        "stop_rule": "never deliver a deck with open visual QA failures, leftover placeholders, or zero rendered visual inspections",
        "also_consider": ["as-brief-deconstructor", "as-ai-visual-director", "as-design-asset-studio", "as-devil-advocate"],
    },
    "as-design-asset-studio": {
        "wants": "Author social-media graphics, posters, 21x21 infographics & branded visual assets in pixel-precise HTML/CSS/SVG with 11 curated palettes",
        "wants_tr": "Sosyal medya görselleri, afiş, 21x21 infografik ve marka tema paletlerini HTML/CSS/SVG ile piksel hassasiyetinde üretme",
        "core": "1) Select theme tokens (asset-theme) and plan exact canvas + 21x21 infographic layout x style (asset-plan). 2) Author self-contained HTML/CSS or SVG directly for Claude Desktop Artifacts. 3) Run asset-check to verify zero placeholders or broken external links.",
        "triggers": ["infographic", "poster", "social media graphic", "carousel", "theme palette", "design asset",
                     "infografik", "afiş", "sosyal medya görseli", "karusel", "tema paleti", "tasarım varlığı",
                     "bento grid", "svg grafik"],
        "read": ["SKILL.md", "references/profiles-social-poster.md", "references/infographic-21x21-matrix.md",
                 "references/theme-palettes.md"],
        "template": "templates/asset-brief.md",
        "first_command": "asset-plan --title \"...\" --asset-type infographic --format instagram-4x5 --theme klein-swiss-editorial",
        "stop_rule": "never ship HTML/SVG assets with leftover placeholders, broken CDN links or unverified viewBox dimensions",
        "also_consider": ["as-ai-visual-director", "as-editorial-showcase", "as-pitch-deck-craft"],
    },
    "as-editorial-showcase": {
        "wants": "Build magazine-quality editorial case studies, brand books, annual reports & self-contained campaign microsite HTML prototypes",
        "wants_tr": "Dergi kalitesinde editoryal vaka kitapları, marka kitapları ve tek dosyalık kampanya mikrosite HTML prototipleri üretme",
        "core": "1) Pick magazine-spread or campaign-microsite mode and curated theme (editorial-scaffold). 2) Customize narrative spreads, photography slots and big-number cards without rounded-card clutter. 3) Validate responsive single-file portability via editorial-check.",
        "triggers": ["editorial report", "photo magazine", "brand book", "case study layout",
                     "landing page scaffold", "campaign landing page", "landing page html",
                     "campaign microsite", "microsite", "mikrosite", "html prototype", "design system",
                     "dergi raporu", "vaka kitabı", "marka kitabı", "kampanya mikrositesi",
                     "landing page tasarla", "editoryal tasarım"],
        "read": ["SKILL.md", "references/editorial-magazine-system.md", "references/microsite-and-design-tokens.md"],
        "template": "templates/editorial-brief.md",
        "first_command": "editorial-scaffold --mode campaign-microsite --brand \"...\" --title \"...\" --tagline \"...\" --output showcase.html",
        "stop_rule": "editorial-check must PASS (responsive viewport, inlined CSS, H1 hierarchy, zero placeholders) before client preview",
        "also_consider": ["as-design-asset-studio", "as-ai-visual-director", "as-pitch-deck-craft"],
    },
    "as-award-jury-simulator": {
        "wants": "Simulate Effie Türkiye, Felis, Kristal Elma & Brandverse juries with official weights, DQ linters (blind leaks, forbidden Effie case video) and case-film scripts",
        "wants_tr": "Effie Türkiye, Felis, Kristal Elma ve Brandverse jürilerini resmi ağırlıklar, diskalifiye kontrolleri ve 2 dk vaka filmi senaryosuyla simüle etme",
        "core": "1) Open program & log sourced baseline/result/confounder metrics (award-open + award-evidence). 2) Score on official rubric (award-score). 3) Run award-audit to catch Effie blind leaks or forbidden case videos before award-pack.",
        "triggers": ["effie", "felis", "kristal elma", "brandverse", "award case", "award submission",
                     "jury simulator", "case film script", "ödül başvurusu", "ödül dosyası",
                     "vaka filmi", "jüri simülatörü", "effie başvurusu", "kristal elma başvurusu"],
        "read": ["SKILL.md", "references/award-rubrics-turkey.md"],
        "template": "templates/award-case.md",
        "first_command": "award-open --campaign \"...\" --brand \"...\" --program effie --category \"...\" --air-dates \"2026-01..2026-06\"",
        "stop_rule": "award-audit must return SUBMISSION_READY (zero Effie blind leaks, zero forbidden case videos, sourced baselines & confounders addressed) before filing",
        "also_consider": ["as-evidence-audit", "as-devil-advocate", "as-editorial-showcase"],
    },
    "as-brand-strategy-architect": {
        "wants": "Cenk's Head of Strategy desk: Ehrenberg-Bass Category Entry Points (CEPs), Jenni Romaniuk Distinctive Brand Assets (Fame x Uniqueness) & Karbonat 4-pillar architecture",
        "wants_tr": "Head of Strategy masası: Ehrenberg-Bass Kategori Giriş Noktaları (CEP), Ayırt Edici Marka Varlıkları (DBA) ve Karbonat 4 sütunlu marka mimarisi",
        "core": "1) Pin commercial ambition & perception shift (strat-open). 2) Map >=3 CEPs and audit >=2 DBAs on Fame x Uniqueness to block premature rebrands. 3) Map positioning across Karbonat's 4 pillars and pass strat-check.",
        "triggers": ["brand architecture", "brand positioning", "category entry point", "distinctive brand asset",
                     "ehrenberg-bass", "mental availability", "head of strategy", "marka stratejisi",
                     "marka konumlandırma", "marka mimarisi", "kategori giriş noktası", "ayırt edici marka varlığı"],
        "read": ["SKILL.md", "references/ehrenberg-bass-strategy.md"],
        "template": "templates/brand-architecture.md",
        "first_command": "strat-open --brand \"...\" --category \"...\" --business-ambition \"...\" --current-perception \"...\" --desired-territory \"...\"",
        "stop_rule": "strat-check must return BOARDROOM_READY (>=3 CEPs with GROWTH whitespace, >=2 DBAs, zero unapproved premature rebrand traps)",
        "also_consider": ["as-brief-deconstructor", "as-grill-improve", "as-get-more-perspective"],
    },
    "as-newbiz-chemistry-radar": {
        "wants": "Proactive outbound CMO chemistry & 1-page door-opener matcher using Karbonat's verified 189-award Ödül Müzesi and Anti-Free-Spec boundary",
        "wants_tr": "Proaktif CMO tanışma toplantısı, kategori körlüğü (sea of sameness) analizi ve Karbonat'ın 189 ödüllü arşivinden kanıt eşleştirici",
        "core": "1) Pin prospect trigger & category sea-of-sameness cliché (biz-scan). 2) Match verified Karbonat Ödül Müzesi proof points (biz-proof-match). 3) Pass Anti-Free-Spec gate (biz-chemistry) and emit CMO_DOOR_OPENER.md.",
        "triggers": ["new business", "cmo outreach", "chemistry meeting", "door opener", "sea of sameness",
                     "outbound pitch", "prospect scan", "yeni iş geliştirme", "cmo toplantısı",
                     "tanışma toplantısı", "kapı açıcı", "proaktif teklif", "ödül müzesi eşleştir"],
        "read": ["SKILL.md", "references/cmo-chemistry-playbook.md"],
        "template": "templates/cmo-door-opener.md",
        "first_command": "biz-scan --prospect \"...\" --category \"...\" --rival-cliche \"...\" --whitespace-angle \"...\" --trigger-event \"...\"",
        "stop_rule": "biz-chemistry must pass Anti-Free-Spec gate (zero unpaid campaign concepts given away in chemistry meetings)",
        "also_consider": ["as-agency-president", "as-wide-search", "as-pitch-deck-craft"],
    },
    "as-cfo-effectiveness-lab": {
        "wants": "Win CFO/CMO brand-budget debates via IPA category Brand:Activation splits, eSOV math, Going Dark erosion & System1 Right-Brain pre-testing",
        "wants_tr": "CFO/CMO bütçe savunması: IPA 60/40 kategori oranları, eSOV pazar payı modeli, Going Dark kaybı ve System1 reklam ön-testi",
        "core": "1) Benchmark category Brand:Activation split & Going Dark decay (eff-budget). 2) Model eSOV market-share growth (eff-esov). 3) Audit concept on System1 Star/Right-Brain & 3s Brand Fluency (eff-pretest) and emit CFO_EFFECTIVENESS_MEMO.md.",
        "triggers": ["cfo budget", "60/40", "binet", "esov", "excess share of voice", "going dark",
                     "system1", "cost of dull", "brand fluency", "pre-test ad", "cfo bütçe",
                     "marka bütçesi", "reklam ön testi", "pazar payı modeli", "aktivasyon oranı"],
        "read": ["SKILL.md", "references/ipa-system1-benchmarks.md"],
        "template": "templates/cfo-effectiveness-memo.md",
        "first_command": "eff-budget --brand \"...\" --category finance --current-brand-pct 35 --going-dark-years 1",
        "stop_rule": "eff-pretest must PASS (Star >= 2.5 and early 3s DBA branding) before committing full shoot & media budget",
        "also_consider": ["as-brand-strategy-architect", "as-award-jury-simulator", "as-devil-advocate"],
    },
    "as-turkey-risk-shield": {
        "wants": "Pre-air Turkish legal & cultural shield: 1 Aug 2026 Reklam Kurulu 6502 fine-band audit + Turkish social media 'Linç' backlash detector",
        "wants_tr": "Yayın öncesi Türkiye hukuk & linç kalkanı: 1 Ağustos 2026 Reklam Kurulu ceza hesabı (6502) ve sosyal medya linç / kültürel kriz tarayıcısı",
        "core": "1) Audit ad copy & channel against 1 Aug 2026 Reklam Kurulu overhaul (tr-reklam-audit). 2) Scan special-day, AI-slop, shrinkflation & crisis-tone backlash risks (tr-linc-scan). 3) Render TURKEY_RISK_SHIELD.md.",
        "triggers": ["reklam kurulu", "greenwashing", "dark pattern", "bindirim indirim", "linç riski",
                     "linc riski", "sosyal medya krizi", "kültürel hassasiyet", "10 kasım", "8 mart",
                     "turkey risk shield", "backlash scan", "ceza riski", "yeşil aklama", "örtülü reklam"],
        "read": ["SKILL.md", "references/reklam-kurulu-2026-and-linc.md"],
        "template": "templates/turkey-risk-shield.md",
        "first_command": "tr-reklam-audit --campaign \"...\" --channel internet-social --copy-text \"...\"",
        "stop_rule": "tr-reklam-audit (LEGAL_CLEAR) and tr-linc-scan (CLEAR_TO_AIR) must both PASS before airing",
        "also_consider": ["as-creative-director-review", "as-devil-advocate"],
    },
    "as-agency-pricing-architect": {
        "wants": "Solve the AI Efficiency Paradox, enforce AMI 55/25/20 AGI margins, build Blair Enns 3-option value proposals & Turkish TÜFE/FX inflation MSAs",
        "wants_tr": "AI verimlilik paradoksu çözümü, AMI 55/25/20 AGI kârlılığı, Blair Enns 3 seçenekli değer fiyatlaması ve Türkiye TÜFE/kur retainer sözleşmesi",
        "core": "1) Stress-test Account AGI on AMI 55/25/20 (price-agi). 2) Convert hourly scopes to Blair Enns 3-Option AI-Velocity pricing (price-ai-options) & TÜFE/FX MSA clauses (price-inflation-msa). 3) Stage value-anchored renewal (price-renegotiate).",
        "triggers": ["agency pricing", "ai efficiency paradox", "blair enns", "agi margin", "55/25/20",
                     "retainer renegotiation", "inflation clause", "tüfe retainer", "fiyat revizyonu",
                     "ajans fiyatlama", "değer bazlı fiyatlama", "retainer yenileme", "enflasyon zammı"],
        "read": ["SKILL.md", "references/ai-era-agency-pricing.md"],
        "template": "templates/pricing-architecture.md",
        "first_command": "price-agi --client \"...\" --gross-revenue 500000 --pass-throughs 100000 --delivery-cost 240000 --overhead-cost 100000",
        "stop_rule": "price-renegotiate strictly blocks internal-cost excuses (rent/salaries/overhead); anchor exclusively on client outcomes & velocity",
        "also_consider": ["as-agency-president", "as-newbiz-chemistry-radar", "as-devil-advocate"],
    },
    "as-idea-divergence-engine": {
        "wants": "Break LLM mode collapse with Goldenberg 6/16 award templates, Koestler bisociation, tail sampling & ESOMAR synthetic-audience guardrails",
        "wants_tr": "LLM klişelerini kırarak Goldenberg 6/16 ödüllü reklam şablonları, Koestler bisosiasyon ve yenilik taramasıyla özgün yaratıcı alanlar üretme",
        "core": "1) Open morphological box with banned clichés (idea-box). 2) Generate >=3 orthogonal seeds across distinct Goldenberg templates & distant Koestler matrices with tail p<0.20 (idea-seed). 3) Pass idea-novelty deduplication gate.",
        "triggers": ["goldenberg", "creativity template", "bisociation", "divergent ideation", "creative territories",
                     "mode collapse", "artificial hivemind", "yaratıcı fikir üret", "özgün fikir",
                     "klişe kır", "fikir çeşitliliği", "yaratıcı alanlar"],
        "read": ["SKILL.md", "references/goldenberg-and-diversity.md"],
        "template": "templates/idea-territories.md",
        "first_command": "idea-box --brand \"...\" --brief-tension \"...\" --ban-cliche \"...\"",
        "stop_rule": "idea-novelty must return ORTHOGONAL_PASS (>=3 distinct Goldenberg templates, zero Jaccard >=0.50 hivemind collisions); zero-shot ungrounded demographic personas are blocked",
        "also_consider": ["as-strategy-concept-comparator", "as-integrative-synthesizer", "as-grill-improve"],
    },
    "as-strategy-concept-comparator": {
        "wants": "Compare 3-6 strategies or campaign concepts without bias via position-swapped pairwise tournaments, Bradley-Terry MLE, Pugh Matrix, Wardley & WWHTBT",
        "wants_tr": "3-6 strateji veya kampanya fikrini önyargısız karşılaştırma: konum-değişmeli ikili turnuva, Bradley-Terry sıralaması, Pugh Matrisi ve WWHTBT",
        "core": "1) Open comparison with Datum (cmp-open) and add normalized candidates with Porter trade-off, Wardley stage & WWHTBT (cmp-add). 2) Record position-swapped pairwise matches (cmp-match). 3) Compute Bradley-Terry MLE, Pugh Matrix & Pareto-diverse Parents A/B (cmp-rank).",
        "triggers": ["compare concepts", "compare strategies", "bradley-terry", "pugh matrix", "pairwise tournament",
                     "wwhtbt", "what would have to be true", "fikir karşılaştır", "strateji karşılaştır",
                     "konsept karşılaştır", "hangisi daha güçlü", "ikili turnuva"],
        "read": ["SKILL.md", "references/debiased-comparison-protocol.md"],
        "template": "templates/concept-comparison.md",
        "first_command": "cmp-open --question \"...\" --datum-id C1",
        "stop_rule": "Every pair must be evaluated in both orders (A,B) and (B,A); position-flip rate >25% flags weak contrast before synthesis",
        "also_consider": ["as-integrative-synthesizer", "as-decision-review", "as-idea-divergence-engine"],
    },
    "as-integrative-synthesizer": {
        "wants": "Synthesize Parent A + Parent B into a verified Hybrid Concept C via Martin & Riel's Hidden Gem / Double Down / Decomposition pathways + Anti-Compromise Circuit Breaker",
        "wants_tr": "İki güçlü strateji/fikri sulandırmadan sentezleme (A + B -> C): Hidden Gem, Double Down, Decomposition ve Anti-Uzlaşma devre kesicisi",
        "core": "1) Pin Parent A, Parent B & their either/or tension (syn-open). 2) Draft candidate hybrids along Hidden Gem, Double Down or Decomposition with explicit Porter trade-offs (syn-draft). 3) Gate via syn-verify (must beat BOTH parents >50%) before syn-report.",
        "triggers": ["synthesize ideas", "synthesize strategies", "integrative thinking", "hidden gem",
                     "combine concepts", "hybrid concept", "fikir sentezle", "strateji sentezle",
                     "iki fikri birleştir", "hibrit konsept", "sentezleme"],
        "read": ["SKILL.md", "references/integrative-synthesis-protocol.md"],
        "template": "templates/integrative-synthesis.md",
        "first_command": "syn-open --parent-a \"...\" --parent-b \"...\" --core-tension \"...\"",
        "stop_rule": "syn-verify rejects any mushy compromise unless Hybrid C beats BOTH Parent A and Parent B (>50%) with Rumelt consistency intact",
        "also_consider": ["as-strategy-concept-comparator", "as-idea-divergence-engine", "as-devil-advocate"],
    },
    "as-geo-share-of-model": {
        "wants": "Audit multi-engine AI Search Visibility (Share of Model™) across ChatGPT/Answer-Engine/Gemini/Claude & optimize brand proof blocks via Princeton KDD 2024 GEO levers",
        "wants_tr": "Yapay zeka arama görünürlüğü (GEO/AEO · Share of Model™) rakip karşılaştırması, Princeton KDD 2024 kanıt bloğu denetimi ve marka stratejisi yol haritası",
        "core": "1) Benchmark client vs category leader across >=2 AI engines (geo-audit). 2) Audit copy for quotes (+40.9%), stats (+30.6%), citations (+27.5%) & keyword stuffing (-8.3%) via geo-proof-check. 3) Emit GEO_SHARE_OF_MODEL.md via geo-playbook.",
        "triggers": ["share of model", "geo audit", "aeo", "ai search visibility", "generative engine optimization",
                     "agentic commerce", "yapay zeka arama", "chatgpt görünürlük", "geo stratejisi",
                     "ai arama optimizasyonu", "marka ai görünürlüğü"],
        "read": ["SKILL.md", "references/geo-share-of-model-guide.md"],
        "template": "templates/geo-share-of-model.md",
        "first_command": "geo-audit --brand \"...\" --category \"...\" --engine chatgpt --client-som-pct 15 --leader-name \"...\" --leader-som-pct 48",
        "stop_rule": "geo-proof-check blocks legacy keyword stuffing (>4.5% density) and requires multi-engine verification (conversational vs citation-first AI engines share only ~11% domains)",
        "also_consider": ["as-brand-strategy-architect", "as-wide-search", "as-newbiz-chemistry-radar"],
    },
    "as-talent-sonic-production": {
        "wants": "Audit celebrity vampire risk, normalize Triple-Bid production quotes, lint PPM sign-offs & score Turkish radio/sonic branding assets",
        "wants_tr": "Ünlü vampir etkisi testi, 3 yapım şirketi teklif kıyaslama (Triple-Bid), PPM çekim öncesi denetimi ve radyo/jingle sonic branding kontrolü",
        "core": "1) Gate celebrity fit & vampire risk (talent-vampire-check). 2) Audit radio/audio pacing & early brand mention (sonic-audio-audit). 3) Normalize 3 production bids (prod-triple-bid) & verify PPM sign-offs (prod-ppm-lint).",
        "triggers": ["celebrity fit", "vampire effect", "triple bid", "production bid", "ppm checklist",
                     "sonic branding", "radio script", "jingle", "ünlü seçimi", "vampir etkisi",
                     "yapım teklifi", "prodüksiyon teklifi", "radyo spotu", "ses logosu", "ppm kontrol"],
        "read": ["SKILL.md", "references/talent-production-and-sonic.md"],
        "template": "templates/production-ppm-brief.md",
        "first_command": "talent-vampire-check --talent \"...\" --brand \"...\" --brand-congruence 8 --other-brand-deals-12m 1 --scandal-risk 2 --idea-survives-without-celebrity",
        "stop_rule": "Never greenlight celebrity fees if talent-vampire-check returns REJECT_VAMPIRE_RISK or shoot if prod-ppm-lint fails",
        "also_consider": ["as-creative-director-review", "as-turkish-copy-verbal-studio", "as-agency-president"],
    },
    "as-turkish-copy-verbal-studio": {
        "wants": "Copywriter desk: persistent Turkish verbal-identity.json per brand, OOH 7-word cap, >15% cliché linter & regulated-claim safety pre-filter",
        "wants_tr": "Metin yazarı masası: markaya özel Türkçe sözlü kimlik, açıkhava 7 kelime sınırı, %15 klişe tarayıcısı ve regüle iddia güvenlik kapısı",
        "core": "1) Pin brand addressing (sen/siz), tone & banned clichés (copy-verbal-init). 2) Lint TV/Reels/OOH/social copy for pacing, cliché ratio & regulated claims (copy-lint). 3) Rewrite flagged lines until copy-lint returns COPY_APPROVED.",
        "triggers": ["copywriter", "verbal identity", "turkish copy", "ooh headline", "slogan",
                     "metin yazarı", "reklam metni", "sözlü kimlik", "açıkhava başlığı", "klişe tarama", "metin kontrol"],
        "read": ["SKILL.md", "references/turkish-verbal-craft.md"],
        "template": "templates/verbal-identity.md",
        "first_command": "copy-verbal-init --brand \"...\" --addressing sen --tone \"...\" --regulated-category none",
        "stop_rule": "copy-lint must return COPY_APPROVED (OOH <=7 words, cliché <=15%, zero prohibited regulated claims)",
        "also_consider": ["as-talent-sonic-production", "as-turkey-risk-shield", "as-brand-strategy-architect"],
    },
    "as-stakeholder-media-architect": {
        "wants": "B2B2C multi-stakeholder message matrix (consumer/usta/bayi/mimar), COM-B behavior-barrier gate & cross-media/retail-media reach referee",
        "wants_tr": "Çok paydaşlı B2B2C mesaj matrisi (ev sahibi/usta/mimar/bayi), COM-B davranış bariyeri ve perakende medya / CTV erişim hakemi",
        "core": "1) Validate >=3 decision stakeholders + COM-B barrier match (b2b2c-matrix-check). 2) Audit media agency plans for >100% deduplication errors, frequency waste & retail-media DBA coherence (media-attention-referee). 3) Resolve all blocked gaps before client media sign-off.",
        "triggers": ["b2b2c", "stakeholder matrix", "com-b", "behavior barrier", "retail media", "media plan audit",
                     "deduplication", "perakende medya", "medya planı denetle", "çok paydaşlı", "usta bayi", "davranış bariyeri"],
        "read": ["SKILL.md", "references/b2b2c-and-media-referee.md"],
        "template": "templates/b2b2c-stakeholder-matrix.md",
        "first_command": "b2b2c-matrix-check --brand \"...\" --brand-promise \"...\" --behavior-barrier opportunity --proposed-tactic integrated-channel-enablement --stakeholder \"Ev Sahibi|...|TV\" --stakeholder \"Usta|...|Dealer\" --stakeholder \"Bayi|...|B2B\"",
        "stop_rule": "b2b2c-matrix-check rejects awareness-film-only tactics on Opportunity barriers; media-attention-referee blocks naive >100% reach sums",
        "also_consider": ["as-brand-strategy-architect", "as-cfo-effectiveness-lab", "as-geo-share-of-model"],
    },
    "as-havas-meaningful-converged": {
        "wants": "Havas Meaningful Brands (Functional/Personal/Collective vs 78% apathy), Converged.AI 4-pillar check & Havas Village One-P&L alignment",
        "wants_tr": "Havas Meaningful Brands (Fonksiyonel/Kişisel/Kolektif vs %78 marka ilgisizliği), Converged.AI 4 sütun ve Village One-P&L denetimi",
        "core": "1) Score brand meaning pillars (havas-meaningful-audit). 2) Map Creative/Media/CX/PR/Health under One-P&L (havas-village-pnl). 3) Close equity or silo gaps before global pitch.",
        "triggers": ["meaningful brands", "converged", "havas village", "one p&l", "dynamic adaptability", "brand apathy", "havas"],
        "read": ["SKILL.md", "references/havas-meaningful-converged.md"],
        "template": "SKILL.md",
        "first_command": "havas-meaningful-audit --brand \"...\" --functional 7 --personal 7 --collective 6 --adaptability 8",
        "stop_rule": "Score must clear MEANINGFUL_READY (>=65/100) and Village must include >=3 integrated disciplines",
        "also_consider": ["as-brand-strategy-architect", "as-global-cx-delivery-hub"],
    },
    "as-eu-us-compliance-shield": {
        "wants": "Cross-border EU AI Act Art. 50 (€15M/3%), US FTC Endorsement Guides, UK ASA CAP & GDPR/CCPA campaign compliance gate",
        "wants_tr": "AB AI Act Md. 50 (€15M/%3), ABD FTC Endorsement, İngiltere ASA CAP ve GDPR/CCPA sınır ötesi reklam uyum kapısı",
        "core": "1) Audit campaign assets & AI disclosures across EU/US/UK (eu-us-ad-audit). 2) Flag missing watermarks or synthetic endorsements. 3) Re-run until CROSS_BORDER_CLEARED.",
        "triggers": ["eu ai act", "article 50", "ftc", "asa uk", "gdpr", "ccpa", "deepfake label", "cross-border compliance", "europe", "usa compliance"],
        "read": ["SKILL.md", "references/eu-us-compliance.md"],
        "template": "SKILL.md",
        "first_command": "eu-us-ad-audit --campaign \"...\" --markets EU,US,UK --uses-ai --ai-disclosed --human-reviewed",
        "stop_rule": "Block launch if EU AI Act Art. 50 disclosure or US FTC endorsement check fails",
        "also_consider": ["as-turkey-risk-shield", "as-agency-president"],
    },
    "as-global-cx-delivery-hub": {
        "wants": "HAVAS CX Global Delivery hub economics (TR->EU/US near-shore margin, FX & timezone) plus Prosumer (top 15-20%) trend scanner",
        "wants_tr": "HAVAS CX Global Delivery (TR→Avrupa/ABD near-shore marj, kur & saat dilimi) ve Prosumer (%15-20 öncü tüketici) tarayıcısı",
        "core": "1) Check near-shore blended rate & margin vs FX (cx-hub-margin-check). 2) Scan Prosumer cultural shifts across EU/US/TR (prosumer-shift-scan). 3) Lock SLA and insight before contracting.",
        "triggers": ["global delivery", "havas cx", "nearshore", "near-shore", "prosumer", "eu us margin", "blended rate", "timezone overlap"],
        "read": ["SKILL.md", "references/global-cx-prosumer.md"],
        "template": "SKILL.md",
        "first_command": "cx-hub-margin-check --client \"...\" --region EU --bill-rate-eur 95 --delivery-cost-eur 48 --overlap-hours 5 --utilization-pct 76",
        "stop_rule": "Flag margin below 35% gross or timezone overlap under 3 hours for EU/US pods",
        "also_consider": ["as-agency-pricing-architect", "as-havas-meaningful-converged"],
    },
    "as-thought-leader-social-studio": {
        "wants": "Executive LinkedIn, newsletter & GEO-citable thought-leadership desk: 210-char hook gate, AI-slop linter & 4-channel repurposing",
        "wants_tr": "Yönetici LinkedIn, newsletter ve GEO-alıntılanabilir düşünce liderliği masası: 210 karakter hook, AI-klişe taraması ve 4 kanallı dönüşüm",
        "core": "1) Lint drafts for hook fold, slop & citations (thought-post-lint). 2) Repurpose 1 thesis into LinkedIn + Newsletter + GEO + thread (newsletter-repurpose). 3) Publish only after READY_TO_PUBLISH.",
        "triggers": ["linkedin", "newsletter", "bulten", "bülten", "thought leadership", "social thread", "substack", "posthumanism", "essay"],
        "read": ["SKILL.md", "references/executive-social-geo.md"],
        "template": "SKILL.md",
        "first_command": "thought-post-lint --text \"...\"",
        "stop_rule": "Clear AI-slop hits and include >=1 concrete stat + source anchor before publishing",
        "also_consider": ["as-geo-share-of-model", "as-havas-meaningful-converged"],
    },
}

_WORD_START = r"(?<![a-z0-9çğıöşüâîû])"

_TR_FOLD = str.maketrans({
    "ı": "i", "İ": "i", "ş": "s", "Ş": "s", "ğ": "g", "Ğ": "g",
    "ü": "u", "Ü": "u", "ö": "o", "Ö": "o", "ç": "c", "Ç": "c",
    "â": "a", "Â": "a", "î": "i", "Î": "i", "û": "u", "Û": "u",
})


def _fold(text: str) -> str:
    """Case-fold and strip Turkish diacritics so ASCII-typed TR ('secenegi',
    'kanitla', 'yapmaliyim') matches diacritic triggers ('seçenek', 'kanıtla')."""
    return text.translate(_TR_FOLD).lower()


def _trigger_hits(prompt: str, triggers: List[str]) -> List[str]:
    """Return the subset of triggers present in the prompt (word-start anchored,
    prefix matching so 'compare' also matches 'comparison' / 'comparing').
    Matching is diacritic-insensitive on both sides."""
    text = " " + _fold(prompt) + " "
    hits: List[str] = []
    for trig in triggers:
        needle = _fold(trig)
        pattern = _WORD_START + re.escape(needle)
        if re.search(pattern, text):
            hits.append(trig)
    return hits


def _route_prompt(prompt: str) -> List[Dict[str, Any]]:
    scored: List[Dict[str, Any]] = []
    for skill, route in SKILL_ROUTES.items():
        hits = _trigger_hits(prompt, route["triggers"])
        if hits:
            scored.append({"skill": skill, "score": len(hits), "hits": hits})
    scored.sort(key=lambda r: (-r["score"], r["skill"]))
    return scored


# ---------------------------------------------------------------------------
# Question understanding (the query-understanding intake stage)
#
# Before any skill runs, the prompt is categorized by *what kind of answer it
# needs* — not by who is asking. A PM's prioritization question, a designer's
# readability question and a developer's bug report all land on the same
# intent taxonomy; the skill_hint then steers fallback routing when no trigger
# fired, and advisory_mode tells as-local-advisor which answer shape to use.
# Deterministic and offline: patterns reuse the same word-start matcher as
# SKILL_ROUTES, so diacritic-folded TR input behaves identically.
# ---------------------------------------------------------------------------

INTENT_RULES: List[Dict[str, Any]] = [
    {"intent": "talent_sonic_production", "skill": "as-talent-sonic-production", "advisory_mode": None,
     "patterns": ["celebrity fit", "vampire effect", "triple bid", "production bid", "ppm checklist",
                  "sonic branding", "radio script", "ünlü seçimi", "yapım teklifi", "radyo spotu", "ses logosu"],
     "means": "audit celebrity vampire risk, normalize triple production bids, lint PPM and check sonic/radio pacing"},
    {"intent": "turkish_copy_verbal_studio", "skill": "as-turkish-copy-verbal-studio", "advisory_mode": None,
     "patterns": ["copywriter", "verbal identity", "turkish copy", "ooh headline", "metin yazarı",
                  "reklam metni", "sözlü kimlik", "açıkhava başlığı", "metin kontrol"],
     "means": "govern brand verbal identity and lint Turkish OOH/TV/social copy for clichés and regulated claims"},
    {"intent": "stakeholder_media_architect", "skill": "as-stakeholder-media-architect", "advisory_mode": None,
     "patterns": ["b2b2c", "stakeholder matrix", "com-b", "retail media", "media plan audit",
                  "perakende medya", "medya planı denetle", "çok paydaşlı", "usta bayi"],
     "means": "validate B2B2C stakeholder matrices, COM-B barriers and cross-media/retail-media reach deduplication"},
    {"intent": "idea_divergence", "skill": "as-idea-divergence-engine", "advisory_mode": None,
     "patterns": ["goldenberg", "bisociation", "divergent ideation", "creative territories", "mode collapse",
                  "yaratıcı fikir üret", "özgün fikir", "klişe kır", "fikir çeşitliliği"],
     "means": "generate orthogonal creative territories using Goldenberg 6/16 templates, bisociation and tail sampling"},
    {"intent": "strategy_concept_comparator", "skill": "as-strategy-concept-comparator", "advisory_mode": None,
     "patterns": ["compare concepts", "compare strategies", "bradley-terry", "pugh matrix", "pairwise tournament",
                  "wwhtbt", "fikir karşılaştır", "strateji karşılaştır", "konsept karşılaştır"],
     "means": "compare 3-6 concepts/strategies via position-swapped pairwise tournament, Bradley-Terry MLE and Pugh Matrix"},
    {"intent": "integrative_synthesizer", "skill": "as-integrative-synthesizer", "advisory_mode": None,
     "patterns": ["synthesize ideas", "synthesize strategies", "integrative thinking", "hidden gem",
                  "hybrid concept", "fikir sentezle", "strateji sentezle", "iki fikri birleştir", "hibrit konsept"],
     "means": "synthesize Parent A + Parent B into a verified Hybrid C via Hidden Gem / Double Down / Decomposition"},
    {"intent": "geo_share_of_model", "skill": "as-geo-share-of-model", "advisory_mode": None,
     "patterns": ["share of model", "geo audit", "aeo", "ai search visibility", "generative engine optimization",
                  "agentic commerce", "yapay zeka arama", "geo stratejisi", "chatgpt görünürlük"],
     "means": "audit multi-engine Share of Model and Princeton KDD 2024 GEO proof blocks"},
    {"intent": "cfo_effectiveness_lab", "skill": "as-cfo-effectiveness-lab", "advisory_mode": None,
     "patterns": ["cfo budget", "60/40", "binet", "esov", "excess share of voice", "going dark",
                  "system1", "cost of dull", "cfo bütçe", "reklam ön testi", "marka bütçesi"],
     "means": "model IPA category Brand:Activation splits, eSOV share growth and System1 pre-testing"},
    {"intent": "turkey_risk_shield", "skill": "as-turkey-risk-shield", "advisory_mode": None,
     "patterns": ["reklam kurulu", "greenwashing", "dark pattern", "bindirim indirim", "linç riski",
                  "linc riski", "sosyal medya krizi", "yeşil aklama", "örtülü reklam", "ceza riski"],
     "means": "audit 1 Aug 2026 Reklam Kurulu fine exposure and Turkish social media cultural backlash risk"},
    {"intent": "agency_pricing_architect", "skill": "as-agency-pricing-architect", "advisory_mode": None,
     "patterns": ["agency pricing", "ai efficiency paradox", "blair enns", "agi margin", "55/25/20",
                  "retainer renegotiation", "tüfe retainer", "fiyat revizyonu", "ajans fiyatlama",
                  "değer bazlı fiyatlama", "retainer yenileme"],
     "means": "architect AMI 55/25/20 AGI margins, Blair Enns 3-option AI-velocity pricing and TÜFE/FX MSAs"},
    {"intent": "award_jury_simulator", "skill": "as-award-jury-simulator", "advisory_mode": None,
     "patterns": ["effie", "felis", "kristal elma", "brandverse", "award case", "award submission",
                  "ödül başvurusu", "ödül dosyası", "vaka filmi", "jüri simülatörü"],
     "means": "score and compliance-lint an Effie, Felis, Kristal Elma or Brandverse award submission"},
    {"intent": "brand_strategy_architect", "skill": "as-brand-strategy-architect", "advisory_mode": None,
     "patterns": ["brand architecture", "brand positioning", "category entry point", "distinctive brand asset",
                  "ehrenberg-bass", "mental availability", "marka stratejisi", "marka konumlandırma",
                  "marka mimarisi", "kategori giriş noktası"],
     "means": "architect evidence-based brand positioning with CEPs, DBAs and Karbonat's 4 pillars"},
    {"intent": "newbiz_chemistry_radar", "skill": "as-newbiz-chemistry-radar", "advisory_mode": None,
     "patterns": ["new business", "cmo outreach", "chemistry meeting", "door opener", "sea of sameness",
                  "yeni iş geliştirme", "cmo toplantısı", "tanışma toplantısı", "kapı açıcı"],
     "means": "prepare a proactive CMO door-opener brief matched to Karbonat's verified Ödül Müzesi"},
    {"intent": "design_asset_studio", "skill": "as-design-asset-studio", "advisory_mode": None,
     "patterns": ["infographic", "poster", "social media graphic", "carousel", "theme palette",
                  "infografik", "afiş", "sosyal medya görseli", "karusel", "tema paleti"],
     "means": "produce pixel-precise HTML/CSS/SVG social visuals, posters, infographics and themes"},
    {"intent": "editorial_showcase", "skill": "as-editorial-showcase", "advisory_mode": None,
     "patterns": ["editorial report", "photo magazine", "brand book", "landing page scaffold",
                 "campaign landing page", "landing page html", "landing page tasarla",
                  "campaign microsite", "dergi raporu", "vaka kitabı", "marka kitabı",
                  "kampanya mikrositesi", "editoryal tasarım"],
     "means": "scaffold magazine-quality editorial case studies or campaign microsite HTML prototypes"},
    {"intent": "ai_visual_director", "skill": "as-ai-visual-director", "advisory_mode": None,
     "patterns": ["ai visual", "visual direction", "image prompt", "video prompt", "storyboard",
                  "character consistency", "ai görsel", "görsel prompt", "storyboard hazırla",
                  "karakter tutarlılığı", "yapay zeka görsel"],
     "means": "vendor-neutral AI visual/video direction, canonical anchoring and pixel QA"},
    {"intent": "pitch_deck_craft", "skill": "as-pitch-deck-craft", "advisory_mode": None,
     "patterns": ["pitch deck", "slide deck", "pptx", "credentials deck", "client proposal",
                  "sunum hazırla", "konkür sunumu", "slayt", "deck hazırla", "sunum tasarımı"],
     "means": "design and visually QA an executive pitch deck or client proposal"},
    {"intent": "brief_deconstruct", "skill": "as-brief-deconstructor", "advisory_mode": None,
     "patterns": ["client brief", "creative brief", "deconstruct brief", "müşteri brief",
                  "brief aç", "briefi çöz", "tüketici içgörüsü", "platform fikri"],
     "means": "deconstruct a client brief into commercial problem, consumer tension, platform idea and scope"},
    {"intent": "cd_review", "skill": "as-creative-director-review", "advisory_mode": None,
     "patterns": ["creative director", "campaign review", "creative review", "logo swap",
                  "kreatif direktör", "kampanya incele", "kampanya değerlendir", "reklam filmi",
                  "prodüksiyon kararı", "rök kontrol", "reklam özdenetim"],
     "means": "score creative routes, pick Full-Shoot/Hybrid-AI/Full-AI tier and run RÖK pre-flight"},
    {"intent": "agency_president", "skill": "as-agency-president", "advisory_mode": None,
     "patterns": ["agency president", "pitch go no-go", "spec pitch", "retainer profitability",
                  "over-servicing", "ajans başkanı", "konkür", "konküre girelim mi",
                  "pitch kararı", "retainer kârlılık", "marka takımı"],
     "means": "evaluate pitch Go/No-Go ROI, retainer burn or Marka Takimi capacity"},
    {"intent": "skill_evolve", "skill": "as-skill-evolve", "advisory_mode": None,
     "patterns": ["skill evolve", "skill-evolve", "skillenvolve", "evolve skill",
                  "adapt skill", "specialize skill", "skilli evrim", "skill evrim",
                  "skilli uyarla", "talebe göre uyarla", "orijinali kalsın", "orjinali kalsın"],
     "means": "adapt a routed skill to the request without mutating canonical SKILL.md"},
    {"intent": "grill_improve", "skill": "as-grill-improve", "advisory_mode": None,
     "patterns": ["grill me", "grill this", "grill my", "sharpen this idea", "improve this idea",
                  "improve my idea", "improve this strategy", "refine this strategy",
                  "dialectic synthesis", "double crux", "rumelt", "fikri geliştir",
                  "fikrimi geliştir", "stratejiyi geliştir", "stratejimi geliştir",
                  "konuyu derinleştir", "sorgula ve geliştir", "fikri sıkıştır",
                  "sıkı sorgula", "fikrimi sorgula"],
     "means": "relentlessly grill an idea/topic/strategy and synthesize an upgraded v2+"},
    {"intent": "competing_hypotheses", "skill": "as-competing-hypotheses", "advisory_mode": None,
     "patterns": ["competing hypotheses", "analysis of competing hypotheses", "ach matrix",
                  "which hypothesis", "which theory is true", "rival theories",
                  "alternative explanations", "rakip hipotez", "alternatif hipotez",
                  "rakip teori", "çürütme matrisi"],
     "means": "rank mutually exclusive explanations by least inconsistent evidence (CIA ACH)"},
    {"intent": "prompt_fix", "skill": "as-prompt-fixer", "advisory_mode": None,
     "patterns": ["prompt düzelt", "promptu düzelt", "prompt fixer", "prompt-fixer",
                  "fix this prompt", "improve this prompt", "rewrite this prompt",
                  "clean up this prompt", "yazımı düzelt", "promptu iyileştir",
                  "dağınık prompt", "prompt hazırla", "prompt yaz"],
     "means": "the input itself is the deliverable problem — messy or scattered text to repair"},
    {"intent": "research", "skill": "as-deep-research", "advisory_mode": None,
     "patterns": ["research", "araştır", "investigate", "deep dive", "sources",
                  "derinlemesine", "literatür", "kanıtlarla", "evidence for"],
     "means": "multi-source investigation ending in a sourced synthesis"},
    {"intent": "factual_lookup", "skill": "as-web-search", "advisory_mode": None,
     "patterns": ["what is the", "what are the", "how much", "which version",
                  "current price", "release date", "nedir", "ne kadar", "sürüm",
                  "fiyat", "güncel", "latest", "kaç para", "destekliyor mu"],
     "means": "one factual answer needing 1-3 sources"},
    {"intent": "hypothesis_check", "skill": "as-local-advisor", "advisory_mode": "hypothesis",
     "patterns": ["doğru mu", "yanlış mıyım", "my guess", "i think", "i believe",
                  "sanırım", "tahminim", "am i right", "right?", "does that fit",
                  "could it be", "olabilir mi", "değil mi", "is it because",
                  "bence ", "what if", "mantıklı mı"],
     "means": "the user brings a half-formed theory — verdict + checks + fix, not a lecture"},
    {"intent": "comparison", "skill": "as-wide-search", "advisory_mode": None,
     "patterns": ["compare", "comparison", " vs ", "versus", "hangisi daha",
                  "karşılaştır", "alternatives", "matrix", "matris", "tablo olarak"],
     "means": "entities x fields matrix where every cell is sourced"},
    {"intent": "audit", "skill": "as-evidence-audit", "advisory_mode": None,
     "patterns": ["audit", "fact-check", "fact check", "denetle", "denetim",
                  "verify sources", "citations", "iddiaları kontrol",
                  "kaynakları kontrol", "check the claims"],
     "means": "verify a draft's claims, numbers and citations against opened sources"},
    {"intent": "data_analysis", "skill": "as-data-analysis", "advisory_mode": None,
     "patterns": ["csv", "tsv", "dataset", "data file", "spreadsheet", "excel",
                  "log file", "kaç satır", "veri seti", "analiz et", "trend in",
                  "verileri", "json file"],
     "means": "numbers from a user-provided data file, every figure traceable"},
    {"intent": "spec", "skill": "as-spec-builder", "advisory_mode": None,
     "patterns": ["spec ", "spec-", "spec:", "a spec", "the spec", "spec this",
                  "specification", "acceptance criteria", "user story",
                  "requirements doc", "write requirements", "kabul kriteri",
                  "gereksinim dokümanı", "gereksinimleri yaz", "spesifikasyon",
                  "istenenleri tarif"],
     "means": "turn a request into testable acceptance criteria and tasks"},
    {"intent": "deliverable", "skill": "as-artifact-studio", "advisory_mode": None,
     "patterns": ["write a report", "need a report", "rapor", "rapor yaz",
                  "rapor hazırla", "rapor istiyorum", "executive summary",
                  "presentation", "sunum", "postmortem", "doküman", "document",
                  "data schema", "şema"],
     "means": "produce a structured document from logged facts"},
    {"intent": "verify_delivery", "skill": "as-delivery-verify", "advisory_mode": None,
     "patterns": ["prove", "verify delivery", "does it work", "is it done",
                  "tested", "before merging", "kanıtla", "teslimi kanıtla",
                  "teslim doğrula", "çalıştığını göster", "test edildi mi"],
     "means": "prove a change works before anyone says done"},
    {"intent": "decision", "skill": "as-decision-review", "advisory_mode": None,
     "patterns": ["choose", "decide", "decision", "adr", "trade-off", "pre-mortem",
                  "options", "option ", "option,", "option.", "which option",
                  "prioritize", "prioritise", "priority call", "kill this",
                  "should we kill", "kill the", "sunset", "hangisini seç",
                  "karar", "kararsız", "tercih etmeli", "seçenek",
                  "önceliklendir", "öncelik ver", "öldürelim mi", "vazgeçelim mi",
                  "sona erdir", "hangisini önce"],
     "means": "options on the table, a commitment to make — score and record"},
    {"intent": "advice", "skill": "as-local-advisor", "advisory_mode": "general",
     "patterns": ["advice", "should i", "what should", "recommend", "opinion",
                  "architecture", "planning", "plan for", "make a plan", "create a plan",
                  "plan out", "action plan", "project plan", "game plan",
                  "help me decide how",
                  "roadmap", "design", "client", "customer", "stakeholder",
                  "negotiation", "objection", "counter-offer", "usability",
                  "accessibility", "readable", "how do i", "how should",
                  "ne yapmalı", "nasıl ", "öner", "tavsiye", "fikrin", "mimari",
                  "değerlendirir misin", "yapayım mı", "öncelik", "karar vermeliyim",
                  "değerlendir", "riskli mi", "müşteri", "paydaş", "tasarım",
                  "kullanıcı deneyimi", "kullanılabilirlik", "erişilebilirlik",
                  "okunabilir mi", "karışık mı"],
     "means": "a senior-colleague answer: recommendation first, then the top risk"},
]

_UNCLEAR = {"intent": "unclear", "skill": "as-local-advisor", "advisory_mode": "general",
            "means": "no intent signal strong enough — answer from the conversation and ask one precise question"}

_TOPIC_STOPWORDS = {
    # EN function words
    "the", "a", "an", "and", "or", "but", "if", "then", "else", "when", "while",
    "for", "to", "of", "in", "on", "at", "by", "with", "from", "as", "is", "are",
    "was", "were", "be", "been", "do", "does", "did", "have", "has", "had",
    "i", "we", "you", "he", "she", "it", "they", "me", "my", "our", "your",
    "this", "that", "these", "those", "what", "which", "who", "whom", "how",
    "why", "where", "should", "would", "could", "can", "will", "shall", "may",
    "might", "must", "not", "no", "yes", "so", "such", "than", "too", "very",
    "just", "also", "into", "about", "over", "under", "again", "once", "here",
    "there", "all", "any", "some", "each", "more", "most", "other", "own",
    # TR function words (folded forms)
    "ve", "ile", "bir", "bu", "su", "o", "için", "icin", "gibi", "kadar",
    "daha", "en", "mi", "mı", "mu", "mü", "ne", "nasıl", "nasil", "neden",
    "hangi", "kim", "nerede", "nereden", "ben", "sen", "biz", "siz", "onlar",
    "yapmalı", "yapmali", "olmalı", "olmali", "edebilir", "miyim", "misin",
    "bana", "bize", "onu", "ona", "şeyi", "seyi", "şey", "sey", "var", "yok",
    "ama", "fakat", "veya", "ya", "da", "de", "ki", "göre", "gore",
}


def _topic_hint(prompt: str, limit: int = 6) -> List[str]:
    """Content words of the folded prompt, first-seen order — the 'topic' the
    question is about, independent of any skill vocabulary."""
    words = re.findall(r"[a-z0-9çğıöşüâîû']+", _fold(prompt))
    seen: List[str] = []
    for w in words:
        if len(w) < 4 or w in _TOPIC_STOPWORDS or w in seen:
            continue
        seen.append(w)
        if len(seen) >= limit:
            break
    return seen


def _understand_prompt(prompt: str) -> Dict[str, Any]:
    """Classify what kind of answer the prompt needs. Returns the winning intent,
    the skill it hints at, the advisory mode for as-local-advisor, a topic hint,
    and — when the vague-term scan fires — the one clarifying question worth
    asking before spending tokens."""
    scored: List[Dict[str, Any]] = []
    for order, rule in enumerate(INTENT_RULES):
        hits = _trigger_hits(prompt, rule["patterns"])
        if hits:
            scored.append({**rule, "score": len(hits), "hits": hits, "_order": order})
    scored.sort(key=lambda r: (-r["score"], r["_order"]))
    winner = scored[0] if scored else dict(_UNCLEAR)
    score = winner.get("score", 0)

    vague = _qc_scan_vague(prompt)
    clarifying = vague[0]["ask"] if vague else None
    needs_clarification = bool(vague) or score == 0

    if score == 0:
        confidence = "LOW"
    elif score >= 2:
        confidence = "HIGH"
    else:
        confidence = "MEDIUM"
    if len(scored) > 1 and scored[1].get("score", 0) == score:
        confidence = "MEDIUM"  # tie at the top: two intents plausible

    skill_hint = winner["skill"]
    if skill_hint not in SKILL_ROUTES:
        skill_hint = "as-local-advisor"

    return {
        "intent": winner["intent"],
        "intent_means": winner["means"],
        "confidence": confidence,
        "skill_hint": skill_hint,
        "advisory_mode": winner.get("advisory_mode"),
        "topic_hint": _topic_hint(prompt),
        "matched_patterns": winner.get("hits", []),
        "needs_clarification": needs_clarification,
        "clarifying_question": clarifying,
        "runner_up": [{"intent": r["intent"], "score": r["score"]}
                      for r in scored[1:3]],
    }


def _brief_for(skill: str) -> Dict[str, Any]:
    route = SKILL_ROUTES.get(skill)
    if not route:
        raise WorkbenchError("UNKNOWN_SKILL", f"no route for skill '{skill}'",
                             {"known": sorted(SKILL_ROUTES)})
    return {
        "skill": skill,
        "wants": route["wants"],
        "wants_tr": route["wants_tr"],
        "core": route["core"],
        "read_in_order": route["read"],
        "fill_template": route["template"],
        "first_command": route["first_command"],
        "stop_rule": route["stop_rule"],
        "also_consider": route["also_consider"],
    }


def _render_brief_text(prompt: Optional[str], briefs: List[Dict[str, Any]],
                       confidences: Dict[str, str]) -> str:
    lines: List[str] = ["# Skill brief — load into context, then follow the read order", ""]
    if prompt:
        lines.append(f"Routed from prompt: \"{prompt}\"")
        lines.append("")
    for i, b in enumerate(briefs, 1):
        conf = confidences.get(b["skill"], "")
        lines.append(f"## {i}) {b['skill']} ({conf})")
        lines.append("")
        lines.append(f"- **Use when**: {b['wants']} / {b['wants_tr']}")
        read = " → ".join(b["read_in_order"])
        lines.append(f"- **Read in order**: {read}")
        lines.append(f"- **Fill template**: {b['fill_template']}")
        lines.append(f"- **First command**: `$WB {b['first_command']}`"
                     if not b["first_command"].startswith("none")
                     else f"- **First command**: {b['first_command']}")
        lines.append(f"- **Stop rule**: {b['stop_rule']}")
        if b["also_consider"]:
            lines.append(f"- **Also consider**: {', '.join(b['also_consider'])}")
        lines.append("")
    lines.append("Follow progressive disclosure: read SKILL.md fully, open references only when")
    lines.append("the step needs them, fill the template only when writing the deliverable.")
    return "\n".join(lines)


def _render_brief_compact(prompt: Optional[str], briefs: List[Dict[str, Any]],
                          confidences: Dict[str, str]) -> str:
    """One line per skill: read order compressed to SKILL.md + counts, first command, stop rule.
    For routing passes where the full brief would cost more tokens than it saves."""
    lines: List[str] = ["# Skill brief (compact)"]
    if prompt:
        lines.append(f'Routed from prompt: "{prompt}"')
    for i, b in enumerate(briefs, 1):
        conf = confidences.get(b["skill"], "")
        refs = [r for r in b["read_in_order"] if r != "SKILL.md"]
        read = f"SKILL.md + {len(refs)} refs" if refs else "SKILL.md"
        first = b["first_command"]
        lines.append(
            f"{i}) {b['skill']} ({conf}): read {read} — first: {first} — stop: {b['stop_rule']}"
        )
    lines.append("Load the full brief (drop --compact) when the work itself begins.")
    return "\n".join(lines)


def _render_brief_core(prompt: Optional[str], briefs: List[Dict[str, Any]],
                       confidences: Dict[str, str]) -> str:
    """The run-from-this-card brief: skill, 3-step core loop, first command, stop rule.
    Zero file reading — for quick asks where the full protocol would cost more
    context than it saves. The core loop is the skill, distilled; escalate to
    full depth when a stop rule fires, a gate fails, or the stakes are high."""
    lines: List[str] = ["# Skill brief (core) — run from this card; read nothing else"]
    if prompt:
        lines.append(f'Routed from prompt: "{prompt}"')
    for i, b in enumerate(briefs, 1):
        conf = confidences.get(b["skill"], "")
        lines.append(f"{i}) {b['skill']} ({conf})")
        lines.append(f"   Core loop: {b['core']}")
        first = b["first_command"]
        if not first.startswith("none"):
            lines.append(f"   First: $WB {first}")
        lines.append(f"   Stop: {b['stop_rule']}")
    lines.append("Escalate to full depth (drop --core) when a stop rule fires, a gate")
    lines.append("fails, or the stakes are high. Do not read SKILL.md for a core ask.")
    return "\n".join(lines)


def _suggest_depth(prompt: str, top: List[Dict[str, Any]],
                   confidences: Dict[str, str]) -> str:
    """Deterministic depth recommendation so the agent spends context only when
    the ask is worth it: a single HIGH-confidence route on a short prompt is a
    quick ask (core); several routed skills need coordination first (compact);
    everything else — long prompts, fallbacks, low confidence — earns full depth."""
    if not top:
        return "full"
    if len(top) == 1 and confidences.get(top[0]["skill"]) == "HIGH" and len(prompt) <= 120:
        return "core"
    if len(top) > 1:
        return "compact"
    return "full"


def cmd_load_skills(args: argparse.Namespace) -> Dict[str, Any]:
    if args.list:
        return {
            "status": "OK",
            "routes": [
                {"skill": s, "wants": r["wants"], "wants_tr": r["wants_tr"],
                 "triggers": r["triggers"], "fallback": r.get("fallback", False)}
                for s, r in sorted(SKILL_ROUTES.items())
            ],
        }

    if args.skill:
        brief = _brief_for(args.skill)
        confidences = {args.skill: "DIRECT"}
        if args.core:
            brief_text = _render_brief_core(None, [brief], confidences)
        elif args.compact:
            brief_text = _render_brief_compact(None, [brief], confidences)
        else:
            brief_text = _render_brief_text(None, [brief], confidences)
        return {"status": "OK", "requested": args.skill, "routed": [brief],
                "confidences": confidences, "brief_text": brief_text,
                "compact": bool(args.compact), "core": bool(args.core),
                "depth": "core" if args.core else ("compact" if args.compact else "full")}

    prompt = (args.prompt or "").strip()
    if not prompt:
        raise WorkbenchError("NO_INPUT", "provide --prompt TEXT or --skill NAME (or --list)")

    if len(prompt) < 8:
        raise WorkbenchError("PROMPT_TOO_SHORT",
                             "the prompt is too short to route reliably (min 8 characters)")

    understanding = _understand_prompt(prompt)

    scored = _route_prompt(prompt)
    top = scored[: max(1, args.max)]
    confidences: Dict[str, str] = {}
    for r in scored:
        confidences[r["skill"]] = "HIGH" if r["score"] >= 2 else "MEDIUM"

    fallback = None
    if top:
        briefs = [_brief_for(r["skill"]) for r in top]
        routed = [{"score": r["score"], "hits": r["hits"], "brief": b}
                  for r, b in zip(top, briefs)]
    else:
        # No trigger matched: let the intent layer pick the fallback — a factual
        # question goes to web-search, a hypothesis to the advisor's hypothesis
        # mode, not always to the generic advisory route.
        hint = understanding["skill_hint"]
        fallback = {
            "skill": hint, "score": 0, "hits": [],
            "reason": (f"no specific trigger matched — intent '{understanding['intent']}' "
                       f"({understanding['confidence']}) points at {hint}; answer from "
                       "the conversation and ask one precise question if context is missing"),
        }
        briefs = [_brief_for(hint)]
        # No trigger matched, so no score is claimed: the fallback entry
        # carries only the brief (routed[0].get("score") is None).
        routed = [{"hits": [], "brief": briefs[0]}]
        confidences = {hint: "LOW"}

    brief_text = (_render_brief_core(prompt, briefs, confidences)
                  if args.core else
                  _render_brief_compact(prompt, briefs, confidences)
                  if args.compact else _render_brief_text(prompt, briefs, confidences))
    intent_bits = [f"intent={understanding['intent']} ({understanding['confidence']})",
                   f"skill_hint={understanding['skill_hint']}"]
    if understanding.get("advisory_mode"):
        intent_bits.append(f"advisory_mode={understanding['advisory_mode']}")
    if understanding["topic_hint"]:
        intent_bits.append("topic=" + ",".join(understanding["topic_hint"]))
    if understanding.get("clarifying_question"):
        intent_bits.append(f"clarify_first={understanding['clarifying_question']}")
    brief_text = "Understanding: " + " | ".join(intent_bits) + "\n\n" + brief_text
    suggested = _suggest_depth(prompt, top, confidences)
    state_dir = Path(args.state_dir)
    mem_dir_arg = getattr(args, "memory_dir", None)
    mem_root = Path(mem_dir_arg).expanduser() if mem_dir_arg else (state_dir / EVOLVE_MEMORY_DIR_NAME)
    overlay_summary: Dict[str, Dict[str, Any]] = {}
    any_matching_overlay = False
    for b in briefs:
        sk = b["skill"]
        rev, matched = _matching_active_deltas(mem_root, sk, prompt=prompt) if mem_root.is_dir() else (0, [])
        if matched:
            any_matching_overlay = True
        overlay_summary[sk] = {
            "active_revision": rev,
            "matching_active_deltas": len(matched),
            "slot_cap": EVOLVE_MAX_ACTIVE_SLOTS,
        }
    evolve_flag = bool(getattr(args, "evolve", False))
    should_evolve = evolve_flag or suggested in {"full", "compact"} or any_matching_overlay
    primary_skill = briefs[0]["skill"] if briefs else "as-local-advisor"
    evolution_hint = None
    if should_evolve and primary_skill != "as-skill-evolve":
        evolution_hint = {
            "recommended": True,
            "reason": (
                "--evolve requested" if evolve_flag
                else ("active overlay deltas matched this prompt" if any_matching_overlay
                      else "full-depth request — specialize the skill ephemerally before executing")
            ),
            "command": f"evolve-adapt --skill {primary_skill} --prompt \"<request>\" --domain <domain> --stakes medium",
            "base_immutable": True,
        }
        brief_text = (
            f"Skill-Evolve (Mode A): run `$WB {evolution_hint['command']}` before executing `{primary_skill}` "
            "(canonical SKILL.md stays untouched).\n\n" + brief_text
        )
    return {
        "status": "OK",
        "prompt": prompt,
        "understanding": understanding,
        "routed": routed,
        "confidences": confidences,
        "fallback": fallback,
        "brief_text": brief_text,
        "compact": bool(args.compact),
        "core": bool(args.core),
        "evolve": evolve_flag,
        "overlays": overlay_summary,
        "evolution_hint": evolution_hint,
        "depth": "core" if args.core else ("compact" if args.compact else "full"),
        "suggested_depth": suggested,
    }


def cmd_prompt_fix(args: argparse.Namespace) -> Dict[str, Any]:
    """The understanding stage as its own command: normalize the raw prompt,
    classify the intent, name the skill/mode it implies, and surface the one
    clarifying question worth asking. The agent does the semantic rewrite —
    this command does the deterministic categorize-and-route half."""
    prompt = (args.prompt or "").strip()
    if not prompt:
        raise WorkbenchError("NO_INPUT", "provide --prompt TEXT")
    normalized = " ".join(prompt.split())
    u = _understand_prompt(normalized)
    return {
        "status": "OK",
        "original": prompt,
        "normalized_prompt": normalized,
        "understanding": u,
        "suggested_skill": u["skill_hint"],
        "suggested_advisory_mode": u.get("advisory_mode"),
        "next_step": (
            f"load the {u['skill_hint']} brief and follow it; if "
            "needs_clarification is true, ask clarifying_question first — "
            "one question, then proceed with stated assumptions"
        ),
    }


# ---------------------------------------------------------------- doctor


def _parse_simple_frontmatter(text: str) -> Dict[str, str]:
    """Extract single-line top-level frontmatter keys from a SKILL.md-style file."""
    fm: Dict[str, str] = {}
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return fm
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if km and not km.group(2).strip().startswith((">", "|")):
            fm[km.group(1)] = km.group(2).strip().strip('"')
    return fm


def cmd_doctor(args: argparse.Namespace) -> Dict[str, Any]:
    state_dir = Path(args.state_dir)
    project_root = Path(args.project_root).expanduser().resolve()
    checks: List[Dict[str, Any]] = []

    def add(cid: str, status: str, detail: str) -> None:
        checks.append({"id": cid, "status": status, "detail": detail})

    py = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    if sys.version_info >= (3, 9):
        add("python", "OK", f"Python {py} (>= 3.9 required)")
    else:
        add("python", "FAIL", f"Python {py} is too old; 3.9+ required")

    try:
        ensure_state_dir(state_dir)
        probe = state_dir / ".doctor_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        add("state-dir", "OK", f"state dir writable: {state_dir}")
    except OSError as exc:
        add("state-dir", "FAIL", f"state dir not writable: {exc}")

    suite_root = Path(__file__).resolve().parent
    vendor_hits = scan_vendor_references(suite_root)
    add("vendor-neutrality", "FAIL" if vendor_hits else "OK",
        f"{len(vendor_hits)} banned reference(s) near this runtime" if vendor_hits else "no banned vendor references")

    # Plugin install (Claude Code / Claude Desktop / Codex plugin): the runtime sits next to
    # .claude-plugin/ or .codex-plugin/ and carries its own skills/ directory. In that mode no
    # per-project install manifest exists by design, so its absence is not a warning.
    plugin_mode = (suite_root / "skills").is_dir() and (
        (suite_root / ".claude-plugin" / "plugin.json").is_file()
        or (suite_root / ".codex-plugin" / "plugin.json").is_file())
    if plugin_mode:
        add("plugin", "OK", f"running from a plugin install: {suite_root}")

    def _safe_is_dir(p: Path) -> bool:
        try:
            return p.is_dir()
        except OSError:
            return False

    home = Path.home()
    host_dirs = {
        "claude": (project_root / ".claude" / "skills", home / ".claude" / "skills"),
        "codex": (project_root / ".agents" / "skills", home / ".agents" / "skills"),
        "zcode": (project_root / ".zcode" / "skills", home / ".zcode" / "skills"),
        "opencode": (project_root / ".opencode" / "skills", home / ".config" / "opencode" / "skills"),
    }
    detected: List[str] = []
    for host, (proj, usr) in host_dirs.items():
        where = "project" if _safe_is_dir(proj) else ("user" if _safe_is_dir(usr) else None)
        if where:
            detected.append(host)
            add(f"host:{host}", "OK", f"skills directory found ({where}: {proj if where == 'project' else usr})")
    cursor_rules = project_root / ".cursor" / "rules"
    cursor_commands = project_root / ".cursor" / "commands"
    if _safe_is_dir(cursor_rules) or _safe_is_dir(cursor_commands):
        detected.append("cursor")
        mdc = cursor_rules / "local-advisor-suite.mdc"
        n_cmd = len(list(cursor_commands.glob("*.md"))) if _safe_is_dir(cursor_commands) else 0
        add("host:cursor", "OK" if mdc.is_file() else "WARN",
            f"rules={'present' if mdc.is_file() else 'missing local-advisor-suite.mdc'}; {n_cmd} command(s)")

    # Rules blocks
    for name, rel in (("CLAUDE.md", project_root / "CLAUDE.md"), ("AGENTS.md", project_root / "AGENTS.md")):
        if rel.exists():
            text = rel.read_text(encoding="utf-8", errors="replace")
            add(f"rules:{name}", "OK" if "local-advisor-suite:start" in text else "WARN",
                "suite block present" if "local-advisor-suite:start" in text else "file exists but no suite block")

    # Skill sanity in every detected directory
    skill_issues: List[str] = []
    installed = 0
    scanned: set = set()
    search_dirs = [project_root / ".claude" / "skills", project_root / ".agents" / "skills",
                   project_root / ".zcode" / "skills", project_root / ".opencode" / "skills",
                   project_root / ".cursor" / "skills", home / ".claude" / "skills",
                   home / ".agents" / "skills", home / ".zcode" / "skills",
                   home / ".config" / "opencode" / "skills"]
    if plugin_mode:
        # Checked last and only when no host install was found, so a project that also ran
        # install.py does not count the same 22 skills twice.
        search_dirs.append(suite_root / "skills")
    for d in search_dirs:
        if not _safe_is_dir(d):
            continue
        if plugin_mode and d == suite_root / "skills" and installed:
            continue
        try:
            skill_mds = sorted(d.glob("*/SKILL.md"))
        except OSError:
            continue
        for skill_md in skill_mds:
            if skill_md in scanned:
                continue
            scanned.add(skill_md)
            try:
                text = skill_md.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if "suite: serhat-local-advisor" not in text and "suite: local-advisor-suite" not in text:
                continue
            installed += 1
            fm = _parse_simple_frontmatter(text)
            if not fm.get("name"):
                skill_issues.append(f"{skill_md.parent.name}: frontmatter has no name")
            if not fm.get("description"):
                skill_issues.append(f"{skill_md.parent.name}: frontmatter has no description")
            elif len(fm["description"]) > 1024:
                skill_issues.append(f"{skill_md.parent.name}: description exceeds 1024 chars (ZCode drops the skill)")
            if len(text) > 100 * 1024:
                skill_issues.append(f"{skill_md.parent.name}: body exceeds 100KB (ZCode truncates)")
            wb = skill_md.parent / "scripts" / "workbench.py"
            if not wb.is_file():
                skill_issues.append(f"{skill_md.parent.name}: scripts/workbench.py missing")
            else:
                m = re.search(r'^VERSION\s*=\s*"([^"]+)"', wb.read_text(encoding="utf-8", errors="replace"), re.M)
                if m and m.group(1) != VERSION:
                    skill_issues.append(f"{skill_md.parent.name}: workbench copy is v{m.group(1)}, runtime is v{VERSION} (run tools/generate_shared.py)")
    add("skills", "FAIL" if skill_issues else ("OK" if installed else "WARN"),
        f"{installed} suite skill(s) checked; {len(skill_issues)} issue(s)"
        + ("" if not skill_issues else ": " + "; ".join(skill_issues[:8])))

    manifest = project_root / ".local-advisor-suite.json"
    if manifest.is_file():
        add("manifest", "OK", "install manifest present")
    elif plugin_mode:
        add("manifest", "OK", "plugin install: no per-project manifest needed")
    else:
        add("manifest", "WARN", "no install manifest in this project (skills may be linked or absent)")

    try:
        import shutil as _shutil
        has_git = bool(_shutil.which("git"))
    except Exception:
        has_git = False
    add("git", "OK" if has_git else "WARN", "git available for snapshots" if has_git else "git not found; verification snapshots lose HEAD info")

    status = "FAIL" if any(c["status"] == "FAIL" for c in checks) else ("WARN" if any(c["status"] == "WARN" for c in checks) else "OK")
    return {
        "status": status,
        "runtime_version": VERSION,
        "project_root": str(project_root),
        "hosts_detected": detected,
        "skills_installed": installed,
        "checks": checks,
        "advice": (
            "Fix every FAIL before relying on this installation. WARN entries are informational."
            if status != "OK" else "Installation healthy across every detected host."
        ),
        "checked_at": utc_now_iso(),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="workbench.py",
        description="Local Advisor & Deep Research Workbench (zero external vendor, host-neutral runtime)",
    )
    parser.add_argument(
        "--state-dir",
        default=DEFAULT_STATE_DIR,
        help="Directory for storing local JSON ledgers and caches (default: .local-workbench)",
    )
    parser.add_argument("--version", action="version", version=f"workbench {VERSION}")
    sub = parser.add_subparsers(dest="subcommand", required=True)

    # advise-intake
    p_intake = sub.add_parser("advise-intake", help="Record an advisory intake brief without scanning files")
    p_intake.add_argument("--question", required=True, help="Core advisory question")
    p_intake.add_argument("--context", default="", help="User-supplied context summary")
    p_intake.add_argument("--constraint", action="append", help="Explicit constraint (repeatable)")
    p_intake.add_argument("--non-goal", action="append", help="Explicit non-goal (repeatable)")
    p_intake.add_argument(
        "--mode",
        choices=["architecture", "tradeoff", "code-review", "planning", "hypothesis", "consult", "general"],
        default="general",
    )
    p_intake.add_argument(
        "--requires-repo-inspection",
        action="store_true",
        help="Set only when user explicitly requested inspecting local repository files",
    )
    p_intake.add_argument(
        "--reversibility",
        choices=["R0", "R1", "R2", "R3"],
        help="Reversibility class of the decision (as-decision-review classes); R2/R3 suggests the consult loop",
    )
    p_intake.set_defaults(func=cmd_advise_intake)

    # advise-check
    p_acheck = sub.add_parser(
        "advise-check",
        help="Lint an advisory draft against answer-standards.md before delivering it",
    )
    p_acheck.add_argument("--draft", required=True, help="Path to the advisory answer markdown file")
    p_acheck.add_argument(
        "--mode",
        choices=ADVISORY_MODES,
        help="Advisory mode; defaults to the mode recorded by advise-intake (or 'general')",
    )
    p_acheck.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as failures (PASS only with zero issues)",
    )
    p_acheck.set_defaults(func=cmd_advise_check)

    # advise-run-check
    p_arun = sub.add_parser(
        "advise-run-check",
        help="Run a whitelisted read-only check command to settle a hypothesis",
    )
    p_arun.add_argument("--command", required=True, help="Command line to run, e.g. \"ls -la .next | head -3\"")
    p_arun.add_argument("--cwd", default=".", help="Working directory for the check (default: current directory)")
    p_arun.add_argument("--timeout", type=int, default=15, help="Timeout in seconds (max 60)")
    p_arun.set_defaults(func=cmd_advise_run_check)

    # decision-score
    p_dec = sub.add_parser("decision-score", help="Score a multi-criteria decision matrix with hard constraints")
    p_dec.add_argument("--spec-file", required=True, help="Path to decision JSON specification")
    p_dec.add_argument("--output", help="Optional path to write scored JSON output")
    p_dec.set_defaults(func=cmd_decision_score)

    # scope-read
    p_read = sub.add_parser("scope-read", help="Safely read a file strictly inside --project-root")
    p_read.add_argument("--project-root", required=True, help="Explicit project root directory")
    p_read.add_argument("--file", required=True, help="Relative path to file inside project root")
    p_read.add_argument("--start-line", type=int, default=1)
    p_read.add_argument("--end-line", type=int, default=200)
    p_read.add_argument(
        "--debug-scope",
        action="store_true",
        help="Also require the file to be one of the debug ledger target files",
    )
    p_read.set_defaults(func=cmd_scope_read)

    # scope-scan
    p_scan = sub.add_parser("scope-scan", help="Safely scan files strictly inside --project-root")
    p_scan.add_argument("--project-root", required=True, help="Explicit project root directory")
    p_scan.add_argument("--subpath", default=".", help="Subdirectory inside project root")
    p_scan.add_argument("--glob", default="*", help="Filename glob filter (e.g. '*.py')")
    p_scan.add_argument("--pattern", help="Optional regex pattern to match inside files")
    p_scan.add_argument("--ignore-case", action="store_true")
    p_scan.add_argument("--max-files", type=int, default=MAX_SCAN_FILES, help=f"Stop after this many files (max {MAX_SCAN_FILES})")
    p_scan.set_defaults(func=cmd_scope_scan)

    # debug-hypothesis
    p_dbg = sub.add_parser("debug-hypothesis", help="Log or update a debugging hypothesis with 2-strike breaker")
    p_dbg.add_argument("--id", help="Hypothesis ID (e.g. H1)")
    p_dbg.add_argument("--symptom", help="Observed bug symptom or traceback summary")
    p_dbg.add_argument("--statement", help="Root cause hypothesis statement")
    p_dbg.add_argument("--prediction", help="Testable prediction if hypothesis is true")
    p_dbg.add_argument("--test-command", help="Minimal command or check used to test hypothesis")
    p_dbg.add_argument(
        "--status",
        choices=["PENDING", "CONFIRMED", "FALSIFIED"],
        help="Hypothesis status; omit to record only the case (--symptom/--target-file/--repro)",
    )
    p_dbg.add_argument("--evidence", help="Observed result from running the test")
    p_dbg.add_argument("--target-file", action="append", help="File the user named as the debugging target (repeatable)")
    p_dbg.add_argument("--repro", help="Command that reproduces the symptom")
    p_dbg.set_defaults(func=cmd_debug_hypothesis)

    # research-init
    p_rinit = sub.add_parser("research-init", help="Initialize a local deep research ledger")
    p_rinit.add_argument("--topic", required=True, help="Primary research question or topic")
    p_rinit.add_argument(
        "--mode",
        choices=["quick-verify", "deep-research", "wide-matrix"],
        default="deep-research",
    )
    p_rinit.add_argument("--max-queries", type=int, default=12, help="Query budget cap")
    p_rinit.add_argument("--sub-question", action="append", help="Decomposed sub-question (repeatable)")
    p_rinit.add_argument("--entity", action="append", help="Target entity for wide matrix research (repeatable)")
    p_rinit.add_argument("--field", action="append", help="Target field for wide matrix research (repeatable)")
    p_rinit.add_argument(
        "--time-sensitive",
        action="store_true",
        help="Recency matters (prices, versions, policies): enables age penalties in research-score",
    )
    p_rinit.set_defaults(func=cmd_research_init)

    # research-log-query
    p_rlog = sub.add_parser("research-log-query", help="Record a search query against the session budget")
    p_rlog.add_argument("--query", required=True, help="Search query string")
    p_rlog.add_argument("--sub-question-id", help="Target sub-question ID (e.g. Q1)")
    p_rlog.add_argument("--tool-used", default="host-native-search", help="Name of host search tool used")
    p_rlog.add_argument("--allow-duplicate", action="store_true")
    p_rlog.set_defaults(func=cmd_research_log_query)

    # research-add-source
    p_rsrc = sub.add_parser("research-add-source", help="Register a fetched primary/secondary source in the ledger")
    p_rsrc.add_argument("--source-id", help="Optional custom ID (e.g. S1)")
    p_rsrc.add_argument("--url", required=True, help="Full source URL or local document URI")
    p_rsrc.add_argument("--title", required=True, help="Source document title")
    p_rsrc.add_argument("--publisher", default="", help="Publisher or organization name")
    p_rsrc.add_argument("--published-date", default="unknown", help="ISO date or year")
    p_rsrc.add_argument(
        "--tier",
        choices=["PRIMARY", "SECONDARY", "TERTIARY"],
        default="PRIMARY",
    )
    p_rsrc.add_argument(
        "--via", default="", choices=[""] + list(RESEARCH_SOURCE_VIA),
        help="How the text was obtained (provenance). Search results are refused; as-deep-research/agent syntheses cannot be PRIMARY.",
    )
    p_rsrc.add_argument("--excerpt", help="Cleaned text excerpt from the fetched source")
    p_rsrc.add_argument("--content-file", help="Path to file containing fetched text")
    p_rsrc.add_argument("--excerpt-limit", type=int, default=16000,
                        help="Max stored excerpt chars (default 16000; 1000-100000)")
    p_rsrc.set_defaults(func=cmd_research_add_source)

    # research-add-claim
    p_rclm = sub.add_parser("research-add-claim", help="Register an evidence-backed claim linked to source IDs")
    p_rclm.add_argument("--claim-id", help="Optional custom claim ID (e.g. C1)")
    p_rclm.add_argument("--sub-question-id", help="Sub-question ID (e.g. Q1)")
    p_rclm.add_argument("--entity", default="", help="Entity name (for wide tables/comparisons)")
    p_rclm.add_argument("--field", default="", help="Attribute/field name (e.g. 'pricing', 'license')")
    p_rclm.add_argument("--statement", required=True, help="Clear factual claim statement")
    p_rclm.add_argument("--value", default="", help="Normalized short value for table cells")
    p_rclm.add_argument("--source-id", action="append", required=True, help="Supporting source ID (repeatable)")
    p_rclm.add_argument("--quote", required=True, help="Verbatim quote from the fetched source")
    p_rclm.add_argument("--confidence", choices=["HIGH", "MEDIUM", "LOW"], default="HIGH")
    p_rclm.add_argument(
        "--status",
        choices=["VERIFIED", "CONTESTED", "PROVISIONAL"],
        default="VERIFIED",
    )
    p_rclm.add_argument(
        "--allow-unverified-quote",
        action="store_true",
        help="Accept a quote not found in the stored excerpt (forces LOW / PROVISIONAL)",
    )
    p_rclm.set_defaults(func=cmd_research_add_claim)

    # research-add-gap
    p_rgap = sub.add_parser("research-add-gap", help="Record an explicit knowledge gap (`n.a.`) when evidence is absent")
    p_rgap.add_argument("--gap-id", help="Optional gap ID (e.g. G1)")
    p_rgap.add_argument("--sub-question-id", help="Sub-question ID")
    p_rgap.add_argument("--entity", default="", help="Entity name")
    p_rgap.add_argument("--field", default="", help="Missing field name")
    p_rgap.add_argument("--description", required=True, help="What could not be verified")
    p_rgap.add_argument("--query-tried", action="append", help="Queries attempted before declaring gap")
    p_rgap.add_argument(
        "--reason",
        choices=["NO_PUBLIC_SOURCE", "PAYWALL", "CONFLICTING_UNRESOLVED", "BUDGET_REACHED"],
        default="NO_PUBLIC_SOURCE",
    )
    p_rgap.set_defaults(func=cmd_research_add_gap)

    # research-status
    p_rstat = sub.add_parser("research-status", help="Inspect ledger completeness, contradictions, and budget")
    p_rstat.set_defaults(func=cmd_research_status)

    # fetch-url
    p_fetch = sub.add_parser("fetch-url", help="Safely fetch and clean a public HTTPS URL with SSRF protection")
    p_fetch.add_argument("--url", required=True, help="Public HTTPS URL to read")
    p_fetch.add_argument("--allow-network", action="store_true", help="Explicit confirmation to allow network call")
    p_fetch.add_argument("--no-cache", action="store_true", help="Bypass local disk cache")
    p_fetch.add_argument("--timeout", type=float, default=15.0)
    p_fetch.add_argument("--max-chars", type=int, default=8000)
    p_fetch.set_defaults(func=cmd_fetch_url)

    # audit-report
    p_audit = sub.add_parser("audit-report", help="Audit research ledger and markdown report citations")
    p_audit.add_argument("--report-file", help="Optional path to Markdown report to lint inline links")
    p_audit.add_argument("--max-age-days", type=int, default=365, help="Freshness window for 'current/latest' claims")
    p_audit.add_argument("--strict", action="store_true", help="Treat warnings (overclaim, staleness) as failures")
    p_audit.set_defaults(func=cmd_audit_report)

    # verify-delivery
    p_ver = sub.add_parser("verify-delivery", help="Run observable verification commands and check artifacts")
    p_ver.add_argument("--artifact", action="append", help="Expected deliverable file path (repeatable)")
    p_ver.add_argument("--command", action="append", help="Verification shell command to execute (repeatable)")
    p_ver.add_argument("--not-run", action="append", help="Explicitly declare checks that were not executed")
    p_ver.add_argument("--check", action="append", help="Levelled check 'L2:<cmd>' | 'L3:<cmd>' | 'L4:<cmd>' (repeatable)")
    p_ver.add_argument("--require", choices=VERIFY_LEVELS, help="Fail unless this level is achieved")
    p_ver.add_argument("--cwd", help="Working directory for commands (default: current)")
    p_ver.add_argument("--timeout", type=int, default=60)
    p_ver.set_defaults(func=cmd_verify_delivery)

    # handoff-pack
    p_hand = sub.add_parser("handoff-pack", help="Compile a structured session handoff document from state ledgers")
    p_hand.add_argument("--title", required=True, help="Session or task title")
    p_hand.add_argument(
        "--session-status",
        choices=["DONE", "PARTIAL", "BLOCKED"],
        required=True,
    )
    p_hand.add_argument("--summary", required=True, help="Concise executive summary of current state")
    p_hand.add_argument("--completed", action="append", help="Completed item (repeatable)")
    p_hand.add_argument("--next-step", action="append", help="Next actionable step (repeatable)")
    p_hand.add_argument("--blocker", action="append", help="Active blocker (repeatable)")
    p_hand.add_argument("--decision", action="append", help="Decision taken this session (repeatable)")
    p_hand.add_argument("--open-question", action="append", help="Open question for the next session (repeatable)")
    p_hand.add_argument("--output", help="Output markdown path")
    p_hand.set_defaults(func=cmd_handoff_pack)

    # ---- v2.1 extensions
    p = sub.add_parser("research-score", help="Score every registered source 0-5 (tier, domain, excerpt, recency)")
    p.add_argument("--time-sensitive", action="store_true", help="Apply recency penalties even if the ledger is not flagged")
    p.set_defaults(func=cmd_research_score)

    p = sub.add_parser("research-gaps", help="Per sub-question coverage: STRONG / WEAK / OPEN / GAP_RECORDED + next actions")
    p.add_argument("--min-sources", type=int, default=2, help="Independent domains required for STRONG")
    p.add_argument("--strict", action="store_true", help="Return FAIL while any sub-question is WEAK or OPEN")
    p.set_defaults(func=cmd_research_gaps)

    p = sub.add_parser("research-resolve", help="Record which claim wins a contradiction and why")
    p.add_argument("--entity", required=True)
    p.add_argument("--field", required=True)
    p.add_argument("--winner-claim", required=True)
    p.add_argument("--reason", required=True)
    p.set_defaults(func=cmd_research_resolve)

    p = sub.add_parser("research-pack", help="Write a Markdown evidence pack (claims + quotes + citations) for synthesis")
    p.add_argument("--output", help="Default: <state-dir>/evidence_pack.md")
    p.set_defaults(func=cmd_research_pack)

    p = sub.add_parser("wide-table", help="Render the entity x field matrix from ledger claims and gaps")
    p.add_argument("--entity", action="append")
    p.add_argument("--field", action="append")
    p.add_argument("--output", help="Markdown output path")
    p.add_argument("--csv", help="CSV output path")
    p.add_argument("--strict", action="store_true", help="FAIL if any cell is unverified, conflicting or missing")
    p.set_defaults(func=cmd_wide_table)

    p = sub.add_parser("adr-new", help="Create a numbered ADR from as-decision-review/templates/adr.md")
    p.add_argument("--title", required=True)
    p.add_argument("--dir", default="docs/adr")
    p.add_argument("--owner")
    p.add_argument("--decision-result", help="JSON written by decision-score --output")
    p.set_defaults(func=cmd_adr_new)

    p = sub.add_parser("adr-check", help="Check an ADR for required sections, R0-R3 class and unfilled placeholders")
    p.add_argument("--file", required=True)
    p.set_defaults(func=cmd_adr_check)

    p = sub.add_parser("debug-report", help="Render the root-cause report or escalation brief from the debug ledger")
    p.add_argument("--fix", help="What was changed (if anything)")
    p.add_argument("--open-risk", help="What was not checked")
    p.add_argument("--needed", help="What the user must provide to unblock")
    p.add_argument("--output", help="Default: <state-dir>/DEBUG_REPORT.md")
    p.set_defaults(func=cmd_debug_report)

    p = sub.add_parser("handoff-check", help="Validate a handoff file before resuming from it")
    p.add_argument("--file", help="Default: <state-dir>/HANDOFF.md")
    p.add_argument("--max-age-hours", type=float, default=72)
    p.set_defaults(func=cmd_handoff_check)

    p = sub.add_parser("artifact-list", help="List as-artifact-studio templates")
    p.set_defaults(func=cmd_artifact_list)

    p = sub.add_parser("artifact-new", help="Instantiate an as-artifact-studio template")
    p.add_argument("--type", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_artifact_new)

    p = sub.add_parser("selfcheck", help="Fail if any file under PATH references a banned research vendor")
    p.add_argument("--path", help="Default: directory containing this script")
    p.set_defaults(func=cmd_selfcheck)

    # ---- v3.0 additions (additive; the v2.1 contract above is unchanged)
    p = sub.add_parser("doctor", help="Check environment and installation health across all supported hosts")
    p.add_argument("--project-root", default=".", help="Project root to inspect (default: current directory)")
    p.set_defaults(func=cmd_doctor)

    p = sub.add_parser("spec-new", help="Start a specification ledger: goal, user stories, non-goals")
    p.add_argument("--goal", required=True, help="The goal in at least 20 characters")
    p.add_argument("--title", help="Optional spec title (defaults to the goal)")
    p.add_argument("--story", action="append", help="User story text (repeatable)")
    p.add_argument("--non-goal", action="append", help="Explicit non-goal (repeatable)")
    p.add_argument("--force", action="store_true", help="Replace an existing spec ledger")
    p.set_defaults(func=cmd_spec_new)

    p = sub.add_parser("spec-criterion", help="Add a Given/When/Then acceptance criterion to a story")
    p.add_argument("--story-id", required=True, help="Story ID (e.g. US1)")
    p.add_argument("--given", required=True, help="Precondition / context")
    p.add_argument("--when", required=True, help="Action or event")
    p.add_argument("--then", required=True, help="Observable outcome")
    p.set_defaults(func=cmd_spec_criterion)

    p = sub.add_parser("spec-task", help="Add a task that must verify at least one criterion")
    p.add_argument("--task", required=True, help="Task description (at least 10 characters)")
    p.add_argument("--verifies", action="append",
                   help="Criterion ID this task verifies (repeatable; at least one required)")
    p.add_argument("--depends-on", action="append", help="Task ID this task depends on (repeatable)")
    p.set_defaults(func=cmd_spec_task)

    p = sub.add_parser("spec-check", help="Validate the spec: criteria coverage, completeness, dependency cycles")
    p.set_defaults(func=cmd_spec_check)

    p = sub.add_parser("review-init", help="Start a code review ledger for a declared target")
    p.add_argument("--title", required=True, help="Review title (at least 5 characters)")
    p.add_argument("--target", required=True, help="What is being reviewed (file, PR, diff range, module)")
    p.add_argument("--focus", action="append", help="Review focus area (repeatable)")
    p.add_argument("--force", action="store_true", help="Replace an existing review ledger")
    p.set_defaults(func=cmd_review_init)

    p = sub.add_parser("review-finding", help="Record a severity-graded finding with a location")
    p.add_argument("--file", required=True, help="File the finding is about")
    p.add_argument("--line", type=int, help="Line number (optional)")
    p.add_argument("--severity", choices=REVIEW_SEVERITIES, default="MAJOR")
    p.add_argument("--category", choices=REVIEW_CATEGORIES, default="correctness")
    p.add_argument("--description", required=True, help="What is wrong (at least 10 characters)")
    p.add_argument("--suggestion", help="Concrete fix or follow-up")
    p.add_argument("--allow-duplicate", action="store_true")
    p.set_defaults(func=cmd_review_finding)

    p = sub.add_parser("review-report", help="Render the review with counts and a deterministic verdict")
    p.add_argument("--output", help="Default: <state-dir>/REVIEW.md")
    p.add_argument("--not-reviewed", help="Declare what was not inspected")
    p.set_defaults(func=cmd_review_report)

    p = sub.add_parser("kb-add", help="Add a sourced (or explicitly assumed) Q&A entry")
    p.add_argument("--question", required=True, help="The question in at least 10 characters")
    p.add_argument("--answer", required=True, help="The answer in at least 20 characters")
    p.add_argument("--source-url", help="URL backing the answer")
    p.add_argument("--source-id", help="Registered research-ledger source ID")
    p.add_argument("--tag", action="append", help="Tag (repeatable, lowercased)")
    p.add_argument("--assumed", action="store_true", help="Record an explicit assumption (LOW confidence)")
    p.add_argument("--force", action="store_true", help="Allow duplicate questions")
    p.set_defaults(func=cmd_kb_add)

    p = sub.add_parser("kb-search", help="Deterministic offline keyword search over knowledge entries")
    p.add_argument("--query", required=True, help="Free-text query")
    p.add_argument("--tag", help="Restrict to this tag")
    p.set_defaults(func=cmd_kb_search)

    p = sub.add_parser("kb-export", help="Render the knowledge base as Markdown")
    p.add_argument("--output", help="Default: <state-dir>/KNOWLEDGE_BASE.md")
    p.set_defaults(func=cmd_kb_export)

    p = sub.add_parser("data-register", help="Register the dataset to analyze (path, size, SHA-256)")
    p.add_argument("--path", required=True, help="Path to the data file (CSV, TSV, JSON, log, ...)")
    p.add_argument("--question", help="The analytical question (kept if omitted on re-register)")
    p.add_argument("--force", action="store_true", help="Allow switching datasets (resets findings and gaps)")
    p.set_defaults(func=cmd_data_register)

    p = sub.add_parser("data-finding", help="Log a finding with the exact command or formula behind it")
    p.add_argument("--statement", required=True, help="What was observed (min 10 characters)")
    p.add_argument("--method", required=True, help="The re-runnable command, query or formula (min 10 characters)")
    p.add_argument("--result", required=True, help="The measured value(s)")
    p.set_defaults(func=cmd_data_finding)

    p = sub.add_parser("data-gap", help="Declare something that could not be computed, and why")
    p.add_argument("--description", required=True, help="What could not be computed (min 15 characters)")
    p.add_argument("--reason", help="Why (NO_DATA, AMBIGUOUS_DEFINITION, OUT_OF_SCOPE, ...)")
    p.set_defaults(func=cmd_data_gap)

    p = sub.add_parser("data-report", help="Render the analysis report from the ledger")
    p.add_argument("--answer", required=True, help="Synthesis answering the registered question (min 20 characters)")
    p.add_argument("--output", help="Default: <state-dir>/ANALYSIS.md")
    p.add_argument("--allow-unverified-numbers", action="store_true",
                   help="Publish numbers not backed by a finding, marked UNVERIFIED")
    p.add_argument("--force", action="store_true", help="Overwrite an existing report file")
    p.set_defaults(func=cmd_data_report)

    p = sub.add_parser("devil-open", help="Open a devil's advocate session: the claim under attack and its honest steelman")
    p.add_argument("--claim", required=True, help="The plan/decision/spec under attack, in one sentence (min 20 chars)")
    p.add_argument("--steelman", required=True, help="The plan's best case, stated honestly (min 30 chars)")
    p.add_argument("--force", action="store_true", help="Replace an existing session (wipes challenges and verdict)")
    p.set_defaults(func=cmd_devil_open)

    p = sub.add_parser("devil-challenge", help="Attack a load-bearing assumption of the plan")
    p.add_argument("--assumption", required=True, help="The assumption being attacked (min 10 chars)")
    p.add_argument("--attack", required=True, help="What specifically breaks, and why (min 20 chars)")
    p.add_argument("--category", choices=DEVIL_CATEGORIES, default="unfounded-assumption")
    p.add_argument("--severity", choices=DEVIL_SEVERITIES, default="SERIOUS")
    p.add_argument("--defeater", required=True,
                   help="The observation or argument that would defeat this attack (min 10 chars)")
    p.set_defaults(func=cmd_devil_challenge)

    p = sub.add_parser("devil-rebuttal", help="Answer an open challenge; a sound rebuttal takes it out of the verdict")
    p.add_argument("--id", required=True, help="Challenge id (e.g. C1)")
    p.add_argument("--rebuttal", required=True, help="The answer to the attack (min 20 chars)")
    p.add_argument("--basis", help="What the rebuttal rests on: evidence, experience, constraint, ...")
    p.set_defaults(func=cmd_devil_rebuttal)

    p = sub.add_parser("devil-verdict", help="Mechanical gate: BLOCK while a FATAL challenge stands; render CHALLENGE.md")
    p.add_argument("--kill-criterion", action="append",
                   help="Observable, pre-committed signal that would falsify the plan (repeatable, min 1)")
    p.add_argument("--output", help="Default: <state-dir>/CHALLENGE.md")
    p.add_argument("--force", action="store_true", help="Overwrite an existing report file")
    p.set_defaults(func=cmd_devil_verdict)

    p = sub.add_parser("devil-plan",
                       help="Archetype attack plan: build/launch/migrate/hire/buy/process/idea/strategy/pricing/pitch/research-claim")
    p.add_argument("--archetype", required=True, choices=sorted(DEVIL_ARCHETYPES),
                   help="The plan's archetype")
    p.set_defaults(func=cmd_devil_plan)

    p = sub.add_parser("devil-bias",
                       help="Evidence-backed cognitive bias audit on the open devil-advocate session")
    p.add_argument("--bias", required=True, choices=DEVIL_BIASES)
    p.add_argument("--evidence", required=True, help="Concrete textual/behavioral evidence in the plan (min 20 chars)")
    p.add_argument("--debias-test", required=True, dest="debias_test",
                   help="Concrete test that confirms or clears this bias (min 15 chars)")
    p.add_argument("--severity", choices=("SERIOUS", "MINOR"), default="SERIOUS")
    p.set_defaults(func=cmd_devil_bias)

    p = sub.add_parser("devil-counter",
                       help="Red-Team Rival Counter-Thesis: how a smart rival or simpler approach beats this plan")
    p.add_argument("--rival-strategy", required=True, dest="rival_strategy",
                   help="The rival move or simpler alternative (min 20 chars)")
    p.add_argument("--advantage", required=True, help="Rival's structural advantage (min 15 chars)")
    p.add_argument("--vulnerability-exposed", required=True, dest="vulnerability_exposed",
                   help="Specific vulnerability exposed in your plan (min 15 chars)")
    p.set_defaults(func=cmd_devil_counter)

    p = sub.add_parser("devil-premortem",
                       help="It is 12 months later and the plan failed — write the story and its causes (before the challenges)")
    p.add_argument("--failure-story", required=True,
                   help="The concrete failure story, past tense (min 40 chars, no hedging)")
    p.add_argument("--cause", action="append",
                   help="A named cause of the failure, specific enough to check (repeatable, min 1)")
    p.set_defaults(func=cmd_devil_premortem)

    p = sub.add_parser("devil-outside",
                       help="The outside view: reference class + base rate; a bad base rate with no adjustment auto-opens a SERIOUS challenge")
    p.add_argument("--reference-class", required=True,
                   help="Who else has tried something like this (min 10 chars)")
    p.add_argument("--base-rate", type=int, required=True,
                   help="Percent of the reference class that succeeds (0-100)")
    p.add_argument("--adjustment", default="none",
                   help="Why this attempt differs from the class; 'none' means the inside view is unargued")
    p.set_defaults(func=cmd_devil_outside)

    p = sub.add_parser("devil-consequence",
                       help="Second-order effects: the L1 -> L2 -> L3 'and then what?' chain for a top risk")
    p.add_argument("--l1", required=True, help="What the plan's effect causes (min 15 chars)")
    p.add_argument("--l2", required=True, help="What that causes (min 15 chars)")
    p.add_argument("--l3", help="What that causes in turn (optional; min 15 chars if present)")
    p.set_defaults(func=cmd_devil_consequence)

    p = sub.add_parser("panel-open",
                       help="Convene the advisory panel: question, context, preset (board/strategy/idea/temporal/hats) or custom seats")
    p.add_argument("--question", required=True, help="The decision, strategy or dilemma before the panel (min 20 chars)")
    p.add_argument("--context", required=True,
                   help="The options on the table, constraints, what is already decided (min 20 chars)")
    p.add_argument("--preset", choices=sorted(PANEL_PRESETS),
                   help="Domain lens preset: board, strategy, idea, temporal, hats")
    p.add_argument("--roles", default=None,
                   help="Comma-separated seats (overrides --preset; default: five-seat board)")
    p.add_argument("--lens", action="append",
                   help="Custom lens description 'role:description' (repeatable)")
    p.add_argument("--force", action="store_true", help="Reconvene (wipes opinions, evidence, cross-examinations)")
    p.set_defaults(func=cmd_panel_open)

    p = sub.add_parser("panel-evidence",
                       help="Table a quoted observation the panel can argue about (TinyFish search/fetch pattern, fetch-url, conversation or local file)")
    p.add_argument("--quote", required=True, help="The observation, verbatim (min 20 chars)")
    p.add_argument("--source-url", help="Where it was seen (required for tinyfish-*/fetch-url evidence)")
    p.add_argument("--via", default="conversation", choices=PANEL_EVIDENCE_VIA,
                   help="How this evidence was gathered")
    p.add_argument("--label", help="Short label to cite it by (default EV1, EV2, ...)")
    p.add_argument("--note", help="Optional caveat or reading note")
    p.set_defaults(func=cmd_panel_evidence)

    p = sub.add_parser("panel-voice",
                       help="One seat's independent opinion — role-mandated fields enforced, duplicate speeches refused")
    p.add_argument("--role", required=True, help="The seat speaking (as convened)")
    p.add_argument("--stance", required=True, choices=PANEL_STANCES)
    p.add_argument("--reasoning", required=True, help="This seat's own argument (min 80 chars)")
    p.add_argument("--condition", help="Required for conditional stance: the observable state support depends on (min 20 chars)")
    p.add_argument("--confidence", type=int, default=60, help="0-100")
    p.add_argument("--path", help="[operator] the first concrete execution step (min 20 chars)")
    p.add_argument("--risk", help="[skeptic] the named risk (min 20 chars)")
    p.add_argument("--trigger", help="[skeptic] the early-warning signal (min 20 chars)")
    p.add_argument("--opportunity", help="[visionary] the concrete upside (min 20 chars)")
    p.add_argument("--impact", help="[customer-advocate] whose life changes and how (min 20 chars)")
    p.add_argument("--number", help="[finance] the numeric anchor, must contain a digit (min 15 chars)")
    p.add_argument("--countermove", help="[competitor] the concrete counter-move a smart rival executes (min 20 chars)")
    p.add_argument("--axiom", help="[first-principles] the fundamental truth/constraint this rests on (min 20 chars)")
    p.add_argument("--horizon-shift", dest="horizon_shift",
                   help="[horizon-30d|1y|5y] what concretely shifts or breaks at this horizon (min 20 chars)")
    p.add_argument("--evidence", help="Comma-separated evidence labels to cite (EV1,EV2); required for skeptic and finance")
    p.add_argument("--force", action="store_true", help="Replace this seat's earlier opinion")
    p.set_defaults(func=cmd_panel_voice)

    p = sub.add_parser("panel-revise",
                       help="Delphi Round-2 position update after cross-examination; preserves Round 1 and tracks shifts")
    p.add_argument("--role", required=True, help="Seat revising its position")
    p.add_argument("--stance", required=True, choices=PANEL_STANCES)
    p.add_argument("--confidence", type=int, required=True, help="Updated 0-100 confidence")
    p.add_argument("--changed-by", required=True, dest="changed_by",
                   help="What peer argument or evidence moved this seat (min 20 chars)")
    p.add_argument("--condition", help="Required if revised stance is conditional (min 20 chars)")
    p.add_argument("--reasoning", help="Optional updated note")
    p.set_defaults(func=cmd_panel_revise)

    p = sub.add_parser("panel-blindspot",
                       help="Log unrepresented stakeholders, shared unexamined assumptions, or missing time horizons")
    p.add_argument("--category", required=True, choices=PANEL_BLINDSPOT_CATEGORIES)
    p.add_argument("--description", required=True, help="The blindspot or shared assumption (min 20 chars)")
    p.add_argument("--impact", required=True, help="How it could distort the decision (min 15 chars)")
    p.set_defaults(func=cmd_panel_blindspot)

    p = sub.add_parser("panel-cross",
                       help="One seat challenges another's opinion; unanswered challenges stay OPEN in the report")
    p.add_argument("--from-role", required=True, dest="from_role", help="The challenging seat")
    p.add_argument("--to-role", required=True, dest="to_role", help="The seat challenged")
    p.add_argument("--challenge", required=True, help="What exactly in the other seat's opinion does not hold (min 20 chars)")
    p.add_argument("--response", help="The challenged seat's answer (min 20 chars; omit to leave it OPEN)")
    p.set_defaults(func=cmd_panel_cross)

    p = sub.add_parser("panel-synth",
                       help="Mechanical synthesis: UNANIMOUS_SUPPORT / SUPPORT_WITH_CONDITIONS / MAJORITY_SUPPORT_WITH_DISSENT / SPLIT_PANEL — manufactured agreement is forbidden")
    p.add_argument("--force", action="store_true", help="Re-render the synthesis of a closed panel")
    p.set_defaults(func=cmd_panel_synth)

    p = sub.add_parser("qc-pin",
                       help="Pin the question contract: the question, the decision it informs, the consumer, the budget")
    p.add_argument("--question", required=True, help="The question to answer (min 15 chars)")
    p.add_argument("--decision", required=True,
                   help="The decision this answer will inform (min 10 chars) — what the answer is FOR")
    p.add_argument("--consumer", help="Who reads the answer, and in what form")
    p.add_argument("--budget", help="Time/token/effort budget for answering")
    p.add_argument("--decided", action="append",
                   help="Already decided — not open for debate (repeatable)")
    p.add_argument("--open", action="append",
                   help="Genuinely open sub-questions (repeatable)")
    p.add_argument("--force", action="store_true", help="Replace an existing contract (wipes assumptions)")
    p.set_defaults(func=cmd_qc_pin)

    p = sub.add_parser("qc-check",
                       help="The gate: is the contract complete enough to answer? READY or NEEDS_INPUT with what to ask")
    p.set_defaults(func=cmd_qc_check)

    p = sub.add_parser("qc-assume",
                       help="Record a stated assumption where the question was ambiguous — stated in the answer's caveat")
    p.add_argument("--assumption", action="append",
                   help="The interpretation chosen (repeatable, min 10 chars each)")
    p.set_defaults(func=cmd_qc_assume)

    p = sub.add_parser("journal-log",
                       help="Log a decision with its falsifiable prediction, confidence and review date")
    p.add_argument("--decision", required=True,
                   help="What was chosen (min 15 chars)")
    p.add_argument("--prediction", required=True,
                   help="The falsifiable prediction reality can grade (min 15 chars)")
    p.add_argument("--confidence", type=int, required=True,
                   help="Confidence the prediction hits: 0-100")
    p.add_argument("--review-by", required=True,
                   help="When to resolve this entry: YYYY-MM-DD")
    p.add_argument("--mind-changer",
                   help="What observation would change your mind before the review date")
    p.add_argument("--context", help="One line of context for the future reader")
    p.set_defaults(func=cmd_journal_log)

    p = sub.add_parser("journal-resolve", help="Resolve an entry against reality: HIT, MISS or PARTIAL, plus the lesson")
    p.add_argument("--id", required=True, help="Journal entry id (e.g. J1)")
    p.add_argument("--outcome", required=True, choices=JOURNAL_OUTCOMES)
    p.add_argument("--lesson", required=True,
                   help="What you would do differently (min 15 chars)")
    p.set_defaults(func=cmd_journal_resolve)

    p = sub.add_parser("journal-report",
                       help="Calibration report: hit rate vs claimed confidence per band, overdue entries")
    p.set_defaults(func=cmd_journal_report)

    p = sub.add_parser("playbook-list", help="List the pre-composed skill chains: decide, investigate, build, launch, debug")
    p.set_defaults(func=cmd_playbook_list)

    p = sub.add_parser("playbook-show", help="Render a playbook: ordered steps, what each skill contributes, the gate before the next step")
    p.add_argument("--name", required=True, choices=sorted(PLAYBOOKS),
                   help="The playbook to render: decide, investigate, build, launch or debug")
    p.set_defaults(func=cmd_playbook_show)

    p = sub.add_parser("load-skills",
                       help="Route a prompt to the skills it needs and emit their loading brief")
    p.add_argument("--prompt", help="The user's request text (TR or EN) to route")
    p.add_argument("--skill", help="Skip routing: load this skill's brief directly")
    p.add_argument("--max", type=int, default=3, help="Max skills to return (default 3)")
    p.add_argument("--list", action="store_true", help="List all routes with their triggers")
    p.add_argument("--compact", action="store_true",
                   help="Emit a one-line-per-skill brief (token-efficient routing pass)")
    p.add_argument("--core", action="store_true",
                   help="Run-from-this-card brief: skill + 3-step core loop + first command "
                        "+ stop rule, zero file reading (quickest path for simple asks)")
    p.add_argument("--evolve", action="store_true",
                   help="Explicitly request skill-evolve guidance (Mode A auto-enables on full depth or active overlays)")
    p.add_argument("--memory-dir", dest="memory_dir",
                   help="Optional override directory for durable evolve_memory overlays")
    p.set_defaults(func=cmd_load_skills)

    # ---- v5.0 additions: as-skill-evolve, as-grill-improve, as-competing-hypotheses
    p = sub.add_parser("evolve-adapt",
                       help="Specialize a routed skill ephemerally to this request without modifying canonical SKILL.md")
    p.add_argument("--skill", required=True, help="Base skill name (e.g. as-get-more-perspective)")
    p.add_argument("--prompt", required=True, help="The user request to adapt the skill for (min 10 chars)")
    p.add_argument("--domain", help="Domain tag (e.g. fintech, b2b-saas, architecture)")
    p.add_argument("--stakes", choices=EVOLVE_STAKES, default="medium")
    p.add_argument("--add-step", action="append", dest="add_step", help="Request-specific step (repeatable)")
    p.add_argument("--add-lens", action="append", dest="add_lens", help="Request-specific perspective/lens (repeatable)")
    p.add_argument("--add-check", action="append", dest="add_check", help="Request-specific check (repeatable)")
    p.add_argument("--add-stop-rule", action="append", dest="add_stop_rule",
                   help="Stricter stop rule (repeatable; never weakens base)")
    p.add_argument("--avoid", action="append", help="Domain pitfall to avoid (repeatable)")
    p.add_argument("--skills-dir", dest="skills_dir", help="Optional explicit canonical skills directory")
    p.add_argument("--memory-dir", dest="memory_dir", help="Optional durable evolve_memory directory")
    p.set_defaults(func=cmd_evolve_adapt)

    p = sub.add_parser("evolve-reflect",
                       help="Record a typed, localized, non-scalar SEPO candidate delta after a run")
    p.add_argument("--skill", required=True)
    p.add_argument("--unit-type", required=True, dest="unit_type", choices=EVOLVE_UNIT_TYPES)
    p.add_argument("--delta", required=True, help="Concrete localized behavioral addition/refinement (min 20 chars)")
    p.add_argument("--fixes-case", required=True, dest="fixes_case",
                   help="Concrete failure case this fixes (min 15 chars)")
    p.add_argument("--must-not-break", required=True, dest="must_not_break",
                   help="Preservation case this must not regress on (min 15 chars)")
    p.add_argument("--evidence-level", dest="evidence_level", choices=EVOLVE_EVIDENCE_LEVELS, default="L2")
    p.add_argument("--when-domain", dest="when_domain", help="Scope delta to this domain tag")
    p.add_argument("--when-trigger", dest="when_trigger", help="Scope delta to prompts containing this phrase")
    p.add_argument("--evolution-id", dest="evolution_id", help="Optional EVn id that surfaced this lesson")
    p.add_argument("--memory-dir", dest="memory_dir")
    p.set_defaults(func=cmd_evolve_reflect)

    p = sub.add_parser("evolve-probe",
                       help="Record held-out & preservation-set gate verification on a CANDIDATE delta")
    p.add_argument("--skill", required=True)
    p.add_argument("--delta-id", required=True, dest="delta_id")
    p.add_argument("--preservation-passed", type=int, required=True, dest="preservation_passed")
    p.add_argument("--preservation-total", type=int, required=True, dest="preservation_total")
    p.add_argument("--regressions", type=int, required=True)
    p.add_argument("--max-regressions", type=int, default=0, dest="max_regressions")
    p.add_argument("--heldout-gain", type=float, required=True, dest="heldout_gain",
                   help="Net gain on held-out probe (must be strictly > 0; ties rejected)")
    p.add_argument("--sycophancy-checked", action="store_true", dest="sycophancy_checked",
                   help="Required for critical/adversarial skills: confirmed refusal/BLOCK gates did not soften")
    p.add_argument("--notes")
    p.add_argument("--memory-dir", dest="memory_dir")
    p.set_defaults(func=cmd_evolve_probe)

    p = sub.add_parser("evolve-promote",
                       help="Promote a validated CANDIDATE delta into the skill overlay (max 5 slots, snapshot-versioned)")
    p.add_argument("--skill", required=True)
    p.add_argument("--delta-id", required=True, dest="delta_id")
    p.add_argument("--replaces", help="Active delta ID to retire when at the 5-slot cap")
    p.add_argument("--human-approved", action="store_true", dest="human_approved",
                   help="Explicit human approval without held-out probe (visibly tagged HELD_OUT_UNVERIFIED)")
    p.add_argument("--note")
    p.add_argument("--memory-dir", dest="memory_dir")
    p.set_defaults(func=cmd_evolve_promote)

    p = sub.add_parser("evolve-rollback",
                       help="Restore exact saved snapshot revision (never regenerated) and report blast radius")
    p.add_argument("--skill", required=True)
    p.add_argument("--to-revision", type=int, dest="to_revision", help="Target revision (default: previous)")
    p.add_argument("--memory-dir", dest="memory_dir")
    p.set_defaults(func=cmd_evolve_rollback)

    p = sub.add_parser("evolve-prune",
                       help="Retire an ACTIVE delta to free a slot while keeping history")
    p.add_argument("--skill", required=True)
    p.add_argument("--delta-id", required=True, dest="delta_id")
    p.add_argument("--reason", required=True, help="Why this delta is retired (min 10 chars)")
    p.add_argument("--memory-dir", dest="memory_dir")
    p.set_defaults(func=cmd_evolve_prune)

    p = sub.add_parser("evolve-status",
                       help="Show overlay revision, slot usage (X/5), deltas and recent request-time evolutions")
    p.add_argument("--skill")
    p.add_argument("--memory-dir", dest="memory_dir")
    p.set_defaults(func=cmd_evolve_status)

    p = sub.add_parser("evolve-verify",
                       help="Verify canonical SKILL.md immutability (pinned SHA-256) and snapshot hashes")
    p.add_argument("--skills-dir", dest="skills_dir")
    p.add_argument("--memory-dir", dest="memory_dir")
    p.set_defaults(func=cmd_evolve_verify)

    p = sub.add_parser("grill-open",
                       help="Start a Socratic grilling & improvement session on an idea, topic or strategy")
    p.add_argument("--kind", required=True, choices=GRILL_KINDS)
    p.add_argument("--thesis", required=True, help="Initial raw thesis (min 20 chars)")
    p.add_argument("--title")
    p.add_argument("--diagnosis", help="[Rumelt] Core obstacle/bottleneck")
    p.add_argument("--guiding-policy", dest="guiding_policy", help="[Rumelt] Overarching approach/guardrail")
    p.add_argument("--action", action="append", help="[Rumelt] Coherent action (repeatable)")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_grill_open)

    p = sub.add_parser("grill-node",
                       help="Add a Design-Tree / 2x2 Assumption-Map node (HIGH impact + LOW certainty = DANGER_ZONE)")
    p.add_argument("--question", required=True, help="Grilling question (min 15 chars)")
    p.add_argument("--impact", choices=GRILL_LEVELS, default="HIGH")
    p.add_argument("--certainty", choices=GRILL_LEVELS, default="LOW")
    p.add_argument("--assumption", help="Hidden assumption under test")
    p.add_argument("--depends-on", action="append", dest="depends_on", help="Prerequisite node ID (repeatable)")
    p.add_argument("--recommended", help="Recommended answer so 'yes' accepts it (min 10 chars)")
    p.set_defaults(func=cmd_grill_node)

    p = sub.add_parser("grill-frontier",
                       help="Compute the active grilling frontier (unblocked unsettled nodes, DANGER_ZONE first)")
    p.set_defaults(func=cmd_grill_frontier)

    p = sub.add_parser("grill-answer",
                       help="Record the settled answer, mechanism or killed status for a frontier node")
    p.add_argument("--id", required=True, help="Node ID (e.g. N1)")
    p.add_argument("--answer", required=True, help="Concrete decision/answer (min 10 chars)")
    p.add_argument("--status", required=True, choices=GRILL_NODE_STATUSES)
    p.add_argument("--mechanism", help="Causal mechanism explaining how this holds (min 15 chars)")
    p.set_defaults(func=cmd_grill_answer)

    p = sub.add_parser("grill-crux",
                       help="Pin the Double Crux hinge belief and its fast falsification test")
    p.add_argument("--belief", required=True, help="The load-bearing hinge belief (min 15 chars)")
    p.add_argument("--if-true", required=True, dest="if_true", help="What happens if true (min 10 chars)")
    p.add_argument("--if-false", required=True, dest="if_false", help="What happens if false (min 10 chars)")
    p.add_argument("--falsification-test", required=True, dest="falsification_test",
                   help="Cheapest real-world test to settle the crux (min 15 chars)")
    p.set_defaults(func=cmd_grill_crux)

    p = sub.add_parser("grill-synthesize",
                       help="Dialectic Synthesis (Thesis -> Antithesis -> Synthesis) into versioned v2+ thesis and GRILL.md")
    p.add_argument("--upgraded-thesis", required=True, dest="upgraded_thesis", help="Hardened v2+ thesis (min 30 chars)")
    p.add_argument("--what-changed", action="append", dest="what_changed", help="Concrete change made (repeatable, min 1)")
    p.add_argument("--flaws-sublated", action="append", dest="flaws_sublated", help="Flaw resolved (repeatable, min 1)")
    p.add_argument("--remaining-risk", action="append", dest="remaining_risk", help="Open risk carried forward (repeatable)")
    p.add_argument("--diagnosis", help="Updated Rumelt Diagnosis")
    p.add_argument("--guiding-policy", dest="guiding_policy", help="Updated Rumelt Guiding Policy")
    p.add_argument("--action", action="append", help="Updated Rumelt Coherent Action (repeatable)")
    p.add_argument("--pivoted", action="store_true", help="Declare an explicit pivot replacing a KILLED core premise")
    p.add_argument("--output", help="Default: <state-dir>/GRILL.md")
    p.set_defaults(func=cmd_grill_synthesize)

    p = sub.add_parser("ach-init",
                       help="Initialize a CIA Analysis of Competing Hypotheses matrix (>=2 mutually exclusive hypotheses)")
    p.add_argument("--question", required=True, help="Diagnostic or strategic question (min 15 chars)")
    p.add_argument("--hypothesis", action="append", required=True, help="Competing hypothesis (repeatable, min 2)")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_ach_init)

    p = sub.add_parser("ach-evidence",
                       help="Register an evidence item with reliability tier (HIGH/MED/LOW)")
    p.add_argument("--description", required=True, help="Evidence observation (min 15 chars)")
    p.add_argument("--reliability", choices=ACH_RELIABILITY, default="MED")
    p.add_argument("--source", help="Source URL, doc, or observation anchor")
    p.set_defaults(func=cmd_ach_evidence)

    p = sub.add_parser("ach-rate",
                       help="Rate an evidence x hypothesis cell (CC/C/N/I/II or ++/+/0/-/--)")
    p.add_argument("--evidence-id", required=True, dest="evidence_id")
    p.add_argument("--hypothesis-id", required=True, dest="hypothesis_id")
    p.add_argument("--rating", required=True, choices=sorted(ACH_RATING_ALIASES.keys()),
                   help="CC (++) strongly consistent, C (+) consistent, N (0) neutral, I (-) inconsistent, II (--) strongly inconsistent")
    p.add_argument("--note")
    p.set_defaults(func=cmd_ach_rate)

    p = sub.add_parser("ach-sensitivity",
                       help="Compute per-evidence diagnosticity and linchpin flip-risk across competing hypotheses")
    p.set_defaults(func=cmd_ach_sensitivity)

    p = sub.add_parser("ach-report",
                       help="Rank competing hypotheses by least inconsistent evidence and render ACH.md")
    p.add_argument("--output", help="Default: <state-dir>/ACH.md")
    p.set_defaults(func=cmd_ach_report)

    # ---- v5.1 Karbonat President & Creative Director additions (Serhat Akkilic edition)
    p = sub.add_parser("brief-open",
                       help="Deconstruct a client brief: separate raw client ask from real commercial business problem")
    p.add_argument("--client", required=True)
    p.add_argument("--brand", required=True)
    p.add_argument("--raw-brief", required=True, dest="raw_brief")
    p.add_argument("--business-problem", required=True, dest="business_problem")
    p.add_argument("--category", choices=BRIEF_CATEGORIES, default="other")
    p.add_argument("--kpi")
    p.add_argument("--budget")
    p.add_argument("--deadline")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_brief_open)

    p = sub.add_parser("brief-tension",
                       help="Pin human truth, brand truth, consumer tension (icgoru) and cross-channel platform idea")
    p.add_argument("--human-truth", required=True, dest="human_truth")
    p.add_argument("--brand-truth", required=True, dest="brand_truth")
    p.add_argument("--consumer-tension", required=True, dest="consumer_tension")
    p.add_argument("--platform-idea", required=True, dest="platform_idea")
    p.add_argument("--smp", help="Optional single-minded proposition")
    p.set_defaults(func=cmd_brief_tension)

    p = sub.add_parser("brief-scope",
                       help="Define Marka Takimi deliverables, channels and explicit out-of-scope boundaries")
    p.add_argument("--deliverable", action="append", required=True)
    p.add_argument("--channel", action="append", required=True, choices=BRIEF_CHANNELS)
    p.add_argument("--out-of-scope", action="append", dest="out_of_scope")
    p.add_argument("--brand-team", dest="brand_team")
    p.add_argument("--retainer-fit", dest="retainer_fit", choices=("in-retainer", "project-fee", "scope-add-on"), default="in-retainer")
    p.set_defaults(func=cmd_brief_scope)

    p = sub.add_parser("brief-check",
                       help="Gate brief readiness (READY_FOR_CREATIVE vs NEEDS_CLIENT_PUSHBACK) and render CREATIVE_BRIEF.md")
    p.add_argument("--output")
    p.set_defaults(func=cmd_brief_check)

    p = sub.add_parser("cd-open", help="Open a Creative Director campaign review session")
    p.add_argument("--campaign", required=True)
    p.add_argument("--platform-idea", required=True, dest="platform_idea")
    p.add_argument("--brand")
    p.add_argument("--production-tier", dest="production_tier", choices=CD_TIERS, default="hybrid-ai")
    p.add_argument("--target-audience", dest="target_audience")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_cd_open)

    p = sub.add_parser("cd-score", help="Score a creative route on 6 CD axes (0-10) + logo-swap test")
    p.add_argument("--route-name", required=True, dest="route_name")
    p.add_argument("--insight-sharpness", type=int, required=True, dest="insight_sharpness")
    p.add_argument("--brand-fit", type=int, required=True, dest="brand_fit")
    p.add_argument("--scroll-stop", type=int, required=True, dest="scroll_stop")
    p.add_argument("--craft-bar", type=int, required=True, dest="craft_bar")
    p.add_argument("--commercial-pull", type=int, required=True, dest="commercial_pull")
    p.add_argument("--channel-stretch", type=int, required=True, dest="channel_stretch")
    p.add_argument("--logo-swap-failed", action="store_true", dest="logo_swap_failed")
    p.add_argument("--note")
    p.set_defaults(func=cmd_cd_score)

    p = sub.add_parser("cd-production",
                       help="Validate Full-Shoot vs Hybrid AI-CGI vs Full-AI production tier fit")
    p.add_argument("--tier", required=True, choices=CD_TIERS)
    p.add_argument("--shoot-cost", type=float, dest="shoot_cost")
    p.add_argument("--proposed-cost", type=float, dest="proposed_cost")
    p.add_argument("--timeline-days", type=int, dest="timeline_days")
    p.add_argument("--brand-safety-risk", dest="brand_safety_risk", choices=CD_RISK_LEVELS, default="MED")
    p.add_argument("--visual-realism-need", dest="visual_realism_need", choices=CD_RISK_LEVELS, default="MED")
    p.add_argument("--product-3d-locked", action="store_true", dest="product_3d_locked")
    p.add_argument("--rationale", required=True)
    p.set_defaults(func=cmd_cd_production)

    p = sub.add_parser("cd-rok-check",
                       help="RÖK (Reklam Ozdenetim Kurulu), Ticaret Bakanligi Madde 23/A & AI IP/likeness compliance pre-flight")
    p.add_argument("--comparative-claim", action="store_true", dest="comparative_claim")
    p.add_argument("--substantiation")
    p.add_argument("--regulated-category", action="store_true", dest="regulated_category")
    p.add_argument("--legal-review-note", dest="legal_review_note")
    p.add_argument("--ip-likeness-clear", action="store_true", dest="ip_likeness_clear")
    p.add_argument("--ai-disclosure-needed", action="store_true", dest="ai_disclosure_needed")
    p.add_argument("--influencer-in-kind", action="store_true", dest="influencer_in_kind")
    p.add_argument("--influencer-disclosure-verified", action="store_true", dest="influencer_disclosure_verified")
    p.add_argument("--ai-virtual-human", action="store_true", dest="ai_virtual_human")
    p.add_argument("--ai-virtual-disclosure-added", action="store_true", dest="ai_virtual_disclosure_added")
    p.set_defaults(func=cmd_cd_rok_check)

    p = sub.add_parser("cd-verdict",
                       help="Mechanical CD gate (GREENLIGHT / REWORK_CRAFT / KILL_CONCEPT / BLOCK_ROK_COMPLIANCE) -> CD_REVIEW.md")
    p.add_argument("--output")
    p.set_defaults(func=cmd_cd_verdict)

    p = sub.add_parser("agency-pitch-gate",
                       help="Deterministic Pitch Go/No-Go ROI & spec-work trap gate")
    p.add_argument("--client", required=True)
    p.add_argument("--annual-fee", type=float, required=True, dest="annual_fee")
    p.add_argument("--pitch-cost", type=float, required=True, dest="pitch_cost")
    p.add_argument("--win-prob", type=int, required=True, dest="win_prob")
    p.add_argument("--invited-agencies", type=int, default=3, dest="invited_agencies")
    p.add_argument("--strategic-value", type=int, default=7, dest="strategic_value")
    p.add_argument("--chemistry", type=int, default=7)
    p.add_argument("--team-load", dest="team_load", choices=TEAM_LOADS, default="MED")
    p.add_argument("--spec-work-fee", type=float, default=0.0, dest="spec_work_fee")
    p.add_argument("--engagement-type", dest="engagement_type", choices=("retainer", "project"), default="retainer")
    p.set_defaults(func=cmd_agency_pitch_gate)

    p = sub.add_parser("agency-retainer-health",
                       help="Retainer profitability, over-servicing burn % and scope-creep audit")
    p.add_argument("--client", required=True)
    p.add_argument("--monthly-fee", type=float, required=True, dest="monthly_fee")
    p.add_argument("--monthly-hours-budget", type=float, required=True, dest="monthly_hours_budget")
    p.add_argument("--actual-hours", type=float, required=True, dest="actual_hours")
    p.add_argument("--scope-creep", action="append", dest="scope_creep")
    p.add_argument("--team-morale", type=int, default=7, dest="team_morale")
    p.add_argument("--renewal-months", type=int, default=6, dest="renewal_months")
    p.set_defaults(func=cmd_agency_retainer_health)

    p = sub.add_parser("agency-team-check",
                       help="Marka Takimi (Brand Team) utilization, discipline ownership and burnout protection")
    p.add_argument("--team-name", required=True, dest="team_name")
    p.add_argument("--brand", action="append", required=True)
    p.add_argument("--utilization-pct", type=int, required=True, dest="utilization_pct")
    p.add_argument("--strategy-owner", dest="strategy_owner")
    p.add_argument("--creative-owner", dest="creative_owner")
    p.add_argument("--account-owner", dest="account_owner")
    p.add_argument("--burnout-signal", dest="burnout_signal")
    p.set_defaults(func=cmd_agency_team_check)

    p = sub.add_parser("agency-brief", help="Render PRESIDENT_DESK.md executive summary")
    p.add_argument("--output")
    p.set_defaults(func=cmd_agency_brief)

    # ---- v5.2 Claude Desktop Creative additions (as-ai-visual-director & as-pitch-deck-craft)
    p = sub.add_parser("vis-route",
                       help="Route visual asset: HTML/CSS code vs generative model, reference-first real people & storyboard pipeline")
    p.add_argument("--asset-type", required=True, dest="asset_type", choices=VISUAL_ASSET_TYPES)
    p.add_argument("--exact-text-needed", action="store_true", dest="exact_text_needed")
    p.add_argument("--real-person", action="store_true", dest="real_person")
    p.add_argument("--recurring-subject", action="store_true", dest="recurring_subject")
    p.set_defaults(func=cmd_vis_route)

    p = sub.add_parser("vis-anchor",
                       help="Register a canonical character, 3D packshot, location or look-grade anchor for multi-shot consistency")
    p.add_argument("--name", required=True)
    p.add_argument("--kind", required=True, choices=VISUAL_ANCHOR_KINDS)
    p.add_argument("--fixed-traits", required=True, dest="fixed_traits")
    p.add_argument("--reference-note", dest="reference_note")
    p.set_defaults(func=cmd_vis_anchor)

    p = sub.add_parser("vis-shot",
                       help="Stage an anchored image or video shot with positive prose direction, pinned frames and voice notes")
    p.add_argument("--scene", required=True)
    p.add_argument("--aspect-ratio", dest="aspect_ratio", choices=VISUAL_ASPECT_RATIOS, default="16:9")
    p.add_argument("--anchors", help="Comma-separated anchor IDs (e.g. A1,A2)")
    p.add_argument("--prompt", required=True)
    p.add_argument("--first-frame", dest="first_frame")
    p.add_argument("--last-frame", dest="last_frame")
    p.add_argument("--voice-direction", dest="voice_direction")
    p.add_argument("--duration-sec", type=int, dest="duration_sec")
    p.set_defaults(func=cmd_vis_shot)

    p = sub.add_parser("vis-verify",
                       help="Discrete visual-accuracy verification loop -> PRODUCTION_BIBLE.md")
    p.add_argument("--shot-id", required=True, dest="shot_id")
    p.add_argument("--text-accurate", action="store_true", dest="text_accurate")
    p.add_argument("--anatomy-clean", action="store_true", dest="anatomy_clean")
    p.add_argument("--brand-packshot-clean", action="store_true", dest="brand_packshot_clean")
    p.add_argument("--continuity-match", action="store_true", dest="continuity_match")
    p.add_argument("--issue", action="append")
    p.add_argument("--output")
    p.set_defaults(func=cmd_vis_verify)

    p = sub.add_parser("deck-init",
                       help="Initialize a Claude Desktop pitch deck or client document plan")
    p.add_argument("--title", required=True)
    p.add_argument("--audience", choices=DECK_AUDIENCES, default="creative-pitch")
    p.add_argument("--format", choices=DECK_FORMATS, default="pptx")
    p.add_argument("--target-slides", type=int, required=True, dest="target_slides")
    p.add_argument("--palette")
    p.add_argument("--typography")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_deck_init)

    p = sub.add_parser("deck-slide",
                       help="Add an assertion-led slide to the blueprint (warns on >65-word wall-of-text)")
    p.add_argument("--number", type=int, required=True)
    p.add_argument("--role", choices=DECK_SLIDE_ROLES, required=True)
    p.add_argument("--headline", required=True)
    p.add_argument("--key-visual", required=True, dest="key_visual")
    p.add_argument("--word-count", type=int, dest="word_count")
    p.add_argument("--notes")
    p.set_defaults(func=cmd_deck_slide)

    p = sub.add_parser("deck-qa",
                       help="Log a visual QA check on a rendered slide (overlap, overflow, contrast, aspect-ratio, placeholder, margins, alignment, style)")
    p.add_argument("--slide-number", type=int, required=True, dest="slide_number")
    p.add_argument("--check", required=True, choices=DECK_QA_CHECKS)
    p.add_argument("--status", required=True, choices=("PASS", "FAIL"))
    p.add_argument("--finding")
    p.set_defaults(func=cmd_deck_qa)

    p = sub.add_parser("deck-check",
                       help="Gate deck readiness: check visual QA resolution, scan optional export for placeholders -> DECK_QA.md")
    p.add_argument("--file", help="Optional extracted markdown/text export to scan for leftover placeholders")
    p.add_argument("--output")
    p.set_defaults(func=cmd_deck_check)

    # ---- v5.3 Design & Editorial Visual Suite (adapted from skillfam/skills-design-visual)
    p = sub.add_parser("asset-theme",
                       help="List or emit CSS variables & font pairings for 11 curated visual themes (Theme Factory + Klein Swiss)")
    p.add_argument("--theme", choices=sorted(CURATED_THEMES))
    p.add_argument("--list", action="store_true")
    p.set_defaults(func=cmd_asset_theme)

    p = sub.add_parser("asset-plan",
                       help="Plan a social graphic, poster or 21x21 infographic at exact pixel dimensions")
    p.add_argument("--title", required=True)
    p.add_argument("--asset-type", required=True, dest="asset_type", choices=ASSET_TYPES)
    p.add_argument("--format", choices=sorted(ASSET_FORMATS), default="instagram-4x5")
    p.add_argument("--theme", choices=sorted(CURATED_THEMES), default="klein-swiss-editorial")
    p.add_argument("--layout", choices=INFOGRAPHIC_LAYOUTS)
    p.add_argument("--style", choices=INFOGRAPHIC_STYLES)
    p.set_defaults(func=cmd_asset_plan)

    p = sub.add_parser("asset-check",
                       help="Audit an HTML/CSS/SVG visual asset for placeholders, external CDN risks and SVG viewBox")
    p.add_argument("--file", required=True)
    p.set_defaults(func=cmd_asset_check)

    p = sub.add_parser("editorial-scaffold",
                       help="Generate a zero-dependency single-file HTML magazine spread or 5-section campaign microsite")
    p.add_argument("--mode", required=True, choices=EDITORIAL_MODES)
    p.add_argument("--brand", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--tagline", required=True)
    p.add_argument("--cta")
    p.add_argument("--theme", choices=sorted(CURATED_THEMES), default="klein-swiss-editorial")
    p.add_argument("--output", required=True)
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_editorial_scaffold)

    p = sub.add_parser("editorial-check",
                       help="Validate an editorial HTML spread or microsite for responsive viewport, inlined CSS, H1 and zero placeholders")
    p.add_argument("--file", required=True)
    p.set_defaults(func=cmd_editorial_check)

    # ---- v5.4 Karbonat Head of Strategy, Award Museum & Proactive New-Biz Suite
    p = sub.add_parser("award-open", help="Initialize an Effie, Felis, Kristal Elma or Brandverse award submission")
    p.add_argument("--campaign", required=True)
    p.add_argument("--brand", required=True)
    p.add_argument("--program", required=True, choices=AWARD_PROGRAMS)
    p.add_argument("--category", required=True)
    p.add_argument("--air-dates", required=True, dest="air_dates")
    p.add_argument("--agency-name", default="Karbonat", dest="agency_name")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_award_open)

    p = sub.add_parser("award-evidence", help="Log sourced baseline, result and confounder-isolation evidence for an award case")
    p.add_argument("--metric", required=True)
    p.add_argument("--baseline")
    p.add_argument("--result", required=True)
    p.add_argument("--source")
    p.add_argument("--confounder")
    p.add_argument("--isolation-method", dest="isolation_method")
    p.add_argument("--vanity-only", action="store_true", dest="vanity_only")
    p.set_defaults(func=cmd_award_evidence)

    p = sub.add_parser("award-score", help="Score an award case against official Effie, Kristal Elma, Felis or Brandverse rubrics")
    p.add_argument("--challenge", type=int)
    p.add_argument("--insight", type=int)
    p.add_argument("--execution", type=int)
    p.add_argument("--results", type=int)
    p.add_argument("--prejury-avg", type=float, dest="prejury_avg")
    p.add_argument("--main-score", type=int, dest="main_score")
    p.add_argument("--positive-vote-pct", type=int, dest="positive_vote_pct")
    p.add_argument("--final-score", type=float, dest="final_score")
    p.add_argument("--strategy", type=int)
    p.add_argument("--creativity", type=int)
    p.add_argument("--reach", type=int)
    p.set_defaults(func=cmd_award_score)

    p = sub.add_parser("award-audit", help="Lint an award draft for disqualification traps (Effie blind leaks, forbidden case video, missing baseline/confounders)")
    p.add_argument("--draft-file", dest="draft_file")
    p.add_argument("--has-case-video", action="store_true", dest="has_case_video")
    p.add_argument("--has-creative-samples", action="store_true", dest="has_creative_samples")
    p.add_argument("--word-limit", type=int, dest="word_limit")
    p.add_argument("--originality-cleared", action="store_true", dest="originality_cleared")
    p.set_defaults(func=cmd_award_audit)

    p = sub.add_parser("award-pack", help="Render AWARD_CASE.md (Effie blind 4-section blueprint or 2-min Felis/Kristal case-film script)")
    p.add_argument("--output")
    p.set_defaults(func=cmd_award_pack)

    p = sub.add_parser("strat-open", help="Initialize a Brand Strategy Architecture (Head of Strategy desk)")
    p.add_argument("--brand", required=True)
    p.add_argument("--category", required=True)
    p.add_argument("--market", default="Turkey")
    p.add_argument("--business-ambition", required=True, dest="business_ambition")
    p.add_argument("--current-perception", required=True, dest="current_perception")
    p.add_argument("--desired-territory", required=True, dest="desired_territory")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_strat_open)

    p = sub.add_parser("strat-cep", help="Map an Ehrenberg-Bass Category Entry Point (CEP) for Mental Availability")
    p.add_argument("--situation", required=True)
    p.add_argument("--cue-type", required=True, dest="cue_type", choices=CEP_CUES)
    p.add_argument("--category-size", required=True, dest="category_size", choices=CD_RISK_LEVELS)
    p.add_argument("--brand-link-pct", type=int, required=True, dest="brand_link_pct")
    p.add_argument("--rival-owner", dest="rival_owner")
    p.add_argument("--priority-tier", required=True, dest="priority_tier", choices=CEP_TIERS)
    p.set_defaults(func=cmd_strat_cep)

    p = sub.add_parser("strat-dba", help="Audit a Distinctive Brand Asset on Jenni Romaniuk's Fame x Uniqueness Grid")
    p.add_argument("--asset", required=True)
    p.add_argument("--asset-type", required=True, dest="asset_type", choices=DBA_TYPES)
    p.add_argument("--fame-pct", type=int, required=True, dest="fame_pct")
    p.add_argument("--uniqueness-pct", type=int, required=True, dest="uniqueness_pct")
    p.add_argument("--proposed-action", dest="proposed_action", choices=DBA_ACTIONS)
    p.set_defaults(func=cmd_strat_dba)

    p = sub.add_parser("strat-architecture", help="Map brand positioning across Karbonat's 4 real service pillars")
    p.add_argument("--pillar-strategy", required=True, dest="pillar_strategy")
    p.add_argument("--pillar-imc", required=True, dest="pillar_imc")
    p.add_argument("--pillar-film", required=True, dest="pillar_film")
    p.add_argument("--pillar-social-ai", required=True, dest="pillar_social_ai")
    p.add_argument("--cultural-tension", required=True, dest="cultural_tension")
    p.add_argument("--positioning-statement", required=True, dest="positioning_statement")
    p.set_defaults(func=cmd_strat_architecture)

    p = sub.add_parser("strat-check", help="Gate brand strategy rigor (CEPs, DBAs, Premature Rebrand Trap, cliché scan) -> BRAND_ARCHITECTURE.md")
    p.add_argument("--output")
    p.set_defaults(func=cmd_strat_check)

    p = sub.add_parser("biz-scan", help="Scan a prospect's category Sea of Sameness & commercial trigger event")
    p.add_argument("--prospect", required=True)
    p.add_argument("--category", required=True)
    p.add_argument("--cmo-name", dest="cmo_name")
    p.add_argument("--rival-cliche", required=True, dest="rival_cliche")
    p.add_argument("--whitespace-angle", required=True, dest="whitespace_angle")
    p.add_argument("--trigger-event", required=True, dest="trigger_event")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_biz_scan)

    p = sub.add_parser("biz-proof-match", help="Match prospect need to verified Karbonat Ödül Müzesi proof points (189 awards)")
    p.add_argument("--need", required=True, choices=NEWBIZ_NEEDS)
    p.add_argument("--category")
    p.set_defaults(func=cmd_biz_proof_match)

    p = sub.add_parser("biz-chemistry", help="Stage a 30-min CMO chemistry meeting with strict Anti-Free-Spec boundary")
    p.add_argument("--meeting-goal", required=True, dest="meeting_goal")
    p.add_argument("--provocation-question", required=True, dest="provocation_question")
    p.add_argument("--marka-takimi-pitch", required=True, dest="marka_takimi_pitch")
    p.add_argument("--no-free-spec-boundary", required=True, dest="no_free_spec_boundary")
    p.add_argument("--includes-free-creative-concepts", action="store_true", dest="includes_free_creative_concepts")
    p.set_defaults(func=cmd_biz_chemistry)

    p = sub.add_parser("biz-door-opener", help="Render 1-page CMO_DOOR_OPENER.md outreach brief")
    p.add_argument("--output")
    p.set_defaults(func=cmd_biz_door_opener)

    # ---- v5.5 CFO Effectiveness Lab, Turkey Risk Shield & Agency Pricing Architect
    p = sub.add_parser("eff-budget", help="Benchmark Brand:Activation split (IPA Effectiveness in Context) & Ehrenberg-Bass Going Dark decay")
    p.add_argument("--brand", required=True)
    p.add_argument("--category", required=True, choices=sorted(IPA_SPLITS))
    p.add_argument("--current-brand-pct", type=int, required=True, dest="current_brand_pct")
    p.add_argument("--going-dark-years", type=int, default=0, dest="going_dark_years")
    p.set_defaults(func=cmd_eff_budget)

    p = sub.add_parser("eff-esov", help="Calculate Excess Share of Voice (eSOV) and projected annual market-share delta")
    p.add_argument("--sov", type=float, required=True)
    p.add_argument("--som", type=float, required=True)
    p.add_argument("--brand-tier", dest="brand_tier", choices=("average", "leader", "challenger"), default="average")
    p.add_argument("--creative-multiplier", type=float, default=1.0, dest="creative_multiplier")
    p.set_defaults(func=cmd_eff_esov)

    p = sub.add_parser("eff-pretest", help="Pre-test a script/storyboard on System1 Star/Right-Brain vs Cost-of-Dull & 3s Brand Fluency")
    p.add_argument("--concept", required=True)
    p.add_argument("--right-brain", action="append", dest="right_brain", choices=RIGHT_BRAIN_FEATURES)
    p.add_argument("--left-brain", action="append", dest="left_brain", choices=LEFT_BRAIN_TRAPS)
    p.add_argument("--early-dba-3s", action="store_true", dest="early_dba_3s")
    p.add_argument("--cep-visible", action="store_true", dest="cep_visible")
    p.set_defaults(func=cmd_eff_pretest)

    p = sub.add_parser("eff-memo", help="Render boardroom CFO_EFFECTIVENESS_MEMO.md")
    p.add_argument("--output")
    p.set_defaults(func=cmd_eff_memo)

    p = sub.add_parser("tr-reklam-audit", help="Audit claims & channel against 1 Aug 2026 Ticaret Bakanligi Reklam Kurulu 6502 fine bands")
    p.add_argument("--campaign", required=True)
    p.add_argument("--channel", required=True, choices=sorted(TR_2026_FINE_BANDS))
    p.add_argument("--copy-text", dest="copy_text", default="")
    p.add_argument("--uses-ai-deepfake", action="store_true", dest="uses_ai_deepfake")
    p.add_argument("--uses-synthetic-model", action="store_true", dest="uses_synthetic_model")
    p.add_argument("--ai-label-present", action="store_true", dest="ai_label_present")
    p.add_argument("--green-claim", action="store_true", dest="green_claim")
    p.add_argument("--lca-proof", action="store_true", dest="lca_proof")
    p.add_argument("--discount-claim", action="store_true", dest="discount_claim")
    p.add_argument("--prior-30d-lowest-verified", action="store_true", dest="prior_30d_lowest_verified")
    p.add_argument("--dark-pattern-flag", action="store_true", dest="dark_pattern_flag")
    p.add_argument("--health-claim", action="store_true", dest="health_claim")
    p.add_argument("--health-ministry-approved", action="store_true", dest="health_ministry_approved")
    p.set_defaults(func=cmd_tr_reklam_audit)

    p = sub.add_parser("tr-linc-scan", help="Scan a campaign for Turkish social media 'Linç' & cultural backlash triggers")
    p.add_argument("--campaign", required=True)
    p.add_argument("--special-day", dest="special_day", choices=TR_SPECIAL_DAYS, default="none")
    p.add_argument("--has-commercial-cta", action="store_true", dest="has_commercial_cta")
    p.add_argument("--global-mismatch-risk", action="store_true", dest="global_mismatch_risk")
    p.add_argument("--obvious-ai-slop", action="store_true", dest="obvious_ai_slop")
    p.add_argument("--shrinkflation-or-price-hike", action="store_true", dest="shrinkflation_or_price_hike")
    p.add_argument("--empathy-value-proof", action="store_true", dest="empathy_value_proof")
    p.add_argument("--defensive-crisis-tone", action="store_true", dest="defensive_crisis_tone")
    p.set_defaults(func=cmd_tr_linc_scan)

    p = sub.add_parser("tr-shield-report", help="Render TURKEY_RISK_SHIELD.md pre-air legal & cultural release sign-off")
    p.add_argument("--output")
    p.set_defaults(func=cmd_tr_shield_report)

    p = sub.add_parser("price-agi", help="Audit Account Agency Gross Income (AGI) against AMI 55/25/20 profitability benchmark")
    p.add_argument("--client", required=True)
    p.add_argument("--gross-revenue", type=float, required=True, dest="gross_revenue")
    p.add_argument("--pass-throughs", type=float, default=0.0, dest="pass_throughs")
    p.add_argument("--delivery-cost", type=float, required=True, dest="delivery_cost")
    p.add_argument("--overhead-cost", type=float, required=True, dest="overhead_cost")
    p.set_defaults(func=cmd_price_agi)

    p = sub.add_parser("price-ai-options", help="Solve the AI Efficiency Paradox with Blair Enns 3-Option Value & AI-Velocity pricing")
    p.add_argument("--client", required=True)
    p.add_argument("--legacy-monthly-fee", type=float, required=True, dest="legacy_monthly_fee")
    p.add_argument("--ai-hours-reduction-pct", type=float, required=True, dest="ai_hours_reduction_pct")
    p.add_argument("--currency", default="TRY")
    p.set_defaults(func=cmd_price_ai_options)

    p = sub.add_parser("price-inflation-msa", help="Generate Turkish high-inflation TÜFE/FX retainer indexation & MSA guardrails")
    p.add_argument("--client", required=True)
    p.add_argument("--base-monthly-fee", type=float, required=True, dest="base_monthly_fee")
    p.add_argument("--annual-tufe-pct", type=float, required=True, dest="annual_tufe_pct")
    p.add_argument("--annual-fx-pct", type=float, default=0.0, dest="annual_fx_pct")
    p.add_argument("--cadence", choices=("semi-annual", "quarterly"), default="semi-annual")
    p.set_defaults(func=cmd_price_inflation_msa)

    p = sub.add_parser("price-renegotiate", help="Emit 30-60d value-anchored PRICING_ARCHITECTURE.md (blocks internal-cost excuses)")
    p.add_argument("--client", required=True)
    p.add_argument("--notice-days", type=int, default=45, dest="notice_days")
    p.add_argument("--delivered-outcomes", required=True, dest="delivered_outcomes")
    p.add_argument("--value-rationale", required=True, dest="value_rationale")
    p.add_argument("--output")
    p.set_defaults(func=cmd_price_renegotiate)

    # ---- v5.6 Global-Leapfrog Divergence, Debiased Comparison, Integrative Synthesis & GEO
    p = sub.add_parser("idea-box", help="Open an anti-mode-collapse morphological box with banned clichés")
    p.add_argument("--brand", required=True)
    p.add_argument("--brief-tension", required=True, dest="brief_tension")
    p.add_argument("--ban-cliche", action="append", dest="ban_cliche")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_idea_box)

    p = sub.add_parser("idea-seed", help="Register a Goldenberg 6/16 + Koestler bisociation territory seed with tail sampling")
    p.add_argument("--headline", required=True)
    p.add_argument("--template", required=True, choices=sorted(GOLDENBERG_TEMPLATES))
    p.add_argument("--sub-version", dest="sub_version")
    p.add_argument("--koestler-matrix", required=True, dest="koestler_matrix")
    p.add_argument("--mechanic", required=True)
    p.add_argument("--porter-tradeoff", required=True, dest="porter_tradeoff")
    p.add_argument("--typicality-prob", type=float, default=0.10, dest="typicality_prob")
    p.add_argument("--synthetic-persona-claim", action="store_true", dest="synthetic_persona_claim")
    p.add_argument("--verbatim-grounded", action="store_true", dest="verbatim_grounded")
    p.set_defaults(func=cmd_idea_seed)

    p = sub.add_parser("idea-novelty", help="Check seeds for Artificial Hivemind overlap & Goldenberg diversity -> IDEA_TERRITORIES.md")
    p.add_argument("--output")
    p.set_defaults(func=cmd_idea_novelty)

    p = sub.add_parser("cmp-open", help="Initialize a debiased strategy/concept pairwise tournament & Pugh comparison")
    p.add_argument("--question", required=True)
    p.add_argument("--datum-id", default="C1", dest="datum_id")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_cmp_open)

    p = sub.add_parser("cmp-add", help="Add a normalized candidate with Porter trade-off, Wardley stage & Martin WWHTBT")
    p.add_argument("--name", required=True)
    p.add_argument("--summary", required=True)
    p.add_argument("--tradeoff", required=True)
    p.add_argument("--wardley-stage", dest="wardley_stage", choices=WARDLEY_STAGES, default="custom")
    p.add_argument("--wwhtbt", required=True)
    p.add_argument("--cheapest-test", required=True, dest="cheapest_test")
    p.set_defaults(func=cmd_cmp_add)

    p = sub.add_parser("cmp-match", help="Record a position-swapped pairwise match ((A,B) and (B,A)) on one orthogonal criterion")
    p.add_argument("--candidate-a", required=True, dest="candidate_a")
    p.add_argument("--candidate-b", required=True, dest="candidate_b")
    p.add_argument("--criterion", required=True, choices=CMP_CRITERIA)
    p.add_argument("--order-ab-winner", required=True, dest="order_ab_winner", choices=("A", "B", "TIE"))
    p.add_argument("--order-ba-winner", required=True, dest="order_ba_winner", choices=("A", "B", "TIE"))
    p.add_argument("--rationale")
    p.set_defaults(func=cmd_cmp_match)

    p = sub.add_parser("cmp-rank", help="Compute Bradley-Terry MLE ranking, Pugh Matrix & Pareto-diverse Parents A/B -> CONCEPT_COMPARISON.md")
    p.add_argument("--output")
    p.set_defaults(func=cmd_cmp_rank)

    p = sub.add_parser("syn-open", help="Initialize an integrative synthesis session (Parent A + Parent B -> Hybrid C)")
    p.add_argument("--parent-a", required=True, dest="parent_a")
    p.add_argument("--parent-b", required=True, dest="parent_b")
    p.add_argument("--core-tension", required=True, dest="core_tension")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_syn_open)

    p = sub.add_parser("syn-draft", help="Draft a candidate Hybrid Concept along Hidden Gem, Double Down or Decomposition")
    p.add_argument("--pathway", required=True, choices=SYN_PATHWAYS)
    p.add_argument("--title", required=True)
    p.add_argument("--gem-from-a", required=True, dest="gem_from_a")
    p.add_argument("--gem-from-b", required=True, dest="gem_from_b")
    p.add_argument("--unifying-mechanism", required=True, dest="unifying_mechanism")
    p.add_argument("--porter-tradeoff", required=True, dest="porter_tradeoff")
    p.set_defaults(func=cmd_syn_draft)

    p = sub.add_parser("syn-verify", help="Anti-Compromise Circuit Breaker: Hybrid C graduates ONLY if it beats BOTH Parent A and Parent B (>50%)")
    p.add_argument("--hybrid-id", required=True, dest="hybrid_id")
    p.add_argument("--win-rate-vs-a", type=float, required=True, dest="win_rate_vs_a")
    p.add_argument("--win-rate-vs-b", type=float, required=True, dest="win_rate_vs_b")
    p.add_argument("--rumelt-consistent", action="store_true", dest="rumelt_consistent")
    p.add_argument("--new-fatal-flaw", action="store_true", dest="new_fatal_flaw")
    p.set_defaults(func=cmd_syn_verify)

    p = sub.add_parser("syn-report", help="Render INTEGRATIVE_SYNTHESIS.md DNA lineage report")
    p.add_argument("--output")
    p.set_defaults(func=cmd_syn_report)

    p = sub.add_parser("geo-audit", help="Record Share-of-Model™ competitive benchmark on ChatGPT, Answer-Engine, Gemini or Claude")
    p.add_argument("--brand", required=True)
    p.add_argument("--category", required=True)
    p.add_argument("--engine", required=True, choices=GEO_ENGINES)
    p.add_argument("--client-som-pct", type=float, required=True, dest="client_som_pct")
    p.add_argument("--leader-name", required=True, dest="leader_name")
    p.add_argument("--leader-som-pct", type=float, required=True, dest="leader_som_pct")
    p.add_argument("--hallucination-detected", action="store_true", dest="hallucination_detected")
    p.add_argument("--dominant-citation-surface", dest="dominant_citation_surface")
    p.set_defaults(func=cmd_geo_audit)

    p = sub.add_parser("geo-proof-check", help="Audit copy/file against Princeton KDD 2024 GEO levers (quotes, stats, citations & keyword-stuffing penalty)")
    p.add_argument("--file")
    p.add_argument("--text")
    p.set_defaults(func=cmd_geo_proof_check)

    p = sub.add_parser("geo-playbook", help="Render GEO_SHARE_OF_MODEL.md C-suite retainer strategy")
    p.add_argument("--output")
    p.set_defaults(func=cmd_geo_playbook)

    # ---- v5.7 Advertising Neuroscience, Local Brand Brain, Revision Triage & Crisis Desk
    p = sub.add_parser("brand-init", help="Create a persistent Local Brand Brain (voice, locked DBAs, banned clichés, verbatims, RÖK notes)")
    p.add_argument("--brand", required=True)
    p.add_argument("--category", required=True)
    p.add_argument("--voice-tone", required=True, dest="voice_tone")
    p.add_argument("--dba", action="append")
    p.add_argument("--ban-cliche", action="append", dest="ban_cliche")
    p.add_argument("--verbatim", action="append")
    p.add_argument("--rok-note", action="append", dest="rok_note")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_brand_init)

    p = sub.add_parser("brand-load", help="Load a saved Local Brand Brain profile or list all stored Karbonat client brains")
    p.add_argument("--brand")
    p.add_argument("--list", action="store_true")
    p.set_defaults(func=cmd_brand_load)

    p = sub.add_parser("brand-log-win", help="Log a campaign win/loss lesson into a client's Local Brand Brain")
    p.add_argument("--brand", required=True)
    p.add_argument("--campaign", required=True)
    p.add_argument("--outcome", required=True, choices=("WIN", "LOSS", "MIXED"))
    p.add_argument("--lesson", required=True)
    p.add_argument("--metric")
    p.set_defaults(func=cmd_brand_log_win)

    p = sub.add_parser("brief-feedback-triage", help="Neuro-informed client revision triage: Valid Fix vs Cognitive-Bias Pushback vs Scope Creep -> FEEDBACK_TRIAGE.md")
    p.add_argument("--client", required=True)
    p.add_argument("--feedback", action="append", required=True)
    p.add_argument("--output")
    p.set_defaults(func=cmd_brief_feedback_triage)

    p = sub.add_parser("eff-neuro-audit", help="Peer-reviewed neuro-advertising audit (2.5s/1.5s active attention, FC5 Conceptual Closure, Dual Coding & anti-pseudoscience gate)")
    p.add_argument("--concept", required=True)
    p.add_argument("--active-attention-sec", type=float, required=True, dest="active_attention_sec")
    p.add_argument("--strong-dba-early", action="store_true", dest="strong_dba_early")
    p.add_argument("--branding-timing", dest="branding_timing", choices=("peak-integrated", "early-continuous", "post-resolution-endcard"), default="peak-integrated")
    p.add_argument("--visual-clutter", dest="visual_clutter", choices=("LOW", "MED", "HIGH"), default="LOW")
    p.add_argument("--sonic-cue-present", action="store_true", dest="sonic_cue_present")
    p.add_argument("--pitch-claims", dest="pitch_claims")
    p.set_defaults(func=cmd_eff_neuro_audit)

    p = sub.add_parser("tr-crisis-playbook", help="Active social-media crisis de-escalation desk (Brady +20% moral-contagion filter, Affect Labeling & 3-channel response -> CRISIS_PLAYBOOK.md)")
    p.add_argument("--brand", required=True)
    p.add_argument("--incident", required=True)
    p.add_argument("--severity", choices=("S1", "S2", "S3", "S4"), default="S3")
    p.add_argument("--draft-reply", dest="draft_reply")
    p.add_argument("--acknowledges-emotion", action="store_true", dest="acknowledges_emotion")
    p.add_argument("--concrete-remediation", dest="concrete_remediation")
    p.add_argument("--output")
    p.set_defaults(func=cmd_tr_crisis_playbook)

    # ---- v5.8 Full-Agency OS: COO Ops, QBR Shield, AI Contracts, Talent/Prod/Sonic, Copywriter & B2B2C/Media
    p = sub.add_parser("agency-ops-hhi", help="COO Marka Takimi Ops: HHI concentration (>20% alert), top-1 loss stress, SPI utilization/EBITDA & revision creep")
    p.add_argument("--client-rev", action="append", required=True, dest="client_rev")
    p.add_argument("--monthly-fixed-cost", type=float, dest="monthly_fixed_cost")
    p.add_argument("--utilization-pct", type=float, dest="utilization_pct")
    p.add_argument("--ebitda-pct", type=float, dest="ebitda_pct")
    p.add_argument("--revision-rounds", type=int, dest="revision_rounds")
    p.add_argument("--weekend-overtime-weeks", type=int, default=0, dest="weekend_overtime_weeks")
    p.add_argument("--output")
    p.set_defaults(func=cmd_agency_ops_hhi)

    p = sub.add_parser("agency-qbr-shield", help="Account Health & CMO Transition QBR Shield (>=3 contacts & >=5 value proofs)")
    p.add_argument("--client", required=True)
    p.add_argument("--senior-contacts", type=int, required=True, dest="senior_contacts")
    p.add_argument("--cmo-tenure-months", type=int, required=True, dest="cmo_tenure_months")
    p.add_argument("--value-proof", action="append", dest="value_proof")
    p.add_argument("--output")
    p.set_defaults(func=cmd_agency_qbr_shield)

    p = sub.add_parser("agency-ai-contract-lint", help="EU AI Act Art. 50 & MSA AI Rights / Indemnity Contract Linter")
    p.add_argument("--file", required=True)
    p.set_defaults(func=cmd_agency_ai_contract_lint)

    p = sub.add_parser("price-procurement-room", help="Procurement Give-Get Negotiation Room (blocks unilateral discounts & margin floor breaches)")
    p.add_argument("--proposed-fee", type=float, required=True, dest="proposed_fee")
    p.add_argument("--requested-discount-pct", type=float, required=True, dest="requested_discount_pct")
    p.add_argument("--delivery-cost", type=float, required=True, dest="delivery_cost")
    p.add_argument("--floor-margin-pct", type=float, default=20.0, dest="floor_margin_pct")
    p.add_argument("--get-concession", action="append", dest="get_concession")
    p.set_defaults(func=cmd_price_procurement_room)

    p = sub.add_parser("strat-semiotics-codes", help="Map Residual / Dominant / Emergent category visual & cultural semiotic codes")
    p.add_argument("--category", required=True)
    p.add_argument("--residual", action="append")
    p.add_argument("--dominant", action="append", required=True)
    p.add_argument("--emergent", action="append", required=True)
    p.add_argument("--output")
    p.set_defaults(func=cmd_strat_semiotics_codes)

    p = sub.add_parser("talent-vampire-check", help="Celebrity Congruence & Vampire-Effect Gate (Scientific Reports Feb 2026; JAMS 46-study meta)")
    p.add_argument("--talent", required=True)
    p.add_argument("--brand", required=True)
    p.add_argument("--brand-congruence", type=int, required=True, dest="brand_congruence")
    p.add_argument("--other-brand-deals-12m", type=int, default=0, dest="other_brand_deals_12m")
    p.add_argument("--scandal-risk", type=int, default=2, dest="scandal_risk")
    p.add_argument("--idea-survives-without-celebrity", action="store_true", dest="idea_survives_without_celebrity")
    p.set_defaults(func=cmd_talent_vampire_check)

    p = sub.add_parser("prod-triple-bid", help="Normalize 2-3 production-house JSON bids & flag >=20% outliers or missing rights")
    p.add_argument("--bid-file", action="append", required=True, dest="bid_file")
    p.set_defaults(func=cmd_prod_triple_bid)

    p = sub.add_parser("prod-ppm-lint", help="Pre-Production Meeting (PPM) mandatory creative, rights & AI consent linter")
    p.add_argument("--cast-options-locked", action="store_true", dest="cast_options_locked")
    p.add_argument("--usage-rights-locked", action="store_true", dest="usage_rights_locked")
    p.add_argument("--beauty-shot-locked", action="store_true", dest="beauty_shot_locked")
    p.add_argument("--audio-plan-locked", action="store_true", dest="audio_plan_locked")
    p.add_argument("--ai-consent-cleared", action="store_true", dest="ai_consent_cleared")
    p.set_defaults(func=cmd_prod_ppm_lint)

    p = sub.add_parser("sonic-audio-audit", help="Audio, Radio & Sonic Asset Gate (Turkish 30s 60-75w pacing, 10s brand mention & SoundOut 9x sonic logo)")
    p.add_argument("--brand", required=True)
    p.add_argument("--duration-sec", type=int, default=30, dest="duration_sec")
    p.add_argument("--script", required=True)
    p.add_argument("--sonic-hook-first-5s", action="store_true", dest="sonic_hook_first_5s")
    p.add_argument("--brand-name-in-sonic-logo", action="store_true", dest="brand_name_in_sonic_logo")
    p.set_defaults(func=cmd_sonic_audio_audit)

    p = sub.add_parser("copy-verbal-init", help="Create persistent brand verbal-identity.json (addressing sen/siz, tone, banned clichés, regulated category)")
    p.add_argument("--brand", required=True)
    p.add_argument("--addressing", choices=("sen", "siz"), default="sen")
    p.add_argument("--tone", required=True)
    p.add_argument("--ban-cliche", action="append", dest="ban_cliche")
    p.add_argument("--regulated-category", dest="regulated_category", default="none")
    p.set_defaults(func=cmd_copy_verbal_init)

    p = sub.add_parser("copy-lint", help="Lint Turkish OOH (<=7w), TV/Reels/social copy for >15% cliché noise & prohibited regulated claims")
    p.add_argument("--brand")
    p.add_argument("--format", choices=("ooh", "tv-reels", "social", "radio"), default="social")
    p.add_argument("--copy-text", required=True, dest="copy_text")
    p.set_defaults(func=cmd_copy_lint)

    p = sub.add_parser("b2b2c-matrix-check", help="Validate B2B2C multi-stakeholder message matrix & COM-B behavior-barrier match")
    p.add_argument("--brand", required=True)
    p.add_argument("--brand-promise", required=True, dest="brand_promise")
    p.add_argument("--behavior-barrier", required=True, dest="behavior_barrier", choices=("capability", "opportunity", "motivation"))
    p.add_argument("--proposed-tactic", required=True, dest="proposed_tactic", choices=("awareness-film-only", "integrated-channel-enablement", "price-trial-incentive"))
    p.add_argument("--stakeholder", action="append", required=True)
    p.add_argument("--output")
    p.set_defaults(func=cmd_b2b2c_matrix_check)

    p = sub.add_parser("media-attention-referee", help="Audit media plans for >100% reach deduplication errors, narrow-targeting frequency waste & retail-media DBA coherence")
    p.add_argument("--channel-reach", action="append", required=True, dest="channel_reach")
    p.add_argument("--claimed-total-reach-pct", type=float, dest="claimed_total_reach_pct")
    p.add_argument("--performance-share-pct", type=float, default=40.0, dest="performance_share_pct")
    p.add_argument("--avg-frequency", type=float, default=3.5, dest="avg_frequency")
    p.add_argument("--retail-media-dba-match-score", type=int, default=8, dest="retail_media_dba_match_score")
    p.set_defaults(func=cmd_media_attention_referee)

    p = sub.add_parser("prompt-fix",
                       help="Understand a raw prompt: normalize it, classify the intent, "
                            "name the skill/advisory mode it implies, surface the one "
                            "clarifying question worth asking")
    p.add_argument("--prompt", required=True, help="The raw user message (TR or EN, messy ok)")
    p.set_defaults(func=cmd_prompt_fix)

    p = sub.add_parser("havas-meaningful-audit", help="Deep Meaningful Brands equity audit with greenwashing/purpose-washing cap")
    p.add_argument("--brand", required=True)
    p.add_argument("--functional", type=float, default=7.0)
    p.add_argument("--personal", type=float, default=7.0)
    p.add_argument("--collective", type=float, default=6.0)
    p.add_argument("--adaptability", type=float, default=7.0)
    p.add_argument("--claim-text", default="", dest="claim_text")
    p.add_argument("--proof-count", type=int, default=2, dest="proof_count")
    p.set_defaults(func=cmd_havas_meaningful_audit)

    p = sub.add_parser("havas-village-pnl", help="Check Havas Village One-P&L integration, silo conflicts & Converged.AI coverage")
    p.add_argument("--account", required=True)
    p.add_argument("--discipline", action="append")
    p.add_argument("--converged-pillar", action="append", dest="converged_pillar")
    p.add_argument("--separate-pnl-targets", action="store_true", dest="separate_pnl_targets")
    p.set_defaults(func=cmd_havas_village_pnl)

    p = sub.add_parser("eu-us-ad-audit", help="Cross-border compliance risk engine: EU AI Act Art. 50, US FTC/BIPA, UK ASA, GDPR/CCPA & TR 6502")
    p.add_argument("--campaign", required=True)
    p.add_argument("--markets", default="EU,US,UK,TR")
    p.add_argument("--copy-text", default="", dest="copy_text")
    p.add_argument("--annual-turnover-eur", type=float, default=0.0, dest="annual_turnover_eur")
    p.add_argument("--uses-ai", action="store_true", dest="uses_ai")
    p.add_argument("--ai-disclosed", action="store_true", dest="ai_disclosed")
    p.add_argument("--human-reviewed", action="store_true", dest="human_reviewed")
    p.add_argument("--uses-voice-or-face-clone", action="store_true", dest="uses_voice_or_face_clone")
    p.add_argument("--uses-client-data-for-training", action="store_true", dest="uses_client_data_for_training")
    p.add_argument("--consent-verified", action="store_true", dest="consent_verified")
    p.set_defaults(func=cmd_eu_us_ad_audit)

    p = sub.add_parser("cx-hub-margin-check", help="Deep HAVAS CX Global Delivery P&L simulator: FX stress tests, break-even utilization & onshore savings")
    p.add_argument("--client", required=True)
    p.add_argument("--region", choices=["EU", "US", "UK", "GLOBAL"], default="EU")
    p.add_argument("--team-size", type=int, default=10, dest="team_size")
    p.add_argument("--bill-rate-eur", type=float, required=True, dest="bill_rate_eur")
    p.add_argument("--delivery-cost-eur", type=float, required=True, dest="delivery_cost_eur")
    p.add_argument("--onshore-rate-eur", type=float, default=0.0, dest="onshore_rate_eur")
    p.add_argument("--annual-billable-hours-per-fte", type=int, default=1600, dest="annual_billable_hours_per_fte")
    p.add_argument("--overlap-hours", type=float, default=5.0, dest="overlap_hours")
    p.add_argument("--utilization-pct", type=float, default=76.0, dest="utilization_pct")
    p.set_defaults(func=cmd_cx_hub_margin_check)

    p = sub.add_parser("prosumer-shift-scan", help="Measure Prosumer (top 15-20%) vs mainstream cultural tension lead across EU/US/TR")
    p.add_argument("--trend", required=True)
    p.add_argument("--markets", default="EU,US,TR")
    p.add_argument("--prosumer-score", type=float, required=True, dest="prosumer_score")
    p.add_argument("--mainstream-score", type=float, required=True, dest="mainstream_score")
    p.set_defaults(func=cmd_prosumer_shift_scan)

    p = sub.add_parser("thought-post-lint", help="Executive editorial audit: rigor, 210-char hook, engagement-bait, AI-slop & GEO JSON-LD")
    p.add_argument("--text", required=True)
    p.add_argument("--topic", default="")
    p.set_defaults(func=cmd_thought_post_lint)

    p = sub.add_parser("newsletter-repurpose", help="Repurpose 1 essay/thesis into LinkedIn + Newsletter A/B + GEO JSON-LD + Social thread")
    p.add_argument("--topic", required=True)
    p.add_argument("--thesis", required=True)
    p.add_argument("--audience", default="CMOs, founders & agency leaders")
    p.add_argument("--proof", default="")
    p.set_defaults(func=cmd_newsletter_repurpose)

    p = sub.add_parser("wayfind",
                       help="Interactive Wayfinder: route lost or unsure users to the right "
                            "Karbonat scenario, playbook, ordered skill chain & starter prompt")
    p.add_argument("--query", default="", help="Free-text situation or question (TR or EN)")
    p.add_argument("--scenario", choices=["start", "pitch", "strategy", "creative", "production", "shield"],
                   default="", help="Jump directly to one of 6 Karbonat agency scenarios")
    p.add_argument("--list", action="store_true", help="List all 6 Wayfinder scenarios")
    p.set_defaults(func=cmd_wayfind)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = args.func(args)
        sys.stdout.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        # OK/PASS exit 0. WARN (doctor's informational findings) also exits 0:
        # only FAIL conditions and structured errors are nonzero.
        return 0 if result.get("status") in {"OK", "PASS", "WARN"} else 2
    except WorkbenchError as exc:
        err_payload = {
            "status": "ERROR",
            "error_code": exc.code,
            "message": exc.message,
            "details": exc.details,
        }
        sys.stderr.write(json.dumps(err_payload, indent=2, ensure_ascii=False) + "\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
