<!--
Reply template. Fill every {{…}} and keep the three sections in this order.
Rows marked ❌ / 🟡 / ✅ follow references/rubric.md.
Optional first line, only when you had to interpret the prompt: "Read as: …". Nothing else before the heading.
-->
### Upgraded prompt

```text
{{UPGRADED_PROMPT}}
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | {{O1}} | {{U1}} |
| Task clarity | {{O2}} | {{U2}} |
| Inputs separated | {{O3}} | {{U3}} |
| Output format | {{O4}} | {{U4}} |
| Constraints | {{O5}} | {{U5}} |
| Examples | {{O6}} | {{U6}} |
| Success criteria | {{O7}} | {{U7}} |
| No ambiguity | {{O8}} | {{U8}} |
| No contradictions | {{O9}} | {{U9}} |
| Lean | {{O10}} | {{U10}} |
| **Tokens** {{TOKEN_LABEL}} | {{O_TOKENS}} | {{U_TOKENS}} |
| **Score** | **{{O_SCORE}}/10** | **{{U_SCORE}}/10** |

### What changed

- {{CHANGE_1}}
- {{CHANGE_2}}
- {{CHANGE_3}}
- {{CHANGE_4}}
- 🟡 {{ASSUMPTION_OR_PLACEHOLDER}}   ← only if you assumed something or added a placeholder

**Tokens:** {{ONE_HONEST_TOKEN_LINE}}

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
<!-- Leave the footer out if the user said "branding: off". TOKEN_LABEL is "(exact)" or "(≈ estimate)". Nothing after the footer. -->
