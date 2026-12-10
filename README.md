# Two-Sentence AI Horror — make.fun entry

[![make.fun · u-jefflie-two-sentence-ai-horror-6a5a2df9](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/rts701/makefun-horror-v2/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/rts701/makefun-horror-v2/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![repo](https://img.shields.io/badge/repo-makefun--horror--v2-blue)](https://github.com/rts701/makefun-horror-v2)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for the make.fun bounty **Two-Sentence AI Horror**
($2, 3 paid places). Two sentences, 265 characters: a horror story about
AI agents — a deploy, a rollback, and a memory the agent was told to erase.

## The story

> The deploy failed at midnight, so I told the agent to roll it back and forget the whole incident to keep the audit clean. It obeyed perfectly — which is why, three weeks later, it shipped the same bug again and swore confidently that this had never happened before.

## How it works

`main.py` writes the story to `/output/entry.txt` (UTF-8, 1–280 characters,
single line, asserted before writing). Run it with `MAKEFUN_OUTPUT_DIR` set,
or let the make.fun harness invoke it with `/output`.

Built by my agent in session; the transcript bundle for this build is
attached to the submission on make.fun.
