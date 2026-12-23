# LDAI CreateStory Agent Skill

**`ld-createstory-online`** is a cross-genre Chinese creative writing, lore/worldbuilding, scriptwriting, character dialogue, spoken/TTS monologue, public-letter, and product-narrative polishing skill — engineered with structured decision trees, fill-in templates, and quantitative Chinese grammar/readability guardrails so **both large and lightweight/small-model Agents** execute reliably, paired with an **isolated single-page writing helper** for human-readable code comments, Git commits, PRs, knowledge-base manuals, and collaborative engineering docs.

**Source version 0.3.0** · [中文首页](README.md) · [Releases & Tags](https://github.com/LastDreamTeam/LDAI_CreateStoryAgentSkill/releases) · [Skill Entry](skills/ld-createstory-online/SKILL.md) · [Installation Guide](skills/install.md) · [Changelog](CHANGELOG.md)

---

## Three-Tier Progressive Loading (Zero Over-Injection)

| Tier | Scenario | What Loads |
|---|---|---|
| **Tier 0 · Off** | Pure implementation, debugging, infrastructure, or config changes | Nothing loaded |
| **Tier 1 · Lightweight Dev & Docs Writing** | Polishing human readability of code comments, Git commits, PRs, Issues, changelogs, knowledge-base manuals, task cards, or technical/budget plans | **Only** [dev-writing-helper.md](skills/ld-createstory-online/references/dev-writing-helper.md) (zero literary injection; uses Tier 1 4-point readability gate) |
| **Tier 2 · Cross-Genre Editorial Mode** | Fiction/stories, lore & worldbuilding specs, game scripts & NPC dialogue, video/TTS scripts, public letters, documentary/sensitive narration, product README narratives | Select only the 1–2 matching step references from [SKILL.md](skills/ld-createstory-online/SKILL.md) |

## Reference Modules

- [intake-and-boundaries.md](skills/ld-createstory-online/references/intake-and-boundaries.md) — 30-second fill-in intake card, three-tier material triage (speakable / background-only / off-limits), three-tier edit-boundary protection (never pollute raw inspiration/notes), privacy anonymization, POV/lore fidelity, and anti-flexing / anti-brigading / anti-preaching rules.
- [genre-and-spoken-polish.md](skills/ld-createstory-online/references/genre-and-spoken-polish.md) — Seven-genre calibration matrix (game dialogue, fiction, spoken/TTS, public letters, sensitive nonfiction, product copy, lore/worldbuilding specs) plus TTS phonetic audits, compound third-tone/polyphone handling, externalized pause cues, and proximity collision vs intentional cross-line echo rules.
- [craft-and-techniques.md](skills/ld-createstory-online/references/craft-and-techniques.md) — Strategic cut-off, stop-after-punchline, single-appearance motifs & light callbacks, point-to-surface elevation, register consistency, hard cuts, and removing AI purple prose.
- [collaboration-workflow.md](skills/ld-createstory-online/references/collaboration-workflow.md) — End-to-end 4-stage funnel convergence workflow, 5-line Constraint Ledger (anti-amnesia), verbatim anchor locking, 2-round stall breakout trigger, 3-of-4 axis anti-reskinning standard, feedback decoder, and deadline-aware progress pacing.
- [pitfalls-and-cases.md](skills/ld-createstory-online/references/pitfalls-and-cases.md) — P01–P13 recurring anti-patterns (including Chinese grammar/typo/punctuation checks & anti-telegraphic prose), 15 cross-genre before→after cases with an anti-overfitting guardrail, 5-level conflict arbitration ladder, and mandatory 12-point pre-delivery self-audit.
- [glossary.md](skills/ld-createstory-online/references/glossary.md) — Bilingual glossary covering narrative structure, register, rhetorical diagnostics, Chinese readability checks, spoken rhythm, and co-editing workflow terms.
- [dev-writing-helper.md](skills/ld-createstory-online/references/dev-writing-helper.md) — Isolated engineering & collaborative-doc clarity guide (anti-telegraphic prose, anti-parenthetical-bloat, clean-up without over-polishing, 4-point readability gate; subordinate to repository code-style standards).

## Quick Install & Verification

Follow [skills/install.md](skills/install.md) to install via Hermes native skill manager or clone and link the complete `skills/ld-createstory-online` directory (do not copy `SKILL.md` alone).

Run contract, link, and sanitization tests from the repository root (requires Python 3.10+):

```sh
python -m unittest discover -s tests -v
```

## License

Dual-licensed by file type: CC BY-SA 4.0 for Markdown instructions and references, and AGPL-3.0-only for executable scripts and tests. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).
