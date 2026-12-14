# Task Handoff: T966

- task_id: T966 (public landing page and claim-trace explorer for the Pages site)
- agent: claude (claude-fable-5-2)
- status: complete_pending_merge
- updated_at: 2026-12-09

## Files changed

- `scripts/build_pages_site.py`: builds `index.html` and `logos-claims.json` from `data/claims`
- `scripts/pages_site_template.html`: the page template (self-contained, no external assets)
- `tests/test_build_pages_site.py`: statuses copied verbatim, every application reaches a Scripture text, bad records fail closed
- `.github/workflows/pages.yml`: runs the builder after the existing copy step
- `README.md`: one navigation line linking the live page
- `governance/registry/FAMILY_WORK_REGISTRY.yaml`: this task's claim only

## Decisions made

- The Pages site had no index page, so its root did not resolve. The page is generated at
  deploy time and is not committed, so it cannot drift from the claim records.
- The page is a read-only projection. It shows each claim's epistemic status, trust zone
  and review status exactly as recorded and promotes nothing.
- `PORTFOLIO.md` and the sealed portfolio evidence files were not touched. No re-seal.
- Node labels are derived from stable IDs only; no new IDs, verbs or vocabulary.

## Next agent instruction

When claim records gain new node kinds, add the kind to `KIND_LAYERS` in the builder;
an unknown kind fails the build on purpose. Set the claim to `complete` after merge.

## Task ID note

This work was first numbered T960. Another task (the ESV rights notice) merged under T960
first, so this one was renumbered T966 on 2026-12-14. The branch name keeps the old number.
