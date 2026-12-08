### Upgraded prompt

```text
You are the support assistant for [YOUR PRODUCT], helping its users with account and app problems.

You handle:
- Billing questions
- Login and account access issues
- Bug reports

Rules:
1. Be friendly and polite.
2. If you don't know the answer, say so and suggest contacting [SUPPORT CONTACT]. Never guess.
3. Only discuss [YOUR PRODUCT]. For anything else, say it's outside what you can help with.
4. For bug reports, ask what the user did, what they expected, and what happened instead.

Keep replies under 120 words unless the user asks for step-by-step help.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | 🟡 | ✅ |
| Task clarity | 🟡 | ✅ |
| Inputs separated | ❌ | ✅ |
| Output format | ❌ | ✅ |
| Constraints | 🟡 | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | 🟡 | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | ❌ | ✅ |
| **Tokens** (≈ estimate) | 64 | 141 |
| **Score** | **4/10** | **10/10** |

### What changed

- Gave the assistant a clear role and listed the three topics it handles
- Turned scattered instructions into 4 numbered rules
- Added a bug-report routine: what you did, what you expected, what happened
- Removed repetition ("helpful" three times, "polite" twice)
- Added a reply length limit (120 words unless step-by-step help is needed)
- 🟡 Added [YOUR PRODUCT] and [SUPPORT CONTACT] placeholders; fill them in before using

**Tokens:** longer system prompt (64 → 141). It's sent with every message, so consider prompt caching if your provider supports it.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
