# Changelog

All notable changes to Prompt Upgrader. Versions follow [semantic versioning](https://semver.org): fixes bump the last number, new features the middle one.

## 1.0.0 — 2026-12-08

First release.

- Upgrades a prompt in one reply: the upgraded prompt, a side-by-side comparison on 10 checks, and a short report of what changed.
- Asks at most 3 questions, once, and only when needed. Always asks when pasted content has no instruction; never asks just because content is pasted.
- Keeps every variable (`{name}`, `{{ name }}`, `${NAME}`, `[NAME]`, `%s`), checked by script before replying.
- Uses placeholders for unknown facts and never invents them; plain values (not brackets) for defaults it chooses.
- Token counts before and after: exact for OpenAI models with `tiktoken`, labelled estimates otherwise.
- Optional HTML report ("full report") and `branding: off`.
- 14 test cases with an automatic checker.
