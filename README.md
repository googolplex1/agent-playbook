# AI skills and agent harness

A personal collection of agent instructions and skills for work and hobby projects.

## Use in OpenCode

OpenCode reads [AGENTS.md](AGENTS.md) as the personal baseline in this checkout. To share the same file across projects, add its absolute path to `instructions` in your [global OpenCode config](https://opencode.ai/docs/rules/#configuration). Each project keeps its own [glossary](GLOSSARY.md) and chooses its skills.

[`better-commits`](.agents/skills/better-commits/SKILL.md) ships with this checkout. To use it in another repo, copy its directory into that project's `.agents/skills/`. With a real change staged, ask **“Use @better-commits to suggest a message for the staged diff.”** Asking for a message leaves the index and history untouched.

When you ask the agent to save a conversation as Markdown, you should be able to read the note later without reopening the chat. The baseline asks the agent to use [`human-readify`](.agents/skills/human-readify/SKILL.md) whenever it writes Markdown. You can simply ask, **“Save what we decided and why in `notes.md`.”**

To restore the upstream skills, run this from the repository root with Git and Node.js available:

```sh
npx --yes skills@1.9.1 install --agent opencode --frozen-lockfile
```

Ask **“Use @grill-with-docs to design a change.”** It interviews you about the decisions and records agreed terms in the project glossary.

[`grill-with-docs`](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/grill-with-docs) and its two supporting skills, `grilling` and `domain-modeling`, are maintained by [Matt Pocock](https://github.com/mattpocock/skills). `skills-lock.json` records their source and revision. The installer places local copies under `.agents/skills/`.

Use OpenAI's [`@skill-creator`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-creator) to write or revise a local skill. The same lockfile pins it. Its `scripts/quick_validate.py` checks skill frontmatter and requires Python with PyYAML.
