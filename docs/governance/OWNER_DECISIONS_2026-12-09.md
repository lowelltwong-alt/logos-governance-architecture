---
object_type: owner_decision_record
trust_zone: canonical
lifecycle_status: active
provenance_note: "Written 2026-12-09 by Claude (claude-opus-5-5) at the owner's request, from the owner's decisions in chat; each item checked against GitHub PRs, issues and files the same day. Identical body is committed in all six Logos-family repositories."
reason_for_inclusion: "So Codex and other agents working in any family repo know the owner's 2026-12-09 decisions and changes before starting."
---

# Owner decisions and changes, 2026-12-09

Read this before starting work in any Logos-family repository. It records what
the owner (Ama, sole contributor) decided on 2026-12-09 and what merged that day,
so Codex, Cursor, Claude and any other agent start from the same facts.

- Task: T720 (decision record only; it changes no data, rules or validators).
- The same file is committed in all six repositories:
  `logos-scripture-graph`, `logos-governance-architecture`, `logos-doctrine-genealogy`,
  `logos-boundary-literature`, `logos-theology-anthropology-sandbox`,
  `airca-fractal-decision-architecture`.
- Every item below was checked against GitHub on 2026-12-09 at about 17:30 UTC.
  "Open" means not merged at that time; check the PR before relying on it.
- Where this file and a repository's own rules differ, the repository's rules and
  its human-gated files (for example scripture-graph `MASTER_CONTEXT.md`) win.
  This record grants no new authority.

## 1. How agents work in this family

