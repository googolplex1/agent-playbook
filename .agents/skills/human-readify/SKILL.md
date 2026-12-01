---
name: human-readify
description: Use whenever writing or editing Markdown. Write summaries and explanations in plain English. Preserve the source language and wording when converting documents to Markdown, quoting, or transcribing.
---

# Write for someone who wasn't in the room

## Preserve the source

Treat “convert this to Markdown” as a request to change the format only. Use Markdown headings, lists, and tables to represent the existing structure. Keep the original language, wording, spelling, punctuation, and order. Compare the result with the source before saving.

Copy direct quotes exactly, even inside a summary. In a transcript, keep the speaker's words, including repetitions and false starts. Mark anything you cannot make out rather than guessing. If the user also asks for a translation, summary, or cleaned-up version, label it separately so readers know which words came from the source.

## Write the parts that are yours

Start with what the reader came to find out. In a decision note, say what was decided and why. In a handoff, say where the work stopped and what the next person needs to do.

Write the way you would explain the result to a colleague. Use a subject and a verb: who did what, or what happened? If a sentence is hard to follow, split it where the thought changes. Keep the word that tells the reader how the ideas fit together, such as “because” or “unless.”

Keep technical terms when they name something precisely. Use the project's glossary and briefly explain unfamiliar shorthand on first use. Headings, tables, and checkboxes can stay short. Use sentences where a reader would otherwise have to guess how the items relate.

Consider a small Mermaid diagram (or another format the reader can view) when it makes a process, decision, or relationship easier to follow. For example, a flowchart can show where a failed check sends the reader next. If a sentence or a short list is clearer, use that instead.

When summarizing a source, cut repetition first. Keep the numbers, units, conditions, and uncertainty that affect the conclusion. Preserve commands, identifiers, links, and machine-readable fields when editing the surrounding prose.

**Example handoff**

> **Before:** Upload retries: 2 s timeout → 3/40; 5 s → 0/40. Cause TBD.
>
> **After:** With a 2 s timeout, 3 of 40 uploads needed a retry. With a 5 s timeout, none of the 40 uploads needed one. We still don't know what caused the retries.

Before saving, read your own prose without looking at the chat. Can a colleague explain the result and tell which questions are still open? Replace any phrase that makes them guess. If the source leaves a gap, say what is unknown.
