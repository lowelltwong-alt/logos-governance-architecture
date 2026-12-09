# Task Handoff: T960 (governance part: ESV sample rights notice)

- task_id: T960 (scripture-graph Bible source library; this repo only holds the ESV fix)
- agent: claude (claude-opus-5-5)
- owner decision (2026-12-09 19:14:49 UTC, decision card): "Keep it, add Crossway notice".
- status: complete_pending_merge

## What changed

- `data/graph/translations/esv/translation.esv.gen.1.1.json`: new `rights` block with
  Crossway's required copyright notice, permissions URL, use basis (one verse, within the
  500-verse limit), trademark note, the owner decision, and a recorded conflict: Crossway's
  current terms say ESV text may not be used, accessed or processed by any AI system.
  Verse text unchanged.
- Work claim `WORK-GOV-T960-ESV-NOTICE-001`.

## Next

- Do not add further ESV text anywhere in the family. Use BSB or WEB (stored in
  scripture-graph `data/raw/library/` and `data/raw/bible/eng-web/`) for open renderings.
