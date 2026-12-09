# Task Handoff: T790 (governance part 1: family hub and local workspace)

- task_id: T790 (unify the Logos repos into one cohesive project)
- agent: claude (claude-opus-5-5)
- owner decisions (2026-12-09 decision cards): "Five: fold sandbox into doctrine";
  "Local workspace + GitHub main"; "Yes, in small PRs" for legacy content moves.
- status: complete_pending_merge

## What changed

- `governance/LOGOS_REPO_REGISTRY.yaml`: doctrine-genealogy `studies` block; new
  `sibling_repos` (AIRCA) and `retired_repos` (sandbox folded and archived,
  logos-governed-core, lairca-logos-grounded-theological-model, old repo name).
- `LOGOS_FAMILY_MAP.md`, `DATA_FLOW_MAP.md`, `README.md`: AIRCA as sibling, studies,
  local workspace pointer, a "start here" family index.
- `governance/LOGOS_WORKSPACE.yaml`, `docs/governance/local-workspace.md`,
  `scripts/bootstrap_logos_workspace.ps1`: the local workspace standard and setup script.
- Work claim `WORK-GOV-T790-FAMILY-HUB-001` in the family work registry.

## Not changed

`logos-chunking-harness` stays a planned entry: the sealed portfolio validator requires
the "planned, not created" wording and the portfolio re-seal is the owner's call.
No portfolio, doctrine, schema or data change.

## Next

1. Sandbox gets a pointer README and is archived after doctrine-genealogy PR #11 merges.
2. Legacy content moves out of this repo in small PRs per
   `governance/LEGACY_CONTENT_OWNERSHIP_INVENTORY.yaml`.

---

# Task Handoff: T790 (governance part 2: legacy docs redirects)

- status: complete_pending_merge
- owner decision: 2026-12-09 "Yes, in small PRs"

## What changed

- 28 legacy docs replaced by redirect stubs that keep their original frontmatter (so claim
  and retrieval cross-references still resolve) and link to the new home:
  boundary-literature PR #21 (noncanonical, Augustine) and scripture-graph PR #219
  (scripture, original-languages, manuscripts, translations, primary-sources).
- `governance/LEGACY_CONTENT_MIGRATION_LOG.yaml`: every move, the primary-sources
  deviation from LCOI-007 and why, and what has not moved yet.
- Claim `WORK-GOV-T790-FAMILY-HUB-001` closed (PR #135 merged); new claim
  `WORK-GOV-T790-LEGACY-MOVE-001`.

## Not moved (needs an owner decision)

`data/claims/**` and `data/graph/**` (LCOI-001, -002, -003). The retrieval generator,
claim and cross-reference validators and completeness checks here read them;
doctrine-genealogy forbids doctrine records and graph truth today; scripture-graph
canonical data comes only from its pipelines; the ESV sample needs a licence check.

## Validation

- `validate_all.py`: 30 of 32 pass; `portfolio_front_door` and `academic_extension_contract`
  fail identically on unchanged `main`.
- Cross-references, internal links (477 files), retrieval neighborhoods and family work
  registry pass. Regenerated retrieval files changed only timestamps and were reverted.
