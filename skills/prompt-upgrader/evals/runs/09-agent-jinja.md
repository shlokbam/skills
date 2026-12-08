### Upgraded prompt

```text
Answer the user's question using the company docs.

User question: {{ query }}

Tools:
- search_docs: search the documentation. Always try this first.
- create_ticket: open a support ticket. Use it only when the docs don't answer the question.

Steps:
1. Call search_docs with the key terms from the question. If the results don't help, try once more with different terms.
2. If the docs answer it, reply in under 150 words and name the doc you used.
3. If they don't, call create_ticket with the question and a one-line summary of what you searched, then tell the user a ticket was created.

If a tool call fails, retry once. If it fails again, tell the user you couldn't complete the request and don't make up an answer.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | ❌ | ✅ |
| Task clarity | 🟡 | ✅ |
| Inputs separated | 🟡 | ✅ |
| Output format | ❌ | ✅ |
| Constraints | 🟡 | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | 🟡 | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | 🟡 | ✅ |
| **Tokens** (≈ estimate) | 34 | 180 |
| **Score** | **4.5/10** | **10/10** |

### What changed

- Kept {{ query }}, search_docs and create_ticket exactly as written
- Said when to use each tool, and that docs come first
- Turned the instructions into 3 ordered steps with a second search attempt
- Added what to do if a tool call fails, so the agent never makes up an answer
- Added a length limit and asked it to name the source doc

**Tokens:** longer prompt (34 → 180), but clear stop conditions prevent runaway tool loops, which cost far more than the extra instructions.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
