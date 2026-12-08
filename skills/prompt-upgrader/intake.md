# Intake questions

Ask **only** the questions whose answer you can't work out from the prompt. One round, at most 3, all in one message. Offer choices so the user can answer in a word.

| # | Ask when | Question | Choices |
| --- | --- | --- | --- |
| 0 | The prompt has content but no instruction, or could mean very different tasks | What should the AI do with this? | Write a finished piece (story, essay…) · Play it interactively · Continue it · Analyse or summarise it · Something else |
| 1 | You can't tell where the prompt runs | Where will you use this prompt? | Chat (one-off) · App system prompt · API call in code · Agent instructions |
| 2 | The expected output is unclear | What should the answer look like? | Short answer · Detailed explanation · JSON · Table · List · Code |
| 3 | Some parts look deliberate (exact wording, variables, legal text) | Is there anything that must stay exactly as it is? | Free text, or "no" |

Optional, only when the target model clearly matters and isn't mentioned:

| 4 | Model-specific formatting would change the rewrite | Which model will run it? | Claude · GPT · Gemini · Open-source / local · Not sure |

## Assumptions when the user skips

- Where: chat (one-off).
- Output: the most natural format for the task, kept short.
- Must stay: every variable and any quoted text.
- Model: model-neutral structure (headings and clear sections), with XML tags only if the model is Claude.

Flag each assumption with 🟡 in "What changed".
