Read as: a premise for a finished short story.

### Upgraded prompt

```text
Write a short story in second person ("you") and present tense, starting from the premise below. Keep its details and mood, and build the story out of them.

<premise>
You wake up in a room that feels entirely familiar, though you cannot remember walking through the door, and there is a heavy envelope sitting on the table with your name written in your own handwriting. Outside the window, the city looks just slightly off—the colors are muted, the street signs are in an alphabet you almost recognize, and people are moving with an urgent, quiet purpose. You know you made a deal to be here, and you know the clock is already ticking, even if you have no idea what you traded away or what happens when time runs out.
</premise>

Requirements:
- Length: about 1,500 words.
- Tone: quiet, uncanny dread, closer to literary speculative fiction than horror. Show the wrongness through small sensory details, not explanation.
- The envelope is opened early, and what's inside drives the plot.
- Make the time limit concrete (a countdown, a deadline, a visible sign) so the stakes stay present.
- By the end, the reader learns what "you" traded away and why. What happens when time runs out can be revealed or strongly implied, but it must land.
- No "it was all a dream" ending and no long explanations.

A good ending feels both surprising and inevitable, and gives new meaning to the familiar room, the handwriting and the almost-recognisable alphabet.

Output only the story, with a title on the first line.
```

### Your prompt vs the upgrade

| Check | Yours | Upgraded |
| --- | :-: | :-: |
| Role and context | 🟡 | ✅ |
| Task clarity | ❌ | ✅ |
| Inputs separated | 🟡 | ✅ |
| Output format | ❌ | ✅ |
| Constraints | ❌ | ✅ |
| Examples | ✅ | ✅ |
| Success criteria | ❌ | ✅ |
| No ambiguity | 🟡 | ✅ |
| No contradictions | ✅ | ✅ |
| Lean | ✅ | ✅ |
| **Tokens** (≈ estimate) | 143 | 377 |
| **Score** | **4.5/10** | **10/10** |

### What changed

- Added a clear task: a second-person, present-tense short story, matching your premise's voice
- Kept your premise word for word inside <premise> tags, so it's treated as the starting point, not as instructions
- Made the envelope, the trade and the deadline each pay off by the end
- Ruled out weak endings ("it was all a dream", long explanations)
- Added a test for a good ending: it must give new meaning to the room, the handwriting and the alphabet
- 🟡 Assumed about 1,500 words and a literary tone; change either if you want something else

**Tokens:** longer prompt (143 → 377), but one clear set of instructions gets the story you want instead of several tries with a bare premise.

<sub>— Prompt Upgrader v1.0.0 · Ship the Skill · shlokbam.in</sub>
