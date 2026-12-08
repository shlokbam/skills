# Prompt Upgrader tests

- `cases.json`: 14 test prompts, each with the rules its reply must pass.
- `runs/`: the skill's replies to each case (`<id>.md`), plus `<id>.questions.md` where it should ask first.
- `run_checks.py`: checks every reply against its rules.

```bash
python3 evals/run_checks.py            # checks evals/runs/
python3 evals/run_checks.py my-runs/   # checks your own replies
```

What is checked: the three reply sections, every variable kept, forbidden phrases removed, placeholders used instead of invented facts, the score improving, token numbers matching `scripts/count_tokens.py`, 4–6 change points, an honest token line, Hindi staying Hindi, the footer present (or absent with `branding: off`), questions asked once and at most 3, and harmful prompts declined.

To re-test after changing the skill: run it on each prompt in `cases.json`, save the replies in a folder with the same file names, and run the checker on that folder.
