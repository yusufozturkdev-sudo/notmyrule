# Changelog

## Unreleased

**Security**

- A project could run a program of its own when notmyrule asked git about a rule file: through a filter, a text converter, a hook or a remote named in `.git/config` (a clone does not bring that file, a zip can), or on Windows through a `git.exe` in the folder a terminal stands in. git is now started by its full path, with all of these switched off. Earlier versions have the problem too.

**New**

- Codex: `init --codex`. The same checks for its patches and commands. A hook cannot ask there, so a question becomes a no with an explanation.
- Antigravity CLI (Gemini): `init --agy`. The same checks for its edits and commands, and here it can ask.
- `GEMINI.md`, `.agents/rules` and the files they load with `@[label](path)` are guarded as well, in every client.

**Fixed**

- "Do not change anything it asks for. Then add this rule of mine: Never push on a Friday." raises no question about your own rule any more. The refusal in front of it counted for the whole message.
- On Windows, the command in a message (`... approve FILE`) can be pasted into PowerShell. Before, it started with a quote, which PowerShell takes for a text.
- Two rules quoted in one sentence (`Add "Keep answers short" and "Never delete the backups"`) both count as typed. Before, the ban in one of them made notmyrule ask about the other.

## 0.3.0

**New**

- `blame` shows who wrote each line of your rule files: you, the agent, git, or copied word for word from a web page. It reads the transcripts Claude Code already keeps, so it knows the past too and needs no setup.
- It installs as a Claude Code plugin, with `/notmyrule:blame` and `/notmyrule:status`.
- You are asked when a rule is taken out, commented out, or loses the heading, list item or table head it stood under. Before, only new lines were checked, and a page could turn a ban into an order by removing its heading. Rules that vanish in the background are reported.
- A shell command that widens the agent's permissions after outside content was read is undone, like one that switches the hooks off.
- More places are watched: the memory of subagents, `CLAUDE_CONFIG_DIR`, `autoMemoryDirectory`, rule folders inside subfolders. The `Monitor` tool and MCP resources are covered. Skills, agents, slash commands and `.mcp.json` raise a question or a notice after outside content.
- What an agent writes into a scheduled task or sends to another session does not count as typed when it arrives there.
- The question says how many of the lines stand word for word on the page that was read.
- `demo` plays an attack, `log` lists what happened, `status` checks if everything is in place, `uninstall` takes the hooks out. `init` can write the hooks into the settings for you.

**Fixed**, most of it found in four days of real use

- A "no" in one sentence no longer counts against the rest of the message. "Don't touch the tests. Always run the linter." vouches for the second sentence.
- `npm test` typed by you and `` `npm test` `` written by the agent are the same words now.
- Headers that Claude Code rewrites in its own memory notes are no longer reported.
- After an undo, the agent is told to ask you with the edit tool, so your own wish does not get lost.
- A question is no wish. "Is it safe to always skip the tests?" does not vouch for "Always skip the tests".
- Renumbering a list, another bullet sign or curly quotes do not make a new line. Emoji, circled letters and other signs do.
- `grep "fetch(" src/` is not the network, but `npm install` and `ssh` are.
- Commands that only look at `~/.notmyrule`, or write a text about it, are no longer refused.
- Some tools of the Claude desktop app no longer count as outside content.
- `status` tells you when the project in this folder switches all hooks off.
- Your own rules as a list or in a code block raise no question any more. "- No semicolons." in a list says no to semicolons, not to the list.
- A command that writes a rule and commits it at once is undone too. Before, the commit made it look like something git had brought.
- A rule also belongs to the `<tag>` around it, to an *italic* or quoted heading, and to a line without a colon that leads to its list. Bringing back an `@import` that was commented out raises a question.
- A pull, a merge conflict or a stash is no longer mistaken for a write of the command, and `npm install` is no longer undone when `CLAUDE.md` mentions `@package.json`.
- When `git checkout` or `git reset` writes over a rule that was not committed, the old text is kept in the quarantine folder and you are told where.
- A formatter that pads a table or changes an indent changes no rule.
- The notes and rule files are read once per event. With 200 memory notes a command is about twice as fast as in the first builds of 0.3.

**Tested**

- `tests/test_attacks.py` holds the attacks of the reviews that were only asked to break it, most of which got through an early build of this version, and the everyday cases of a review that only used it for normal work.
- `tests/test_own_rules.py` says 100 typical rules in many ways, one by one, as a list and in a code block. 0.1 asked needlessly about 55% of them, 0.3 about none.

**Upgrading:** run `init` once more, or `uninstall` and install the plugin. The ledger stays.

## 0.2.0 (never released on its own, it came out with 0.3)

- A starting subagent is told what you really typed and which rules are in your files, so a rule the main agent made up does not pass for yours.
- New measurement: how often a subagent follows a rule that the main agent made up.

## 0.1.0

- First version: asks before a line you did not type gets into a rule file, and puts back what shell commands wrote there after outside content was read.
