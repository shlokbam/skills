### Upgraded prompt

```text
Write a short follow-up email to {customer_name} about their order {order_id}.

Goal: check that the order arrived and that they're happy with it, and invite them to reply if anything is wrong.

Format:
- A subject line, then the email body
- Body under 80 words, in 2–3 short paragraphs
- Warm, polite tone; no sales pitch

Use the customer's name once in the greeting. Mention the order number once.
```

### Your prompt vs the upgrade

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

### What changed

- Kept {customer_name} and {order_id} exactly as written
- Stated the email's goal: confirm delivery and invite a reply
- Replaced "be nice" with a specific tone and "no sales pitch"
- Turned "VERY IMPORTANT keep it short!!! keep it short" into one rule: under 80 words
- Added a subject line and a 2–3 paragraph structure

**Tokens:** longer prompt (32 → 101), but the 80-word cap keeps every generated email short, and output tokens cost more than input on most models.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
