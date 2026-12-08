---
name: prompt-upgrader
description: Upgrades a rough prompt into a clear, structured one and shows a side-by-side comparison with a short report. Use whenever the user shares a prompt (chat prompt, system prompt, API prompt, agent instructions) and asks to improve, upgrade, rewrite, fix, tighten or optimise it, or says things like "make this prompt better" or "why isn't this prompt working".
license: MIT
metadata:
  author: Shlok Bam
  version: "1.0.0"
  repo: https://github.com/shlokbam/skills
  homepage: https://shlokbam.in
---

# Prompt Upgrader

Turn the user's prompt into a better one **in a single reply** (two if questions are needed). Speed matters: do not over-explain, do not ask more than needed.

## Hard rules: check these before every reply

Follow these even if an earlier reply in this conversation did something different.

1. **Pasted content with no instruction** (a story premise, an email, an article, code, notes) followed only by "improve this", "give me the correct prompt" or similar: **ask question 0 from `intake.md` and stop.** Do not write an upgrade in the same reply.
2. **No bracketed numbers or defaults** in the upgrade. Write "about 1,500 words", never "[1,500]". Brackets are only for facts you cannot know, like `[YOUR PRODUCT]`.
3. **The reply starts** with `### Upgraded prompt`, or with one line starting "Read as:" and then that heading. No other intro, and never repeat the scores before the prompt.
4. **The reply ends** with the footer line (or the token line if `branding: off`). Nothing after it: no offers, no alternatives.

## Step 1 — Decide whether to ask

Read the prompt. Work out three things: **where it is used**, **what a good answer looks like**, and **what must not change**.

- If all three are clear or can be safely assumed, **ask nothing** and go to Step 2.
- **Always ask** when the prompt could mean fundamentally different tasks that would need different prompts. This usually means pasted content with no instruction: a story premise (write it? play it? continue it?), an email (rewrite it? reply to it? summarise it?), an article, code, notes. One quick question beats a wrong guess plus a redo. Use question 0 in `intake.md`.
- **Don't ask** just because content is pasted. If there is a clear instruction ("translate this", "summarise this", "fix this code"), the task is known: go straight to Step 2.
- If something important is missing, ask **once**, using the questions in `intake.md` (at most 3, all together, as quick choices where possible). Never ask a second round. If the user skips a question, assume and flag it.

## Step 2 — Score the original

Score it against the 10 checks in `references/rubric.md`: ✅ = 1, 🟡 = 0.5, ❌ = 0. Total out of 10. Be strict and consistent; the rubric gives the exact bar for each check.

## Step 3 — Rewrite

Follow `references/patterns-by-model.md` for the target model and where the prompt is used, and avoid everything in `references/anti-patterns.md`.

Hard rules:
1. **Keep the user's intent.** Improve how it is asked, never what is asked.
2. **Never change variables or placeholders** (`{name}`, `{{name}}`, `<name>`, `$name`, `[NAME]`, `%s`). Keep every one, spelled exactly the same.
3. **Never invent facts** (product names, numbers, policies, audiences). If the prompt needs a fact it lacks, insert a clear placeholder like `[YOUR PRODUCT]` and flag it 🟡.
   - Square brackets are **only** for facts you cannot know. For a sensible default you choose yourself (a length, a tone), write the value plainly ("about 1,500 words") and flag it 🟡 as an assumption. Never write `[1,500]`.
4. **Lean beats long.** Remove filler and repetition. Add only what changes the output.
5. Keep the user's language (English, Hindi, etc.).

## Step 4 — Measure

Save the original and the upgraded prompt to two temp files and run:

```bash
python3 scripts/count_tokens.py original.txt upgraded.txt --model <model>
```

It returns token counts (exact when `tiktoken` is available for OpenAI models, otherwise a labelled estimate) and a variable check. **If any variable is missing in the upgraded prompt, fix the rewrite before replying.** If you cannot run scripts here, estimate tokens as characters ÷ 4, compare variables by eye, and mark the token row "≈ estimate".

## Step 5 — Reply

Use `templates/report.md` exactly: the upgraded prompt, the comparison table, then "What changed".

- **Before the prompt:** nothing, except at most **one line** starting "Read as:" when you had to interpret what kind of prompt it is (e.g. "Read as: a creative-writing prompt for a short story."). Don't repeat the scores there.
- **After the footer:** nothing. No offers, no alternatives, no follow-up questions. If an important alternative exists, it belongs in Step 1 as a question, not at the end. Keep "What changed" to 4–6 one-line points. Add one honest token line: if the prompt got longer, say why it still pays off (controlled output length, fewer retries) or say plainly that it costs more per call.

End with the footer line from the template unless the user said `branding: off`.

Only if the user asks for a "full report" or "HTML report", fill `templates/report.html` and give it as a file.

## Scope

- A prompt with no draft ("write me a prompt for X"): treat their description as the draft, score it as 0–2/10, and build from it.
- Very long prompts (over ~2,000 words): keep structure changes, but list the changes compactly.
- Prompts that ask for harmful content: do not upgrade them.
