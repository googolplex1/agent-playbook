---
name: better-commits
description: Use when preparing a Git commit, splitting work into milestones, or writing or reviewing a message for staged changes.
---

1. Read `git status --short --branch` and `git diff --cached`. The staged diff is what the commit will contain. Inspect unstaged changes with `git diff` and read relevant untracked files before staging them.
2. Name the one working milestone the diff delivers. Stage only its paths or hunks. If unrelated work is already staged, leave the index intact and resolve the scope with the user before committing. If asked only for a message, leave the index and history untouched.
3. Write the shortest subject that identifies the change. Start with a third-person present-tense verb: `Adds`, `Fixes`, `Removes`, `Refactors`, `Balances`. Prefer `Fixes rounding at the refund limit` to `Updates payment code`. Add a blank line and a body only when the reason, trade-off or consequence helps the reader. Omit co-author and generated-with trailers.
4. Before committing, run the checks relevant to the milestone, `git diff --cached --check`, and review the final staged diff against the message. After committing, inspect `git show -1 --format=full --stat` and `git status --short --branch` to confirm what landed and what remains.
