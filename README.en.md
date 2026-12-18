# LDAI CreateStory Agent Skill

**`ld-createstory-online`** is a Chinese storytelling, scriptwriting, spoken/TTS monologue, character dialogue, and copy-polishing skill for AI Agents — paired with an **isolated lightweight writing helper** for human-readable code comments, Git commits, and PR descriptions.

**Source version 0.1.1** · [中文首页](README.md) · [Skill Entry](skills/ld-createstory-online/SKILL.md) · [Installation Guide](skills/install.md) · [Changelog](CHANGELOG.md)

---

## Progressive On-Demand Loading

The skill is split into three strict tiers so non-writing engineering work is never polluted with literary context:

| Tier | Scenario | What Loads |
|---|---|---|
| **Tier 0 · Off** | Pure implementation, debugging, infrastructure, or config changes | Nothing loaded |
| **Tier 1 · Lightweight Dev Writing** | Polishing human readability of code comments, Git commit messages, PRs, Issues, or changelogs | **Only** [dev-writing-helper.md](skills/ld-createstory-online/references/dev-writing-helper.md) |
| **Tier 2 · Full Editorial Mode** | Stories, scripts, spoken/TTS drafts, character dialogues, letters, and public README narratives | Select 1–3 topic references from [SKILL.md](skills/ld-createstory-online/SKILL.md) on demand |

## Reference Modules

- [intake-and-boundaries.md](skills/ld-createstory-online/references/intake-and-boundaries.md) — Three-tier material triage (speakable / background-only / off-limits), privacy anonymization, POV/lore fidelity, anti-flexing / anti-brigading / anti-preaching calibration, and temporal compression.
- [craft-and-techniques.md](skills/ld-createstory-online/references/craft-and-techniques.md) — Strategic cut-off (negative space), stop-after-punchline, single-appearance motifs & light callbacks, point-to-surface elevation, register consistency, hard cuts, and removing AI purple prose.
- [genre-and-spoken-polish.md](skills/ld-createstory-online/references/genre-and-spoken-polish.md) — Genre decision matrix plus spoken/TTS phonetic audits (diphthong slurring, polyphone separation, externalized pause cues, proximity word-collision checks).
- [pitfalls-and-cases.md](skills/ld-createstory-online/references/pitfalls-and-cases.md) — Eleven recurring AI writing anti-patterns (including fabrication/false idealization), ten anonymized before→after evolutions, and a mandatory 10-point pre-delivery self-audit.
- [glossary.md](skills/ld-createstory-online/references/glossary.md) — Bilingual editorial, screenwriting, rhetorical, and spoken-copy terminology glossary.
- [collaboration-workflow.md](skills/ld-createstory-online/references/collaboration-workflow.md) — Multi-round co-editing rules: verbatim anchor locking, truly differentiated multi-option generation, proactive trimming, and decoding author feedback.
- [dev-writing-helper.md](skills/ld-createstory-online/references/dev-writing-helper.md) — Isolated engineering clarity guide for comments, commits, PRs, and changelogs (subordinate to repository code-style standards).

## Quick Install & Verification

Follow [skills/install.md](skills/install.md) to clone and link the complete `skills/ld-createstory-online` directory (do not copy `SKILL.md` alone).

Run contract, link, and sanitization tests from the repository root (requires Python 3.10+):

```sh
python -m unittest discover -s tests -v
```

## License

Dual-licensed by file type: CC BY-SA 4.0 for Markdown instructions and references, and AGPL-3.0-only for executable scripts and tests. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).
