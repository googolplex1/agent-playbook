---
name: better-commits
description: Prepare one Git commit per working milestone, or draft or review a message from the staged diff. Use for requests like "commit the fix", "how should I split these changes?", or "suggest a commit message".
---

# Better commits

Read `git status --short --branch` and `git diff --cached`. Identify the outcome a reader of `git log` should understand.

- **Draft or review a message:** Describe only the staged diff. If nothing is staged, say so. If the diff mixes independent changes, point out the split. Leave the index and history untouched.
- **Propose a split:** Inspect the unstaged diff and relevant untracked files too. Group changes by working outcome, keeping a fix with its regression test. Return the proposed order without staging anything.
- **Make a commit:** Stage only the requested milestone. For a partially staged file, compare `git diff` with `git diff --cached` before adding more hunks. If unrelated work is already staged, ask which changes belong; preserve the user's staging in the meantime.

Write the shortest subject that names the outcome. Start with a third-person present-tense verb: `Fixes rounding at the refund limit`, not `Fix refund calculation` or `Updates payments`. For a nontrivial change, add a blank line and explain the reason or trade-off when it helps. Omit `Co-Authored-By` and generated-with trailers.

Before committing, run the milestone's relevant checks and `git diff --cached --check`. Re-read the staged diff against the message, then commit the reviewed index without path arguments. Verify the resulting message and files with `git show -1 --format=full --stat`; use `git status --short --branch` to report what remains.
