# Evidence handoff to the eval skills

Load only when an eval skill (eval-define, eval-analyze, eval-discover, eval-compare or
eval-report) asks for research. The calling skill owns `eval/`, the look-up budget, the
labels, and every score. This skill finds and judges evidence; it never writes scores,
weights, gate verdicts, or files in `eval/`, and it never ranks options.

## What the caller supplies

Treat these as the research question. Ask the caller, not the user, if one is missing:

- option id, its name, and the package evaluated (product, edition, version);
- the requirement or gate ids, with their text and gate scope;
- the deployment scope, including components that a gate excludes;
- the look-up budget and the as-of date;
- confidential details that must stay out of searches.

Use Standard mode. Stop at the caller's budget, even when the research rules above would
continue, and report what was left unresearched.

## What to return, per finding

One row per claim per option per requirement, with the fields `evidence.json` needs:

| Field | Value |
|---|---|
| `option_id`, `requirement_id` | from the caller |
| `finding` | one sentence of what the source says, attributed, and nothing more |
| `source_url` | the page actually opened; a search result is only a lead |
| `source_date` | publication or update date as `YYYY-MM-DD`, `YYYY-MM`, or `unknown` |
| `gathered_on` | the date the page was read |
| `pin` | release, tag, commit or dated snapshot the page describes |
| `source_kind` | see the origin mapping below |
| `source_class` | `primary` for the operative record, `company` for other vendor material, `secondary` otherwise |
| `confidence` | see the verdict mapping below |
| `scope` | `out_of_scope` when the evidence is about a component a gate excludes |
| `lines` | for source code only, the line range read |

The origin, verdict and gate rules continue in `eval-handoff-origin.md`, `eval-handoff-verdict.md` and `eval-handoff-gates.md`; load them with this file.
