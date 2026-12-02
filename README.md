# AI skills and agent harness

A personal collection of agent instructions and skills for work and hobby projects.

## Use in OpenCode

OpenCode reads [AGENTS.md](AGENTS.md) as the personal baseline in this checkout. To share the same file across projects, add its absolute path to `instructions` in your [global OpenCode config](https://opencode.ai/docs/rules/#configuration). Each project keeps its own [glossary](GLOSSARY.md) and chooses its skills.

[`better-commits`](.agents/skills/better-commits/SKILL.md) ships with this checkout. To use it in another repo, copy its directory into that project's `.agents/skills/`. With a real change staged, ask **“Use @better-commits to suggest a message for the staged diff.”** Asking for a message leaves the index and history untouched.

Use [`python-coding`](.agents/skills/python-coding/SKILL.md) to write or review a script or package. For example, ask **“Make this analysis report a missing column before it starts the hour-long calculation.”** The skill also covers typing, docstrings, Hatch and uv, and how to test measurement helpers without operating equipment.

Use [`python-plotting`](.agents/skills/python-plotting/SKILL.md) to plot measurements with HoloViews in a common style. It also covers which color scale suits a heatmap, how to show device failures per setting, and how to label uncertainty. [See the example plot](.agents/skills/python-plotting/assets/preview.png), or ask **“Plot these two runs on the same axes and keep their colors consistent across figures.”**

With [`human-readify`](.agents/skills/human-readify/SKILL.md), **“Summarize what we decided in `notes.md`”** produces a plain-English note you can read without the chat. **“Convert this transcript to Markdown”** changes only the formatting. The speakers' words stay in their original language, including any repetitions.

To restore the upstream skills, run this from the repository root with Git and Node.js available:

```sh
npx --yes skills@1.9.1 install --agent opencode --frozen-lockfile
```

Ask **“Use @grill-with-docs to design a change.”** It interviews you about the decisions and records agreed terms in the project glossary.

[`grill-with-docs`](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/grill-with-docs) and its two supporting skills, `grilling` and `domain-modeling`, are maintained by [Matt Pocock](https://github.com/mattpocock/skills). `skills-lock.json` records their source and revision. The installer places local copies under `.agents/skills/`.

Use OpenAI's [`@skill-creator`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-creator) to write or revise a local skill. The same lockfile pins it. Its `scripts/quick_validate.py` checks skill frontmatter and requires Python with PyYAML. Start Python with `-X utf8` on Windows. The script reads `SKILL.md` in the system encoding and otherwise fails on the typographic quotes in the local skills. With uv, run it from the repository root:

```sh
uv run --no-project --with pyyaml python -X utf8 .agents/skills/skill-creator/scripts/quick_validate.py .agents/skills/python-plotting
```

## License

The original skills, code, and documentation in this repository use the [MIT License](LICENSE). Upstream skills restored from `skills-lock.json` keep their own licenses.
