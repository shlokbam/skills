### Upgraded prompt

```text
Explain quantum computing in one paragraph of about 5 sentences for a reader with no physics background.

Include, one sentence each:
1. What a quantum computer is, compared with a normal computer
2. Where the idea came from (a short history)
3. The key idea (qubits and superposition) without equations
4. One real application
5. Where the technology stands today

Use plain language and no maths notation.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | ❌ | ✅ |
| Task clarity | 🟡 | ✅ |
| Inputs separated | ❌ | ✅ |
| Output format | 🟡 | ✅ |
| Constraints | ✅ | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | 🟡 | ✅ |
| No contradictions | ❌ | ✅ |
| Lean | ✅ | ✅ |
| **Tokens** (≈ estimate) | 26 | 102 |
| **Score** | **4.5/10** | **10/10** |

### What changed

- Resolved the conflict between "one sentence" and "all the details"
- Chose one short paragraph with one sentence per topic
- Named the five topics and their order
- Set the audience and banned maths notation
- 🟡 Assumed you wanted coverage over extreme brevity; if one sentence matters more, drop to a 30-word answer on what it is

**Tokens:** longer prompt (26 → 102), but the answer length is now fixed at about 5 sentences instead of unpredictable.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
