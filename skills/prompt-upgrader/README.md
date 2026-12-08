# Prompt Upgrader

**Paste a rough prompt, get a better one back, with proof.** In one reply you get the upgraded prompt, a side-by-side comparison on 10 checks, and a short note on what changed and why.

![version](https://img.shields.io/badge/version-1.0.0-FF5A1F?style=flat-square&labelColor=0B0B0A) ![category](https://img.shields.io/badge/category-AI_engineering-F2EFE7?style=flat-square&labelColor=0B0B0A) ![tests](https://img.shields.io/badge/tests-14%2F14_passing-5CCB8A?style=flat-square&labelColor=0B0B0A)

## What it does

1. **Asks only if it must.** At most 3 quick questions, once. Clear prompts get no questions at all.
2. **Scores your prompt** on 10 checks: role and context, task clarity, inputs separated, output format, constraints, examples, success criteria, ambiguity, contradictions, lean.
3. **Rewrites it** for where it runs (chat, app system prompt, API, agent) and for the model (Claude, GPT, Gemini, local).
4. **Measures it** with a script: tokens before and after, and a check that **every variable** like `{name}` or `{{ query }}` survived.
5. **Tells you the truth about tokens.** Better prompts are often longer. It says so, and why it can still cost less overall.

It never invents facts: if your prompt needs something it doesn't have, it adds a placeholder like `[YOUR PRODUCT]` and flags it.

## Example

**You:** *upgrade this prompt: Write a follow up email to {customer_name} about their order {order_id}. be nice. VERY IMPORTANT keep it short!!! keep it short.*

**Prompt Upgrader:**

```text
Write a short follow-up email to {customer_name} about their order {order_id}.

Goal: check that the order arrived and that they're happy with it, and invite them to reply if anything is wrong.

Format:
- A subject line, then the email body
- Body under 80 words, in 2–3 short paragraphs
- Warm, polite tone; no sales pitch

Use the customer's name once in the greeting. Mention the order number once.
```

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | ❌ | ✅ |
| Task clarity | ✅ | ✅ |
| Inputs separated | 🟡 | ✅ |
| Output format | ❌ | ✅ |
| Constraints | ✅ | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | 🟡 | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | 🟡 | ✅ |
| **Tokens** (≈ estimate) | 32 | 101 |
| **Score** | **5.5/10** | **10/10** |

- Kept `{customer_name}` and `{order_id}` exactly as written
- Stated the email's goal: confirm delivery and invite a reply
- Replaced "be nice" with a specific tone and "no sales pitch"
- Turned "VERY IMPORTANT keep it short!!! keep it short" into one rule: under 80 words
- Added a subject line and a 2–3 paragraph structure

**Tokens:** longer prompt (32 → 101), but the 80-word cap keeps every generated email short, and output tokens cost more than input on most models.

More real outputs: [`evals/runs/`](./evals/runs).

## Install

**Claude app:** download [`prompt-upgrader.zip`](../../dist/prompt-upgrader.zip) and upload it in the app's skills settings.

**Claude Code:**

```bash
cp -r skills/prompt-upgrader ~/.claude/skills/
```

**Other agents:** any agent that supports the open [Agent Skills](https://agentskills.io) standard can load the folder as it is.

For exact token counts on OpenAI models, install `tiktoken` (`pip install tiktoken`). Without it, counts are clearly labelled estimates.

Then just ask: *"upgrade this prompt: …"*

## Options

- **"full report"** gives you an HTML report as a file.
- **`branding: off`** removes the footer line.

## Inside the folder

```
prompt-upgrader/
├── SKILL.md                  when to use it + the method
├── intake.md                 the questions it may ask
├── references/
│   ├── rubric.md             the 10 checks and how each is scored
│   ├── patterns-by-model.md  what works for Claude, GPT, Gemini, local models
│   └── anti-patterns.md      what never goes into an upgraded prompt
├── scripts/count_tokens.py   tokens before/after + variable check
├── templates/                report.md (chat) · report.html (full report)
└── evals/                    14 test cases, an automatic checker, real outputs
```

## Tests

`python3 evals/run_checks.py` checks every reply in `evals/runs/` against `evals/cases.json`: the right sections, every variable kept, token numbers matching the script, the score improving, Hindi staying Hindi, no footer with `branding: off`, harmful requests declined, no guessing on prompts that could mean different tasks, nothing extra before or after the report. **14/14 passing.**

---

Part of [SHIP THE SKILL.](../../README.md) · MIT · built by [Shlok Bam](https://shlokbam.in)
