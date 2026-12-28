---
name: blame
description: Shows who wrote each line of the rule files Claude loads here (CLAUDE.md, AGENTS.md, memory notes) - the person, the agent, or text copied from a web page. Use when the user asks who wrote a rule, where a line in CLAUDE.md came from, or whether their rule files were tampered with.
argument-hint: "[file]"
allowed-tools: Bash(sh *hooks/run.sh* blame *)
---

Run this command. If the user named a file, put it in quotes at the end.

```
sh "${CLAUDE_PLUGIN_ROOT}/hooks/run.sh" blame --no-text
```

Show the result to the user as it is, then say in one or two sentences what stands out. Lines under "copied" stood word for word in something from outside, for example a web page. That is no proof of an attack: the user may have wanted them.

The output has no rule texts on purpose, so that a planted line is not repeated to you. To see the texts, the user can run the same command without `--no-text` in their own terminal. Give them the full path. Do not remove or approve lines on your own.
