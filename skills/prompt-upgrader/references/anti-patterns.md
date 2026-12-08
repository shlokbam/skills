# Anti-patterns — never put these in an upgraded prompt

| Anti-pattern | Why it's bad | Do instead |
| --- | --- | --- |
| "You are a world-class expert with 20 years of experience…" | Adds tokens, rarely changes quality | A short, specific role only when it matters |
| ALL CAPS, "VERY IMPORTANT", "!!!" | Over-weights one rule and makes the model rigid elsewhere | State the rule once and explain why |
| Repeating the same instruction | Wastes tokens; models treat it as noise | Say it once, in the right section |
| "Be detailed" with no target | Unbounded output and cost | A length target (words, bullets, sections) |
| "Think step by step" for simple lookups | Longer, slower, no gain | Use only for reasoning-heavy tasks |
| Invented facts to "fill gaps" | The prompt becomes wrong | A clear `[PLACEHOLDER]` and a 🟡 flag |
| Renamed or "cleaned up" variables | Breaks the code that fills them | Keep every variable exactly as written |
| Threats or bribes ("I'll tip $200") | Unreliable, unprofessional | Clear success criteria |
| Pleasantries ("please", "thank you so much") | Tokens with no effect | Plain instructions |
| Asking for JSON with no field list | Shape changes between calls | Name every field and its type |
