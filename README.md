<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/readme/hero-light.png">
  <img alt="SHIP THE SKILL. Production-grade AI skills, one folder at a time." src="assets/readme/hero-dark.png" width="100%">
</picture>

<p align="center">
  <a href="#-skills"><img alt="Skills" src="https://img.shields.io/badge/skills-1-FF5A1F?style=flat-square&labelColor=0B0B0A"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills standard" src="https://img.shields.io/badge/format-Agent_Skills-F2EFE7?style=flat-square&labelColor=0B0B0A"></a>
  <a href="./LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-F2EFE7?style=flat-square&labelColor=0B0B0A"></a>
  <a href="https://shlokbam.in"><img alt="shlokbam.in" src="https://img.shields.io/badge/shlokbam.in-↗-FF5A1F?style=flat-square&labelColor=0B0B0A"></a>
</p>

<p align="center">
  <b>Open-source agent skills for people building with AI.</b><br>
  Each one asks about your setup first, does the exact parts with code,<br>
  and gives you the same structured output every time.
</p>

<p align="center">
  <a href="#-skills">Skills</a> &nbsp;·&nbsp;
  <a href="#-install-a-skill">Install</a> &nbsp;·&nbsp;
  <a href="#-what-is-a-skill">What is a skill</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/shlokbam/">Follow on LinkedIn</a>
</p>

<br>

## ▪ Skills

| | Skill | What it does | Category |
| :-- | :-- | :-- | :-- |
| `01` | **[Prompt Upgrader](./skills/prompt-upgrader)** | Turns a rough prompt into a structured one, with a side-by-side comparison and an honest token report | AI engineering |

Every skill lives in its own folder under [`skills/`](./skills), with a README showing real example output. New skills ship when they're properly tested, not on a schedule. Ready-to-upload ZIPs for the Claude app are in [`dist/`](./dist).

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

**1. Download** the skill's folder from [`skills/`](./skills).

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
cp -r skills/<skill-name> ~/.claude/skills/

# or for one project
cp -r skills/<skill-name> .claude/skills/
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
