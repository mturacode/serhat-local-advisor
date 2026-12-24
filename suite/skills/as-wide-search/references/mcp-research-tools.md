# MCP Research Tools Reference

Some hosts expose research tools through MCP servers the user has already connected (Claude Cowork, Claude Code, Cursor, Codex). Using them is allowed: they are tools this environment already permits. The suite never installs, configures or calls one on its own, and the runtime (`workbench.py`) stays offline. This page says how to use them without weakening the evidence rules.

## Tool map (names as seen in a TinyFish + Firecrawl setup; check what your host actually lists)

| Job | Tool | `--via` value | Counts as a page? |
|---|---|---|---|
| Find candidate URLs | TinyFish `search`, Firecrawl `firecrawl_search`, host `WebSearch` | `tinyfish-search`, `firecrawl-search`, `host-search` | No. A result is a pointer. `research-add-source` refuses these values. |
| Read one page | TinyFish `fetch_content`, Firecrawl `firecrawl_scrape` (`formats: ["markdown"]`), host `WebFetch` | `tinyfish-fetch`, `firecrawl-scrape`, `host-fetch` | Yes. Register the returned text. |
| Ask one page a question | Firecrawl `firecrawl_scrape` with `formats: ["query"]` | `firecrawl-scrape` | Only the quoted part. `mode: "directQuote"` returns quotable sentences; `freeform` returns a model-written answer, which is a lead until its sentence is found on the page. |
| Multi-source synthesis | TinyFish `run_deep_research_async` + `get_deep_research`, Firecrawl `firecrawl_agent` | `tinyfish-as-deep-research`, `firecrawl-agent` | No. A synthesis is a lead. It cannot be registered as `PRIMARY`; open the pages it cites and register those. |

## Rules

1. **Search, then fetch, then register.** Log the query with `research-log-query --tool-used <tool>`. Register only fetched text, with `--via`.
2. **A as-deep-research report is a lead generator.** Read its citation list, open the pages behind every claim you will use, and register each page. A claim the report makes but no opened page supports stays out of the deliverable or is marked UNVERIFIED. A report claim that rests on a forum or Q&A answer needs a primary doc before it counts.
3. **Model-written answers are not quotes.** The `--quote` of `research-add-claim` must be copied from the page text. If a tool returned only a summary, fetch the page (or use `directQuote`) and copy the sentence.
4. **Spend is the user's.** Deep-research runs and agent calls are billed per run (observed: about 2 USD per TinyFish as-deep-research run; about 5 credits per Firecrawl scrape; about 2 credits per Firecrawl search). Ask before starting paid runs, run independent questions in parallel, and report the spend in the handoff.
5. **Large results.** A host may save an oversized tool result to a file instead of returning it. Extract the needed section with a script or ask a delegate to read it; do not paste the whole file into context.
6. **Failed fetch is a finding.** A 404, blocked domain or empty page goes in the ledger as a gap (`research-add-gap`), not around the restriction by another route.
7. **Missing tools.** If none of these tools exist, use the host-native tools in `host-tools.md`, then `fetch-url --allow-network`. If nothing is available, say so and stop.
