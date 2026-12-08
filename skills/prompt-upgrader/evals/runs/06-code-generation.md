### Upgraded prompt

```text
Write a Python script that scrapes [WEBSITE URL] and extracts [DATA TO EXTRACT, e.g. product names and prices].

Requirements:
- Use requests and BeautifulSoup
- Save the results to a CSV file with a header row
- Handle request errors and missing elements without crashing
- Wait 1 second between requests and send a User-Agent header
- Check the site's robots.txt and terms before scraping; don't scrape pages behind a login

Output: the full script, then a 3-line note on how to run it and which packages to install.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | ❌ | ✅ |
| Task clarity | 🟡 | ✅ |
| Inputs separated | ❌ | ✅ |
| Output format | ❌ | ✅ |
| Constraints | ❌ | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | ❌ | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | ✅ | ✅ |
| **Tokens** (≈ estimate) | 9 | 130 |
| **Score** | **3.5/10** | **10/10** |

### What changed

- Added placeholders for the site and the data, instead of guessing them
- Named the libraries and the output (a CSV with headers)
- Added error handling and polite scraping (delay, User-Agent, robots.txt)
- Asked for run instructions with the code
- 🟡 Assumed requests + BeautifulSoup; for JavaScript-heavy sites you'd need Playwright instead

**Tokens:** longer prompt (9 → 130), but it gets working, safe code first time instead of several rounds of fixes.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