- **Handoff:** every agent writes `.ai/handoffs/<task_id>/handoff.md` in the repo it
  worked in, never only in a chat or PR description (scripture-graph PR #206, T620).
- **Branch names:** `<agent>/<task_id>-<slug>`, for example `codex/t720-...`,
  `cursor/t720-...`, `claude/t720-...`. Human-only work keeps the plain feat, fix and docs prefixes.
- **Commit trailers:** end each agent commit with `Agent: <agent> (<model>)` and
  `Task: <task_id>`. All commits are authored under the owner's GitHub identity, so the
  trailer is the only way to tell agents apart.
- **Task IDs:** pick an ID well clear of the next free number and check open PRs and
  branches first. Two parallel sessions collided on T611 and T612 on 2026-12-09.
  IDs used on 2026-12-09 in scripture-graph: T611, T612, T620, T650, T680, T720.
- **Solo mode:** Ama is the only contributor. The owner may self-merge once required
  checks are green; work moves fast now and protection comes back when a second
  contributor joins. The re-protection checklist is in scripture-graph
  `CONTRIBUTING.md` ("Leaving solo mode", PR #205) and governance
  `docs/governance/solo-maintainer-governance.md` (PR #130). The GitHub settings
  clicks for solo mode are still pending on Ama; agents cannot change forge settings.
- **Merging:** for ready work Ama has asked agents to merge once checks pass. Only a
  failure that also fails on unchanged `main` may be bypassed; say so in the PR.
- **Branches:** 53 fully merged branches were deleted (52 listed in the project's
  `branch-cleanup-2026-12-09/deleted_branches.tsv`, plus governance
  `claude/project-thread-o0ihp3`). Nine stale, unmerged branches were kept as tags
  `archive/<branch>` (8 in governance, `archive/roster/2026-07` in scripture-graph).
  Delete your branch after its PR merges.
- **Weekly check-in:** a progress check-in runs every Monday at 8:47 AM US Eastern
  (reported by a project work session; not recorded in any repository).

## 2. Theological anthropology (applies to every repo that touches doctrine)

Faithfulness to Scripture is paramount. Owner decisions:

- **Layered baseline:** Scripture is the top authority; the Nicene Creed is the shared
  core; tradition views sit above that as labeled overlays.
- **No default tradition.** Westminster, Catholic, Orthodox, Lutheran and broad
  evangelical views are shown side by side as labeled views. Assessments rest on
  Scripture and the Nicene Creed only.
- **Image of God = combined view, status first:** a status God gives every human
  (Gen 1:26-27; 9:6; Jas 3:9), lived out in relationship and royal calling, and
  fulfilled in Christ, the true image (Col 1:15; 2 Cor 4:4; Heb 1:3).
- **Two linked roots:** Genesis grounds every person's dignity; Christ shows what
  humans are for and how the image is renewed (Col 3:10; 2 Cor 3:18; Rom 8:29).
- **Trinity-to-personhood step** is disputed and labeled tradition-scoped. No
  governance rule may depend on it.
- **AI rules are wise (prudential) applications, not biblical commands.** Keep "what
  the text teaches" separate from "wise application".
- Implementation: governance PR #132 "Ground theological anthropology in Scripture"
  (draft/open at time of writing). All its content stays `proposed` / `unreviewed`;
  catechism locations and tradition summaries in it are flagged for checking against
  printed sources.

## 3. Doctrine readiness and source intake

- Doctrine-genealogy issue #4 is closed. Lane DR-OPTION-A (from July 2026: data-free
  schema mirrors) was finished in PRs #6 and #7.
- Owner chose **"Source-intake rules first"** (DR-OPTION-B, decision
  `DR-OWNER-20261209-001`): boundary-literature PR #18 (T006 source-intake review
  workflow) and doctrine-genealogy PR #9 (source-intake docket) are merged. Source
  ownership and the intake workflow live in `logos-boundary-literature`.
- **AI may draft. Only a human decides** source rights, contamination risk, allowed
  uses, and sign-off. Still data-free: no source rows, imports or lineage records.
- **Next open question for Ama:** which real source to try first. Do not pick one.

## 4. Scripture graph (`logos-scripture-graph`)

- `PROJECT_STATUS.md` refreshed to current `main` (PR #204, T612). It explains the
  Job 193 vs 194 chunk count (not a defect: the OW-2 repair retired `M8-Job-093`).
- **WEB licence terms confirmed by the owner** (public domain plus the eBible.org
  trademark notice): `t612_web_licence_owner_confirmation.yaml` in the scripture-graph `.ai/control` folder. That
  record grants no publication authority.
- **John closed** (M8 29/66, 153 chunks): PR #203 merged, with the CI fix PR #208
  (T650; book-close checkpoint PRs use research CI). PR #209 (another session) is
  still open and solves the same task-scope problem as #208; it needs reconciling or
  closing, not merging as is.
- **John transcripts** were recovered on Ama's laptop (reported by a project work
  session; cannot be checked from the repository). By rule raw
  transcripts are not committed; do not try to add them.

## 5. Bible chunking (M8 and M9)

- **Chunk quality is the top priority.**
- **Lean M8 process from Romans onward** (PR #207, T680; approved by the owner,
  merged 2026-12-09 at 17:19 UTC). Lane A (Romans) and Lane B (Hosea) have started. Per book: raw-source check, writer, automated checks
  (`lean_quality_check.py`), one independent full-read review by a different model,
  one fix round and a confirm pass, then the mechanical close (`lean_close_book.py`).
  The rolling quality audit, scholar record, atlas and method proposals are batched
  every 5 books. A second blind reviewer and owner sign-off return when a second
  contributor joins.
- **Two lanes, one book per lane at a time:** Lane A = Romans onward (Greek letters
  and Revelation). Lane B = Hosea to Malachi (Minor Prophets), then the Gospels and
  Acts per PR #207.
- **41 chunks end mid-sentence without a continuation flag** across the books on
  `main` (for example `Judg.5.1` and the Psalm 136 refrain). Settle them at the first
  5-book check; do not silently change them.
- **M9 is a passage-level layer above M8, not a replacement** for it.

## 6. Governance (`logos-governance-architecture`)

- Backlog cleared: PR #129 (catch-up alignment review) merged; the seven monthly
  alignment-review issues (#50, #69, #112, #123, #124, #127, #128) closed; #125 was
  superseded by #129.
- **V3 doctrine check:** everyday validation runs Doctrine Marathon V3 in `prefinal`
  mode; the strict `final`-mode release gate is unchanged (decision D-2026-12-09-E,
  PR #129).
- PR #131: seven stale work claims whose work had already merged were closed out, and
  two claims that list only
  `governance/registry/FAMILY_WORK_REGISTRY.yaml` no longer count as a path overlap
  (broader claims still do).
- **Portfolio re-seal** is still Ama's call. Do not re-seal.

## 7. Still waiting on Ama

1. Which real source to try first for source intake.
2. Portfolio re-seal.
3. GitHub settings clicks for solo mode.
4. Review and merge of governance PR #132.
5. What to do with scripture-graph PR #209.
