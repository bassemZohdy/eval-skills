# Privacy policy

Last updated 2026-12-15.

eval-skills (its Markdown-only edition is listed as Option Evaluator) is a set of skills that an AI agent follows to evaluate options for a solution: requirements, weighted criteria, sourced research, scoring and a report. The plugin has no server, account, MCP server or hook, and its maintainer operates no service that receives your data.

## What the plugin collects

Nothing. The plugin does not collect, store, transmit or sell personal data, and it contains no analytics, telemetry or tracking. It makes no network requests of its own. The skills tell the agent to read and write the evaluation files under `eval/` in your project. The Option Evaluator edition is Markdown only. The full edition also bundles Python scripts that use only the standard library: they read and write those same files, open no network connection, and one of them can start a locally installed browser on a local file to render the report as a PDF.

## Where your data goes

- **Your project.** What the agent writes stays in your own files, in your own repository or folder. What you do with those files is your decision.
- **Your agent.** The agent that runs the skills (Claude Code, Codex, GitHub Copilot or another) sends the text it reads, including the skill text and your files, to its own model provider. That processing is governed by the privacy policy and settings of that product and your account with it, not by this plugin.
- **Research.** When a skill asks for research, the agent uses its own search and fetch tools. Which sites it contacts, and what it sends them, is decided by that agent and its settings; the plugin names no service and sends nothing itself.
- **Support requests.** If you open an issue on the project's GitHub repository, GitHub stores it under GitHub's privacy statement and the maintainer reads it. Do not put secrets, credentials or personal data in an issue.

## Retention and your controls

The plugin keeps nothing of its own, so there is nothing to retain or delete on its side. To remove what it wrote, delete those files from your project. Removing the plugin leaves them in place.

## Children

The plugin is a developer tool and is not directed at children under 13.

## Changes and contact

Changes to this policy are made in this file and recorded in the repository's history. Questions go to [the issue tracker](https://github.com/bassemZohdy/eval-skills/issues).
