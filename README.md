<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/readme/hero-light.png">
  <img alt="SHIP THE SKILL. Production-grade AI skills, one folder at a time." src="assets/readme/hero-dark.png" width="100%">
</picture>

<p align="center">
  <a href="./arc-1-students"><img alt="Arc 1: students" src="https://img.shields.io/badge/arc_1-students-FF5A1F?style=flat-square&labelColor=0B0B0A"></a>
  <a href="./arc-2-ai-builders"><img alt="Arc 2: AI builders" src="https://img.shields.io/badge/arc_2-AI_builders-A19D92?style=flat-square&labelColor=0B0B0A"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills standard" src="https://img.shields.io/badge/format-Agent_Skills-F2EFE7?style=flat-square&labelColor=0B0B0A"></a>
  <a href="./LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-F2EFE7?style=flat-square&labelColor=0B0B0A"></a>
  <a href="https://shlokbam.in"><img alt="shlokbam.in" src="https://img.shields.io/badge/shlokbam.in-↗-FF5A1F?style=flat-square&labelColor=0B0B0A"></a>
</p>

<p align="center">
  <b>Open-source skills for Claude and any agent that supports the Agent Skills standard.</b><br>
  Each one asks about your situation first, does the exact parts with code,<br>
  and gives you the same structured output every time.
</p>

<p align="center">
  <a href="#-the-arcs">The arcs</a> &nbsp;·&nbsp;
  <a href="#-install-a-skill">Install</a> &nbsp;·&nbsp;
  <a href="#-what-is-a-skill">What is a skill</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/shlokbam/">Follow on LinkedIn</a>
</p>

<br>

## ▪ The arcs

<a href="./arc-1-students">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/arc-1-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme/arc-1-light.png">
    <img alt="Arc 1: Skills for students" src="assets/readme/arc-1-dark.png" width="100%">
  </picture>
</a>

| | Skill | What it does | |
| :-- | :-- | :-- | :-- |
| `01` | **Prompt Upgrader** | Better prompts, fewer tokens, with the numbers to prove it | ![soon](https://img.shields.io/badge/17_Dec-FF5A1F?style=flat-square) |
| `02` | **Storage Doctor** | Free space on Mac or Windows, delete nothing by mistake | ![soon](https://img.shields.io/badge/soon-A19D92?style=flat-square) |
| `03` | **Decision Matrix** | Choose between options by your own criteria | ![soon](https://img.shields.io/badge/soon-A19D92?style=flat-square) |
| | *More every Tuesday and Thursday* | | |

<br>

<a href="./arc-2-ai-builders">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/arc-2-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme/arc-2-light.png">
    <img alt="Arc 2: Skills for AI builders" src="assets/readme/arc-2-dark.png" width="100%">
  </picture>
</a>

For people shipping with LLMs. Starts after Arc 1.

<br>

## ▪ What is a skill

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/anatomy-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/readme/anatomy-light.png">
  <img alt="A skill is a folder: SKILL.md, intake.md, scripts, references, templates, evals" src="assets/readme/anatomy-dark.png" width="100%">
</picture>

| | A prompt | A skill |
| :-- | :-- | :-- |
| **Setup** | Retyped in every chat | Written once, loads itself when the task matches |
| **What it holds** | Text only | Instructions, scripts and templates |
| **Exact work** | The model guesses | Code counts, scans and parses |
| **Output** | Changes with your wording | Same structure every time |

<br>

## ▪ The standard

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/standard-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/readme/standard-light.png">
  <img alt="Built like production: asks first, safe by default, code for exact parts, tested, open. Every finding is labelled Safe, Review or Never touch." src="assets/readme/standard-dark.png" width="100%">
</picture>

<br>

## ▪ Install a skill

**1. Download** the skill's folder from this repo.

**2. Add it to your AI**

<details>
<summary><b>Claude app</b></summary>
<br>
Upload the skill as a ZIP of its folder in the app's skills settings. Each skill's README links its ready-made ZIP.
</details>

<details>
<summary><b>Claude Code</b></summary>
<br>

```bash
# for every project
cp -r <skill-folder> ~/.claude/skills/

# or for one project
cp -r <skill-folder> .claude/skills/
```
</details>

<details>
<summary><b>Other agents</b></summary>
<br>
Any agent that supports the open <a href="https://agentskills.io">Agent Skills</a> standard can load the folder as it is.
</details>

**3. Ask normally.** The skill loads itself when your task matches. No special command.

<br>

## ▪ Good to know

- **Branding.** Reports a skill generates end with one small footer line naming the skill and version. Tell the skill `branding: off` to remove it.
- **Found a bug?** Open an issue with what you asked, what you expected, and what you got. Pull requests are welcome.
- **Licence.** [MIT](./LICENSE). Use it, fork it, ship it.

<br>

<p align="center">
  <sub>SHIP THE SKILL &nbsp;·&nbsp; BUILT IN PUBLIC BY <a href="https://shlokbam.in">SHLOK BAM</a> &nbsp;·&nbsp; <a href="https://shlokbam.in">shlokbam.in</a></sub>
</p>
