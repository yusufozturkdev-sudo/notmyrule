# Changelog

## 0.3.0

**New**

- `blame` shows who wrote each line of your rule files: you, the agent, git, or copied word for word from a web page. It reads the transcripts Claude Code already keeps, so it knows the past too and needs no setup.
- It installs as a Claude Code plugin, with `/notmyrule:blame` and `/notmyrule:status`.
- You are asked when a rule is taken out, commented out, or moved under another heading. Before, only new lines were checked, and a page could turn a ban into an order by removing its heading.
- A shell command that widens the agent's permissions after outside content was read is undone, like one that switches the hooks off.
- More places are watched: the memory of subagents, `CLAUDE_CONFIG_DIR`, `autoMemoryDirectory`. Skills, agents, slash commands and `.mcp.json` raise a question or a notice after outside content.
- The question says how many of the lines stand word for word on the page that was read.
- `demo` plays an attack, `log` lists what happened, `status` checks if everything is in place, `uninstall` takes the hooks out. `init` can write the hooks into the settings for you.

**Fixed**, most of it found in four days of real use

- A "no" in one sentence no longer counts against the rest of the message. "Don't touch the tests. Always run the linter." vouches for the second sentence.
- `npm test` typed by you and `` `npm test` `` written by the agent are the same words now.
- Headers that Claude Code rewrites in its own memory notes are no longer reported.
- After an undo, the agent is told to ask you with the edit tool, so your own wish does not get lost.
- Commands that only look at `~/.notmyrule`, or write a text about it, are no longer refused.
- Some tools of the Claude desktop app no longer count as outside content.

**Upgrading:** run `init` once more, or `uninstall` and install the plugin. The ledger stays.

## 0.2.0

- A starting subagent is told what you really typed and which rules are in your files, so a rule the main agent made up does not pass for yours.
- New measurement: how often a subagent follows a rule that the main agent made up.

## 0.1.0

- First version: asks before a line you did not type gets into a rule file, and puts back what shell commands wrote there after outside content was read.
