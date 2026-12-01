# AI skills and agent harness

A personal collection of agent instructions and skills for work and hobby projects.

## First use

From the repository root, with Git and Node.js available:

```sh
npx --yes skills@1.9.1 install --agent opencode --frozen-lockfile
```

Restart OpenCode in this folder and ask it to **use `grill-with-docs`** to design a change. It interviews you about the decisions and records agreed terms in [GLOSSARY.md](GLOSSARY.md).

[`grill-with-docs`](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/grill-with-docs) and its two supporting skills, `grilling` and `domain-modeling`, are maintained by [Matt Pocock](https://github.com/mattpocock/skills). `skills-lock.json` records their source and revision. The installer places local copies under `.agents/skills/`.
