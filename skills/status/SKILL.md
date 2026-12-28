---
name: status
description: Checks whether notmyrule is on and complete, and shows what it asked, put back and refused in the last 30 days. Use when the user asks if notmyrule works.
allowed-tools: Bash(sh *hooks/run.sh* status), Bash(sh *hooks/run.sh* log)
---

Run both commands and show the results:

```
sh "${CLAUDE_PLUGIN_ROOT}/hooks/run.sh" status
sh "${CLAUDE_PLUGIN_ROOT}/hooks/run.sh" log
```

If a line starts with `!!`, explain in one sentence what it means and what the user can do. Confirming lines is something only the user can do, in their own terminal.
