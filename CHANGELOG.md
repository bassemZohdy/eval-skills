# Changelog

Notable changes to this repository. Versions are the `version` of the `option-evaluator` plugin manifest. Entries before this file existed (added 2026-12-18) were written from the commit history.

## [Unreleased]

## [0.1.2] - 2026-12-15

### Added
- Claude plugin directory edition, generated at `directory/claude/option-evaluator` from `plugins/option-evaluator` by `scripts/build_claude_directory.py`: the same skill text plus the listing links and the icon. A test fails when the committed copy is stale.
- `PRIVACY.md`, linked from the directory edition.

### Changed
- `plugins/option-evaluator` ships no icon image.
- For the Claude directory's word-based text check: no web addresses in the Claude manifest, no install block in the plugin README, the citation line in the handoff reference reworded, the handoff and mapping references split into smaller files, and the verdict labels written as a list. No rule of the skills changed.

## [0.1.1] - 2026-12-05

### Changed
- One shared copy of the `option-evaluator` documents instead of one per skill.

## [0.1.0] - 2026-11-25

### Added
- `option-evaluator`, a Markdown-only edition of the eval skills for plugin directories, with a plugin icon and marketplace description.
- Claude Code and Codex plugin and marketplace manifests (2026-11-07); `deep-researcher` renamed to `eval-deep-research` and licensed under Apache-2.0.

### Changed
- Install instructions point to the skills tool's own instructions instead of showing a command.

## Before 0.1.0 (2026-10-30 to 2026-11-04)

- The chain of skills for evaluating options for a decision: define, analyze, discover, compare and report.
- The calculator gained anchored scoring, gates, evidence rules, a stale-evidence check and sensitivity scenarios.
- The HTML report was rebuilt to fit every screen width, with collapsible sections, a report draft and a self-check; PDF export layout fixed.
- A skills scorecard, and the validation, scoring and report-check gaps it found closed.
