### Upgraded prompt

```text
You are a senior Python reviewer helping a junior developer.

Review the function inside <code> tags for bugs, readability and performance.

<code>
{code}
</code>

Reply with:
1. Bugs (each with the line and a fix)
2. Readability issues (max 3)
3. Performance issues (max 3)

Order each section from most to least important. If a section has nothing, write "None". Keep the whole review under 200 words.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | ✅ | ✅ |
| Task clarity | ✅ | ✅ |
| Inputs separated | ✅ | ✅ |
| Output format | ✅ | ✅ |
| Constraints | ✅ | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ✅ | ✅ |
| No ambiguity | ✅ | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | ✅ | ✅ |
| **Tokens** (≈ estimate) | 88 | 101 |
| **Score** | **10/10** | **10/10** |

### What changed

- Your prompt was already strong: clear role, delimited input, fixed format and a length limit
- Added one line: order each section from most to least important
- Kept {code} and the <code> tags exactly as they were
- No other changes; more structure would only add tokens

**Tokens:** small increase (88 → 101) for the ordering rule; everything else already worked.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
