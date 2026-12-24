# Evolved Skill Brief: {{SKILL}} ({{EVOLUTION_ID}})

- **Mode**: Request-time ephemeral specialization (canonical `SKILL.md` untouched)
- **Base `SKILL.md` SHA-256**: `{{BASE_SHA256}}`
- **Overlay Revision**: `rev-{{OVERLAY_REVISION}}`
- **Domain / Stakes**: `{{DOMAIN}}` / `{{STAKES}}`
- **Request**: {{PROMPT}}

## Immutable Base Contract (Preserved Verbatim)
- **Core loop**: {{BASE_CORE}}
- **Preserved stop rule**: {{BASE_STOP_RULE}}

## Base vs. Evolved Delta Table
| Op | Source Layer | Specialization / Guardrail |
|---|---|---|
| `=` | `immutable-base` | {{BASE_STOP_RULE}} |
| `+` | `request-ephemeral` | {{SPECIALIZATION_1}} |
| `!` | `request-ephemeral` | {{PITFALL_TO_AVOID}} |

## Execution Checklist
1. Read canonical `{{SKILL}}/SKILL.md` (read-only).
2. Apply every `+`, `~`, and `!` row above without softening any base gate.
3. Let this ephemeral brief expire when the task finishes; use `evolve-reflect` only for repeatable lessons.
