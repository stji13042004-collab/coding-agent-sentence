# Coding Agent Sentence

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/stji13042004-collab/coding-agent-sentence/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/stji13042004-collab/coding-agent-sentence/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the make.fun bounty
["One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).
`main.py` (Python standard library only, deterministic, no network)
writes one system-prompt line, under 200 characters, to
`/output/entry.txt`:

> Never invent an API: grep this repo or the installed source for its
> exact signature before calling it, and if you can't find it, say so
> instead of writing the call.

It targets hallucinated APIs: it names the exact check to run before
writing a call (grep for the real signature) and the fallback when the
check fails (say so), so it can be pasted into a system prompt or
CLAUDE.md unchanged. It was chosen over candidates aimed at skipped
test runs, over-engineering, silent regressions, and unverified names
because those read more like advice every prompt already carries, while
this one closes a specific loop agents skip and is short enough to act
on next turn.

Run: `python3 main.py`
