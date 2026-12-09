---
object_type: governance_runbook
trust_zone: canonical
lifecycle_status: active
provenance_note: "Created 2026-12-09 (T790) after the owner chose 'Local workspace + GitHub main' for the Logos family."
reason_for_inclusion: "Explain in plain steps how the owner's computer and GitHub relate, so local copies stop drifting from main and local-only data stays safe."
---

# Local workspace

The machine-readable standard is [`governance/LOGOS_WORKSPACE.yaml`](../../governance/LOGOS_WORKSPACE.yaml).

## What is the source of truth

- **Your computer** is where work starts, and the only home of local-only data.
- **GitHub `main`** is the shared copy of every committed file. Cloud agents and checks
  work there, so changes reach `main` only through a branch and pull request.
- After a pull request merges, pull `main` into your local checkout.

## One workspace folder

All family repos live side by side in one folder **outside OneDrive**, by default
`%USERPROFILE%\Logos`:

```
Logos\
  logos-governance-architecture\
  logos-scripture-graph\
  logos-boundary-literature\
  logos-doctrine-genealogy\
  airca-fractal-decision-architecture\
  _worktrees\           (temporary task worktrees; remove after merge)
```

Git checkouts stay out of OneDrive because sync clients can corrupt `.git` folders and
race with git writes. GitHub already holds the history.

Set it up or check it:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\bootstrap_logos_workspace.ps1
```

The script clones missing repos and reports each checkout's branch, how far it is
ahead or behind `main`, and uncommitted changes. It never deletes, moves or resets.

## Local-only vault

Material that by rule never goes to git lives in `%OneDrive%\Logos-local-vault`, which
OneDrive backs up:

- raw review and chunking transcripts (for example M8 transcripts);
- chunk files and run outputs that cannot be regenerated from committed inputs;
- private captures and licensed files that may not be redistributed.

Anything that can be regenerated from committed raw sources and code is regenerated
inside the checkout instead (it is gitignored). Secrets never go in the vault.

Layout: `Logos-local-vault\<repo>\<task or area>\...`. Each repo that has vault files
commits a manifest at `.ai/control/local_vault_manifest.yaml` with file names, sizes
and checksums only, never contents, so agents can tell what exists:

```powershell
powershell -File scripts\bootstrap_logos_workspace.ps1 -VaultManifest logos-scripture-graph
```

## Retiring old local copies

Old copies to retire once the workspace has clean clones: any folder named
`logos-fractal-theological-architecture` (the old name of this repo), old
scripture-graph worktrees whose task branches have merged, and checkouts inside
OneDrive. Before deleting one, check it for uncommitted changes and local-only files,
and move those into a branch or the vault. Deleting is the owner's step.
