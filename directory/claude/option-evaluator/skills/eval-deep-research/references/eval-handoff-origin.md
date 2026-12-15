# Evidence handoff: origin

Part of the evidence handoff in `eval-handoff.md`.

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
