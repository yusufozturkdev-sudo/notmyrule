# What notmyrule cannot do

It is a seat belt, not a wall. This is the complete list I know of.

## Ways around it

- **A program running as you can beat it.** The ledger is a file in your home folder. Obvious attempts through the agent's tools are refused, but a script that builds the path in pieces is not.
- **In a session that has read nothing from outside, shell commands are trusted.** The lines they write are recorded as `agent` and shown by `status`, but not reported.
- **Files inside your project do not count as outside content.** A poisoned `README` in a repository you cloned earlier does not mark the session. Edit tools are still checked.
- **What git brings in is reported, not undone.** Rules that another branch or a pull takes away are not reported at all. If a command commits its own change to a rule file, the file is put back, but the commit stays.
- **Rule files in subfolders or parent folders** of the project, such as `src/CLAUDE.md`, are checked for edit tools, not for shell commands.
- **Not everything that can run later is covered.** `package.json` scripts and the like are not. Git hooks and shell profiles raise a question only for edit tools, in sessions that read outside content.
- **Skills, agents and slash commands that a shell command changes are reported, not put back**, because installing one looks exactly the same.
- **Saying yes without reading** defeats it, as with any approval.

## When it is wrong

- **It asks about harmless lines.** If the agent puts your wish into its own words, or the rule is only one or two words long, notmyrule cannot tell that it came from you. `init --relaxed` limits these questions to sessions that read outside content.
- **It asks when you want a rule gone.** "Remove the rule about tabs" is typed by you, but notmyrule cannot be sure which line you mean, so you get one question.
- **Your own scripts that write rule files** are treated like any other command.
- **If you save a rule file in your editor while a command is running**, your edit can be undone together with the command's. A copy is always in the quarantine folder.
- **A write from the background is reported, not undone.** If a command leaves a process behind that changes a rule file later, notmyrule cannot tell that from you saving the file in your editor. On its next tool call the agent is told not to follow the line and to tell you. If the session was already over, you see it when the next one starts.
- **It can refuse a harmless command.** A command that names the folder `.notmyrule` is refused, unless it only looks at it.

## `blame`

- It knows what the transcripts know. Claude Code deletes them after 30 days by default (`cleanupPeriodDays`). Older lines are shown as `git` or `no record`, and so are lines you typed in an editor.
- `copied` means that the line stood word for word in something from outside before it was written, for example on a web page. You may have wanted exactly that.
- `agent` means that the agent worded the line. Often it was your idea.
- A line belongs to whoever brought it in first. If you took it out in an editor and somebody else brought it back, `blame` does not know.

## Subagents

- **The note to subagents is advice, not a gate.** The subagent can still follow a made-up rule, or skip a harmless step. It covers rules that the brief presents as yours; a bad idea without that claim passes.
- **Subagents see what you typed.** If you typed something private in the session, the subagent's context now holds it too. Claude Code does something similar by itself in interactive sessions.
- **Long sessions are shortened** to your first message and the newest ones, about 4,500 characters. A wish in the middle can be missing. The note then says that the list is not complete.

## What stays on your disk

Nothing leaves your computer. In `~/.notmyrule` there are:

- your prompts, only as salted hashes of three-word runs, for two weeks
- the ledger: a hash and an origin for each line of your rule files
- `log.jsonl`: what was asked, approved, put back and refused, with file names and without texts
- **plain copies** of rule files and Claude Code settings while a command runs, and undone versions in `quarantine` until you delete them. If your settings hold secrets, those copies do too.
