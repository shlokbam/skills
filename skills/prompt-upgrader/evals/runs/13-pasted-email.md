Read as: a request to rewrite the pasted email.

### Upgraded prompt

```text
Rewrite the email below so it's clearer and more useful to the team. Keep every fact; don't add new ones.

<email>
Hi team, the release planned for Friday is delayed because QA found two blocking bugs in the payment flow. We'll share a new date once fixes are verified. Sorry for the short notice.
</email>

Requirements:
- A subject line that states the delay.
- Lead with the impact: the Friday release is delayed.
- Then the reason (two blocking bugs in the payment flow) and what happens next (a new date once fixes are verified).
- Under 80 words, calm and professional, no blame.

Output only the subject line and the email.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | ❌ | ✅ |
| Task clarity | ❌ | ✅ |
| Inputs separated | ❌ | ✅ |
| Output format | ❌ | ✅ |
| Constraints | ❌ | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | 🟡 | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | ✅ | ✅ |
| **Tokens** (≈ estimate) | 51 | 158 |
| **Score** | **3.5/10** | **10/10** |

### What changed

- Turned pasted text into a clear task: rewrite the email
- Put the email inside <email> tags so it's treated as input
- Kept every fact and banned new ones
- Set the order: impact first, then reason, then next step
- Added a subject line, an 80-word limit and a calm tone

**Tokens:** longer prompt (51 → 158), but you get a sendable email in one go instead of a vague rewrite.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
