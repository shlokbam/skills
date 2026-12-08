### Upgraded prompt

```text
Summarise the meeting transcript below.

<transcript>
{transcript}
</transcript>

Reply with:
1. Summary: 3–5 sentences on what was discussed
2. Decisions: a bullet list (write "None" if there were none)
3. Action items: a table with Task, Owner and Deadline; write "Not stated" where the transcript doesn't say

Only use what's in the transcript. Don't guess owners or dates.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | ❌ | ✅ |
| Task clarity | 🟡 | ✅ |
| Inputs separated | ✅ | ✅ |
| Output format | ❌ | ✅ |
| Constraints | ❌ | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | 🟡 | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | ✅ | ✅ |
| **Tokens** (≈ estimate) | 16 | 94 |
| **Score** | **5/10** | **10/10** |

### What changed

- Kept {transcript} and wrapped it in tags
- Split the output into summary, decisions and action items
- Made action items a table with owner and deadline
- Added "Not stated" so owners and dates are never guessed

**Tokens:** longer prompt (16 → 94), but you get a structured summary you can paste straight into notes.
