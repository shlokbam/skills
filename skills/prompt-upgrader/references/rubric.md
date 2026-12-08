# Rubric — 10 checks

Score each check ✅ (1), 🟡 (0.5) or ❌ (0). Total = score out of 10. Use the same bar every time.

| # | Check | ✅ | 🟡 | ❌ |
| --- | --- | --- | --- | --- |
| 1 | **Role and context** | States who the model is acting as or the situation, and why the task exists | Some context, but the model has to guess the situation | No context at all |
| 2 | **Task clarity** | One clear goal, stated as an instruction near the top | Goal present but buried, or two goals mixed | The model must guess the goal |
| 3 | **Inputs separated** | Inputs (text, data, variables) are clearly delimited from instructions (tags, quotes, headings) | Inputs present but mixed into the instructions | Inputs and instructions run together, or the input is missing |
| 4 | **Output format** | Format, structure and length are specified | Partly specified (e.g. "short") | Not specified |
| 5 | **Constraints** | Scope, tone and must / must-not rules that matter are stated | Some constraints, important ones missing | None, where the task clearly needs them |
| 6 | **Examples** | Examples given where the format or style is hard to describe, or genuinely not needed | An example that doesn't match the task | Examples clearly needed but absent |
| 7 | **Success criteria** | Says what a good answer must achieve or include | Vague quality words only ("good", "detailed") | Nothing |
| 8 | **No ambiguity** | Terms are defined; no vague words that change the output | One or two vague terms | Several vague terms or undefined jargon |
| 9 | **No contradictions** | All instructions agree | Minor tension (e.g. "brief" + "cover everything") | Instructions that cannot both be followed |
| 10 | **Lean** | No filler, repetition or pleasantries that add nothing | Some filler | Mostly filler or repeated instructions |

## Notes

- Check 6: a simple task with a defined format does not need examples. Score ✅.
- Check 9: a prompt with no instructions to conflict scores ✅, not ❌.
- The upgraded prompt is scored with the same rubric. Never award ✅ for something the upgrade only claims to do.
