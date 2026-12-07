# SHIP THE SKILL.

**Production-grade AI agent skills, one folder at a time.**

Open-source skills for Claude and any agent that supports the [Agent Skills](https://agentskills.io) standard. Each one solves a real problem end to end: it asks about your situation first, does the exact parts with code, and gives you the same structured output every time.

Built in public by [Shlok Bam](https://shlokbam.in), one LinkedIn post at a time. Follow along with `#ShipTheSkill`.

---

## What is a skill?

A skill is a folder. Your AI reads only its name and one-line description until a task needs it, then loads the full instructions, scripts and templates.

```
skill-name/
├── SKILL.md      when to use it + the method
├── intake.md     the 2-4 questions it asks first
├── scripts/      steps that must be exact (scan, parse, count)
├── references/   rules, checklists, examples
├── templates/    the output format
└── evals/        test cases that prove it works
```

**A prompt** is retyped in every chat, is text only, and changes with how you word it that day.
**A skill** is written once, loads itself when the task matches, runs real code, and keeps the same structure every time.

## The standard every skill here meets

1. **Asks first.** A few questions about your situation before it does anything.
2. **Safe by default.** Reads before it writes. Nothing risky happens without you.
3. **Code for the exact parts.** Counting, scanning and parsing are done by scripts, not guesses.
4. **Tested.** Every skill ships with evals.
5. **Versioned and open.** Semantic versions, a changelog, MIT licence.

Findings are labelled the same way in every skill:

| Label | Meaning |
| --- | --- |
| 🟢 **SAFE** | Fine to act on |
| 🟡 **REVIEW** | You decide |
| 🔴 **NEVER TOUCH** | Don't, or it failed |

## The arcs

### [Arc 1 · Skills for students](./arc-1-students)

Problems every student has. New skills every Tuesday and Thursday.

| # | Skill | What it does | Status |
| --- | --- | --- | --- |
| 01 | Prompt Upgrader | Better prompts, fewer tokens, with the numbers to prove it | Coming 17 Dec |
| 02 | Storage Doctor | Free space on Mac or Windows, delete nothing by mistake | Coming soon |
| 03 | Decision Matrix | Choose between options by your own criteria | Coming soon |
| … | More to come | | |

### [Arc 2 · Skills for AI builders](./arc-2-ai-builders)

For people building with LLMs. Coming after Arc 1.

## How to use a skill

1. **Download** the skill's folder from this repo.
2. **Add it to your AI**
   - **Claude app:** upload it as a skill.
   - **Claude Code:** copy the folder into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project).
   - **Other agents:** any that support the open Agent Skills standard.
3. **Ask normally.** The skill loads itself when your task matches. No special command.

Each skill's own README has its example output and anything extra it needs.

## Branding

Reports a skill generates end with one small footer line naming the skill and version. Don't want it? Tell the skill `branding: off`.

## Contributing

Found a bug, or a case a skill gets wrong? Open an issue with what you asked, what you expected, and what you got. Pull requests are welcome.

## Licence

[MIT](./LICENSE) © 2026 Shlok Bam

---

**[shlokbam.in](https://shlokbam.in)** · [LinkedIn](https://www.linkedin.com/in/shlokbam/) · [GitHub](https://github.com/shlokbam)
