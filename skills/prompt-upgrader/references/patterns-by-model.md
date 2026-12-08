# Patterns by model and by where the prompt runs

## By where it runs

| Where | Shape of the upgraded prompt |
| --- | --- |
| **Chat (one-off)** | Short. Context in one or two lines, the task, the output format. No role theatre. |
| **App system prompt** | Role and audience → what the assistant does and doesn't do → rules (numbered) → output format → how to handle edge cases (off-topic, missing info, unsafe requests). |
| **API call in code** | Fixed instructions first, the variable input clearly delimited after them, a strict output format (JSON with field names and types). No greetings, no "explain your reasoning" unless the code reads it. |
| **Agent instructions** | Goal → tools and when to use each → step order → stop conditions → what to return. Tell it what to do when a tool fails. |

## By model family

| Model | What works best |
| --- | --- |
| **Claude** | Wrap inputs and sections in XML tags (`<context>`, `<document>`, `<instructions>`, `<output_format>`). Be direct; explain *why* a rule exists. Long documents go before the question. |
| **GPT** | Markdown headings or `###` sections, or XML tags; both work. For JSON, name every field and type; for strict JSON prefer the API's structured-output setting and say so. |
| **Gemini** | Clear labelled sections; put the task and format near the end after long context. Give examples for format-heavy tasks. |
| **Open-source / local** | Shorter and more explicit. Fewer nested rules. One example of the output helps a lot. |
| **Not sure** | Model-neutral: plain headings, numbered rules, an explicit output format. |

## Useful building blocks

- **Role line:** "You are a [role] helping [audience] with [goal]." Only when it changes the answer.
- **Delimited input:** `<input>{variable}</input>` or `"""{variable}"""`.
- **Output format:** name the structure, length and any fields: "Reply in 3 bullet points, max 20 words each."
- **Missing information:** "If the input doesn't contain X, say so instead of guessing."
- **Length control:** a word or bullet limit is the cheapest way to cut output tokens.
