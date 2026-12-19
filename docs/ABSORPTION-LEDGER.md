# Absorption Ledger

> Append-only. Each entry records source (upstream PR/issue), landing location, status, and credit.
> Snapshot baseline: upstream nvbn/thefuck, 2026-11-28, 156 open PRs / 316 open issues.

| Source | Topic | Status | Landing |
| --- | --- | --- | --- |
| nvbn/thefuck#1006 | Fallback to `su` when `sudo` is not found | landed | `thefuck/rules/su.py`, `tests/rules/test_su.py`, README |

## Publication record (append-only)

- **2026-12-19** — Absorbed upstream #1006 (original by @moore3071; review feedback from @scorphus incorporated). Local PR ProfessorTom/thefuck#3 also fixed a race condition in the bash functional tests. Rule gates on `which('su')` (memoized). README example and rules-list entry updated to match actual behavior.
- **2026-12-19** — Ledger introduced (pattern adapted from the share in ProfessorTom/thefuck#4). Future entries should stay bilingual if both languages are desired; English-only is fine for this fork for now.

## Notes

- Other absorptions done on this fork since the Python 3.12+ work (and earlier) still need to be back-filled here.
- TRIAGE-MATRIX.md from the same share can be added later if useful as a build map.
