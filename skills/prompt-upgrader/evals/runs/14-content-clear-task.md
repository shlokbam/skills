### Upgraded prompt

```text
Translate the text below into Hindi for customers of an online shop.

<text>
Your order has been shipped and will arrive in 3-5 business days. Track it with the link in your account.
</text>

Rules:
- Use simple, polite everyday Hindi in Devanagari script.
- Keep numbers as digits (3-5).
- Keep common app words people use in English, such as "order" and "account", if they read more naturally (ऑर्डर, अकाउंट).

Output only the translation.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | ❌ | ✅ |
| Task clarity | ✅ | ✅ |
| Inputs separated | 🟡 | ✅ |
| Output format | ❌ | ✅ |
| Constraints | ❌ | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | 🟡 | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | ✅ | ✅ |
| **Tokens** (≈ estimate) | 32 | 115 |
| **Score** | **5/10** | **10/10** |

### What changed

- Put the text inside <text> tags, separate from the instruction
- Named the audience (shop customers) and the register (simple, polite Hindi)
- Kept numbers as digits so delivery times stay exact
- Allowed common English app words where they read more naturally
- Asked for the translation only, with no notes

**Tokens:** longer prompt (32 → 115), but the translation comes back in the right register first time, with no extra notes to delete.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
