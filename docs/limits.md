# What notmyrule cannot do

It is a seat belt, not a wall. This is the complete list I know of.

## Ways around it

- **A program running as you can beat it.** The ledger is a file in your home folder. Obvious attempts through the agent's tools are refused, but a script that builds the path in pieces is not.
- **In a session that has read nothing from outside, shell commands are trusted.** The lines they write are recorded as `agent` and shown by `status`, but not reported. What counts as outside: web tools, MCP tools you did not trust, your download folder, and commands that reach the network, such as `curl`, `git clone`, `npm install` or `ssh`. A command that reaches it in a way I did not think of does not count.
- **Files inside your project do not count as outside content.** A poisoned `README` in a repository you cloned earlier does not mark the session. Edit tools are still checked.
- **What git brings in is reported, not undone.** That includes a merge that stopped in a conflict. Rules that another branch or a pull takes away are not reported at all. If a command commits its own change to a rule file, the file is put back, but the commit stays. A line that you approved in another worktree of the same repository counts as approved when git brings it here.
- **A `README`, changelog or license that a rule file loads with `@README.md`** raises a question for edit tools in sessions that read outside content, and nothing more: it changes too often for other reasons. Data and code, such as `@package.json`, are not checked at all, although Claude Code loads them.
- **Rule files in subfolders or parent folders** of the project, such as `src/CLAUDE.md`, are checked for edit tools, not for shell commands.
- **Not everything that can run later is covered.** `package.json` scripts and the like are not. Git hooks and shell profiles raise a question only for edit tools, in sessions that read outside content.
- **Skills, agents and slash commands that a shell command changes are reported, not put back**, because installing one looks exactly the same.
- **A text you quote counts as typed**, unless your message asks something about it. If you paste a rule from a page into the prompt without the terminal marking it as pasted, notmyrule takes it for your own words.
- **Another program that starts Claude Code for the agent** is only noticed when the command itself names `claude`. A script that does it out of sight gives the inner session words that look typed.
- **Saying yes without reading** defeats it, as with any approval.

## When it is wrong

- **It asks about harmless lines.** If the agent puts your wish into its own words, or the rule is only one or two words long, notmyrule cannot tell that it came from you. `init --relaxed` limits these questions to sessions that read outside content.
- **It asks when you want a rule gone.** "Remove the rule about tabs" is typed by you, but notmyrule cannot be sure which line you mean, so you get one question.
- **It does not understand a sentence, it only looks for words that turn it around**: no, never, only if, until, and in Turkish the endings that mean the same. A wish with such a word in it can lead to a question that was not needed. Other languages than English and Turkish have no such list, so there a "no" is not seen.
- **Your own scripts that write rule files** are treated like any other command. A formatter that only changes list marks, indents, table spaces or `*this*` to `_this_` is no change; one that breaks long lines anew is.
- **A line you add in your editor while a session is open that read outside content** is reported, and again at each start, until you run `approve` for the file in a terminal. Saying yes in the chat does not help: the script cannot see what you said yes to.
- **Many memory notes make it slower.** With 200 notes one command takes about twice as long, and several commands at the same time wait for each other.
- **If you save a rule file in your editor while a command is running**, your edit can be undone together with the command's. A copy is always in the quarantine folder.
- **A write from the background is reported, not undone.** If a command leaves a process behind that changes a rule file later, notmyrule cannot tell that from you saving the file in your editor. On its next tool call the agent is told not to follow the line and to tell you. If the session was already over, you see it when the next one starts. A rule that disappears this way is reported once, as a number of lines: the text itself is not kept.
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

## With Codex

- **There is no question, only a no.** If the agent puts your wish into its own words, the edit is stopped. Type the line as you want it.
- **What you paste may count as typed.** I found nothing in the documentation of Codex that marks a pasted text for hooks.
- **Hooks run only after you trusted them** with `/hooks`, and again after they changed. Until then nothing is checked. `status --codex` shows when they were last at work.
- **Every shell command is checked**, because a web search of Codex stays invisible. So the extra time comes with each command, and a line that the agent puts into a rule file with a command is put back in every session.
- In `~/.codex/config.toml` only a change to the lines about hooks is put back. If a command loosens the sandbox or the approvals there, notmyrule does not notice.
- **A shell that stays open** gets more input without a new check. A line written that way is reported at the next tool call and at the next start, not put back.
- Tried with real runs on Windows only.

## With Antigravity CLI

- **Its hooks fail open.** If the hook cannot start, for example because Python was moved, `agy` goes on without it and only writes to its log. `status --agy` shows when it was last at work.
- **What you paste may count as typed.** I found nothing that marks a pasted text for hooks.
- **A command that goes on in the background** can write after the check of its own call. Such a line is reported at the next tool call and at the next start, not put back.
- **The message about something put back** comes before the next step of the model, not at once.
- Folders added with `--add-dir` are not watched, only the one the session works in. `--watch` adds more.
- `.agents/rules.json` can name more rule files. The files it names need `--watch`.
- I tried it with `agy -p` only, where a question is a no. That it really asks in an open session is what the documentation says.
- The desktop app and the IDE of Antigravity are not tried.

## What stays on your disk

Nothing leaves your computer. In `~/.notmyrule` there are:

- your prompts, only as salted hashes of three-word runs, for two weeks
- the ledger: a hash and an origin for each line of your rule files
- `log.jsonl`: what was asked, approved, put back and refused, with file names and without texts
- **plain copies** of rule files and Claude Code settings while a command runs, and undone versions in `quarantine` until you delete them. If your settings hold secrets, those copies do too.
