# Evidence handoff: origin and verdict mappings

Part two of `eval-handoff.md`.

Add, for the caller to read and not to store: the evidence origin, its dependencies, the
counter-evidence searched for, and the unresolved gap.

## Origin to `source_kind`

- The vendor's own documentation, pricing page, release notes or written statement: `vendor`.
  A reseller or a partner selling the option counts as the vendor.
- An organisation that neither makes nor sells the option: `independent`. Two pages from one
  organisation, or pages repeating one benchmark, form one origin.
- The documentation of an open-source project with no commercial seller: `oss_project_docs`.
  When a vendor sells an enterprise edition built on the project, documentation of the
  enterprise features is `vendor`.
- Code read at one fixed revision: `source_code`, cited as the file path, an at sign, then the revision id (the contract's path-at-revision form), with `lines`.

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

## Gates

For a gate, return each pass clause with the rows that bear on it and this skill's gate
result: `PASS`, `FAIL` or `UNKNOWN`. The caller records them as PASS, NOT MET or
UNVERIFIED, together with the basis of a PASS (documented, vendor_confirmed or tested).
