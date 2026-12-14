# Evidence handoff: verdict labels

Part of the evidence handoff in `eval-handoff.md`.

## Verdict to eval label

| This skill's verdict | Eval label |
|---|---|
| Supported, by two or more independent origins | CONFIRMED |
| Supported, by the operative record only (the vendor's documentation of what it provides) | PRIMARY |
| Supported or likely supported, by one independent origin | PROBABLE |
| Likely supported by a vendor performance or quality claim alone, or read in an unopened summary | UNVERIFIED |
| Disputed | DISPUTED, with one row per side |
| Could not verify, including pages that could not be read | COULD NOT VERIFY |
| Contradicted or likely false | the opposing finding as its own row, labelled by its origin as above |
| Misleading | the narrower, defensible reading as the finding, PROBABLE at best |

Code reading is PROBABLE at best unless a test proved it. Evidence about an adjacent
product or an older major version is PROBABLE at best, and the finding says so.

An absent or unreadable page never means the capability is missing. Report "not read"
and leave it to the caller, which keeps the requirement unknown.
