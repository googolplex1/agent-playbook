---
name: human-readify
description: Write Markdown in plain English for someone who has not seen the conversation. Use whenever creating or editing Markdown prose, including when another skill saves a summary, decision, status note, or handoff.
---

# Write for someone who wasn't in the room

Start with what the reader came to find out. In a decision note, say what was decided and why. In a handoff, say where the work stopped and what the next person needs to do.

Write the way you would explain the result to a colleague. Use a subject and a verb: who did what, or what happened? If a sentence is hard to follow, split it where the thought changes. Keep the word that tells the reader how the ideas fit together, such as “because” or “unless.”

Keep technical terms when they name something precisely. Use the project's glossary and briefly explain unfamiliar shorthand on first use. Headings, tables, and checkboxes can stay short. Use sentences where a reader would otherwise have to guess how the items relate.

When condensing a source, cut repetition first. Keep the numbers, units, conditions, and uncertainty that affect the conclusion. Preserve commands, identifiers, links, direct quotes, and machine-readable fields when editing the surrounding prose.

**Example handoff**

> **Before:** Upload retries: 2 s timeout → 3/40; 5 s → 0/40. Cause TBD.
>
> **After:** With a 2 s timeout, 3 of 40 uploads needed a retry. With a 5 s timeout, none of the 40 uploads needed one. We still don't know what caused the retries.

Before saving, read the changed passage without looking at the chat. Can a colleague explain the result and tell which questions are still open? Replace any phrase that makes them guess. If the source leaves a gap, say what is unknown.
