# Task Handoff: T967

- task_id: T967 (Pages deploy: retry the deploy step, update the Pages actions)
- agent: claude (claude-fable-5-2)
- status: complete_pending_merge
- updated_at: 2026-12-14

## Files changed

- `.github/workflows/pages.yml`: `upload-pages-artifact` v3 to v5, `deploy-pages` v4 to v5, and up to two retries of the deploy step
- `governance/registry/FAMILY_WORK_REGISTRY.yaml`: this task's claim; the T966 claim is marked complete

## Decisions made

- The deploy job failed on `main` at 6fe741b and dd4691f with "No artifacts named github-pages
  were found", half a second after a successful upload. The last good deploy was dda2394 on 2026-12-09.
  This is a known lookup race in `deploy-pages`, not a fault in the site build.
- Only the deploy is retried. The upload is not, because a second upload breaks the lookup.
- The Pages workflow runs only on `main`, so this change cannot be exercised on a pull request.

## Next agent instruction

Check the `deploy` check run on the merge commit. Remove the retries once `deploy-pages` ships a fix
for the lookup race.
