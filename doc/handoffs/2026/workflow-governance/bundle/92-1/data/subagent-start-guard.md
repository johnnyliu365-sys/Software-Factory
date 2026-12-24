# Subagent start guard

A ticket of this plugin is a spec bundle: its tests are written before the dispatch, a program proves them red at the base, and the owner confirms a plain read-back whose record names the manifest's digest (spec-bundle.md section 6, spec-bundle-readback.md). The runner's `check` stops a seat that was started without that record. Nothing stops a control seat that starts an implementation seat with a paragraph of its own and no bundle at all. This reference gives the plugin a hook of the agent host, run before the tool that starts a subagent, that refuses such a start in a project that uses spec bundles.

One program does the judging: subagent_start_guard.py, in the scripts folder of this skill, Python 3.11 with the standard library only. It reads the confirmation record through spec_bundle_runner.py beside it (section 5 item 5), so the record has one reader. The host runs it through the hook's command (section 7). It exits `0` when the start may go ahead, `2` when it is refused, which is the exit by which the first host refuses a tool call, and `3` on a usage error.

    python subagent_start_guard.py < <the hook's standard input>

This hook sees the start of a subagent. It does not see what a started seat does, a control seat that writes the code itself, or a person's own session (section 9).

## 1. Where it runs

The hook file of the plugin, hooks/hooks.json, holds one entry for the event before a tool call, `PreToolUse`, whose matcher `Agent|Task` names the tool that starts a subagent; a call of any other tool does not reach this hook. Its command finds a Python 3.11 or later and runs the program with the hook's standard input (section 7). On the first host, version 2.1.332, the hook ran before the start, the tool's name was `Agent`, an exit 2 refused the start and the agent was shown the hook's lines; a start made by a subagent and a start in the background were seen by the same hook (order item 0ap (5) of `REQ-20261120-044`). The name `Task` is in the matcher for an older version of the first host, which is not measured. The second host is not measured (section 8).

## 2. The input

The program reads its standard input whole, as bytes, and decodes it as UTF-8. It must be one JSON object. These members are read; any other member is ignored, `subagent_type`, `description`, `run_in_background` and `agent_id` (present when a subagent makes the start, order item 0ap (5) (e)) among them:

| Member | Type | Use |
| --- | --- | --- |
| `tool_name` | string | `Agent` or `Task`: the start of a subagent, judged below; any other name: the program writes nothing and exits 0 |
| `cwd` | string | the folder the session stands in; made absolute with `os.path.abspath` |
| `tool_input` | object with a string member `prompt` | the whole instruction of the subagent |

An input that is not UTF-8, not JSON or not an object, whose `tool_name` is not a string, or, when the name is `Agent` or `Task`, whose `cwd` is not a string or whose `tool_input` is not an object with a string `prompt`, is the fault `INPUT_UNREADABLE` (section 6), and the start is refused.

## 3. When it applies

The rule applies only in a project that uses spec bundles. Nothing of the project is run, and git is not started.

1. **The top.** The top is the folder `cwd`, or the nearest folder above it, that holds an entry named `.git`, a folder or a file. When no such folder exists, the start is not judged: the program writes nothing and exits 0.
2. **The main worktree.** When the top's `.git` is a file whose first line is `gitdir: ` and a path, the path, with white space at its end removed (a carriage return among it) and taken relative to the top when it is not absolute, names the git folder of a linked worktree. When that folder holds a file `commondir`, its first line, stripped, taken relative to the git folder and normalized with `os.path.normpath`, names the common git folder; when the last segment of that folder is `.git`, case ignored, the folder above it is the main worktree. In every other case the main worktree is the top. This is how git lays out a linked worktree; a slot of worktree-slots.md is one.
3. **The mark.** The project uses spec bundles when its top or its main worktree holds a regular file at a path of the form `doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>/manifest.json`, where `<year>`, `<feature>` and `<ticket-id>-<n>` are each one folder of any name, the last one with or without a hyphen: the place of a bundle (spec-bundle.md section 1). No other mark is needed or read. A project that does not hold one is not judged: the program writes nothing and exits 0. The main worktree counts because a linked worktree whose branch predates the first bundle holds none.

## 4. What a start is

In a project that uses spec bundles, a start is judged by the first of these that holds:

1. **A seat that writes no product code**: the first line of `prompt` is exactly `seat_kind: "<kind>"`, where `<kind>` is one of `ticket-drafting`, `review`, `decision-support` and `search`. The start goes ahead; the program writes nothing and exits 0. The kinds are those of the seats of `doc/runbooks/dispatch-model-profile.md` that write no product code (a seat that drafts a ticket, a review seat of any kind, a seat of the profile `decision-support`) and a search of the host. The line is the control seat's statement: the program does not check what the seat is told to do after it.
2. **Every other start is an implementation dispatch**, and section 5 judges it. So an instruction of free text that tells a seat to change product files, an instruction whose kind line is not on its first line or names a kind outside the list, and an instruction that names no kind at all are each judged as an implementation dispatch.

The lines of `prompt` are the pieces between line feeds, each with one carriage return at its end removed. The type of the subagent is not read: which types a host has and what each may write is not measured, and a project can name a type of its own.

A start made by a subagent is judged by the same rules as a start of the main session: the hook sees it (order item 0ap (5) (e)), and an implementation dispatch made by a subagent needs a confirmed bundle as any other does. Who may start and control other agents is the P0 of `AGENTS.md`, which lets the reviewer orchestrate and forbids it to an implementation owner; the hook cannot tell the two apart, so it does not judge who starts a seat (section 9).

## 5. An implementation dispatch

An implementation dispatch goes ahead only when the first line of its instruction is the first line of the seat instruction of spec-bundle-seat-instruction.md, it names one manifest of the project's bundles and its digest, and the confirmation record of that manifest names the same digest. The rest of the instruction is not read: which ticket the manifest belongs to, and what else the instruction asks, are not judged (section 9). Each item is checked in turn, and the first that fails is the one finding:

1. **The form.** The first line of `prompt` is exactly `ACTION_REQUIRED: "make the acceptance tests of the spec bundle pass"`, the first line of the seat instruction. Otherwise: `NO_BUNDLE the instruction is not the seat instruction of a spec bundle`.
2. **The manifest named.** Exactly one line starts with `manifest:`, and it is `manifest: "<path>"`, where `<path>` is not empty and holds no `"`; exactly one line starts with `manifest_sha256:`, and it is `manifest_sha256: "<sha256>"`, 64 lower-case hex digits. Otherwise: `MANIFEST_NOT_NAMED <reason>`, the first of `no manifest line`, `<n> manifest lines`, `the manifest line is not manifest: "<path>"`, `no manifest_sha256 line`, `<n> manifest_sha256 lines` and `the manifest_sha256 line is not manifest_sha256: "<sha256>"` that holds. So an instruction that names two manifests is refused.
3. **The place.** A path that is not absolute is taken relative to the top; an absolute path is taken as it is. The path, with links and `..` resolved (`os.path.realpath`), must be the place of a bundle's manifest (section 3 item 3) below the top or below the main worktree, each also resolved, compared with `os.path.normcase`. Otherwise: `MANIFEST_OUTSIDE <path as written>`. A path written for a linked worktree whose branch does not hold the bundle names the main worktree's file by its absolute path.
4. **The file and its digest.** The resolved path must be a regular file, else `MANIFEST_MISSING <resolved path>`. The sha256 of its bytes must be the instruction's `manifest_sha256`, else `MANIFEST_DIGEST <instruction's sha256> manifest=<sha256 of the file>`. The manifest is read as bytes and not parsed, so a bundle of schema 1, 2 or 3 is judged alike, as the runner's `check` judges the record for a bundle of any schema.
5. **The confirmation.** The program puts its own folder first on `sys.path`, unless it is there already, imports the module `spec_bundle_runner` from it, as ticket_ownership.py does, and calls its `confirmation_line` with the bundle directory (the folder of the resolved manifest) and the file's sha256: the same function that writes the `CONFIRMATION` line of the runner's `check` (spec-bundle.md sections 5.2 and 6). When it gives `CONFIRMATION OK`, the start goes ahead, and the program writes nothing and exits 0. Otherwise the line it gives is the finding: `CONFIRMATION MISSING <path>`, `CONFIRMATION INVALID <reason>` or `CONFIRMATION MISMATCH <sha256 in the record> manifest=<sha256>`. A runner that cannot be imported from the program's folder, that raises or exits while it is imported, or that has no callable `confirmation_line`, is the fault `RUNNER_MISSING`; an error raised by `confirmation_line`, a record that cannot be read among them, is the fault `UNEXPECTED`.

Each value written on a line has every character that Python's `str.isprintable` refuses written as its `unicode_escape` form, so that a line stays one line.

## 6. Output and exits

With nothing found the program writes nothing and exits 0. A refusal writes three lines on standard error, nothing on standard output, and exits 2:

    subagent start refused: <finding>
    <fix line>
    this check judges the start of a seat only; it does not judge what a started seat does

The fix line of each finding:

| Finding | Fix line |
| --- | --- |
| `NO_BUNDLE` | `fix: write the ticket's spec bundle, show the owner its read-back, record the owner's answer beside the bundle, then start the seat with the seat instruction of spec-bundle-seat-instruction.md; a seat that writes no product code starts with the first line seat_kind: "<kind>", where <kind> is ticket-drafting, review, decision-support or search` |
| `MANIFEST_NOT_NAMED`, `MANIFEST_OUTSIDE`, `MANIFEST_MISSING`, `MANIFEST_DIGEST` | `fix: name one manifest of this project's bundles in the line manifest: "<path>", at doc/handoffs/<year>/<feature>/bundle/<ticket-id>-<n>/manifest.json, and the sha256 of its bytes in the line manifest_sha256: "<sha256>"` |
| `CONFIRMATION MISSING`, `CONFIRMATION INVALID`, `CONFIRMATION MISMATCH` | `fix: show the owner the read-back of this bundle with spec_bundle_readback.py show, record the owner's answer with spec_bundle_readback.py record, then start the seat again` |

A **fault** writes, in place of the finding and its fix line:

    subagent start refused: CHECK_FAULT <reason> <detail>
    fix: the check could not judge the start, so it refuses it; tell the user the line above
    this check judges the start of a seat only; it does not judge what a started seat does

The reasons are `INPUT_UNREADABLE` (section 2), `RUNNER_MISSING` (section 5 item 5) and `UNEXPECTED`, any other error, a file that cannot be read among them, with its type and message. A fault refuses: a check that passes when it gets no answer is no guard.

A **usage error**, any argument, writes one line `usage: subagent_start_guard.py < hook-input.json` on standard error, nothing on standard output, and exits 3 without reading its input. Under the hook's command an exit 3 is a refusal (section 7).

Every line is written as UTF-8 and ends in a line feed.

## 7. The hook entry and its command

The entry in hooks/hooks.json is the second entry of the `PreToolUse` list, after the entry of git-command-guard.md, which does not change, and so does nothing else of the file:

    {
      "matcher": "Agent|Task",
      "hooks": [
        {
          "type": "command",
          "command": "<the command below>",
          "timeout": 10,
          "onFailure": "block"
        }
      ]
    }

The command, one line in the file:

    input=$(cat); check="${CLAUDE_PLUGIN_ROOT}/skills/johnny-project-takeover/scripts/subagent_start_guard.py"; [ -f "$check" ] || { echo "subagent start refused: the check $check is missing" >&2; exit 2; }; for p in "py -3" python3 python; do if $p -I -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)" </dev/null >/dev/null 2>&1; then printf '%s' "$input" | $p -I -X utf8 "$check"; s=$?; [ "$s" = 0 ] && exit 0; [ "$s" = 2 ] || echo "subagent start refused: the check failed (exit $s)" >&2; exit 2; fi; done; echo "subagent start refused: no Python 3.11 or later (tried py -3, python3, python)" >&2; exit 2

1. **The program** is found in the plugin's folder, which the first host gives in `CLAUDE_PLUGIN_ROOT` and the second host wrote into the command of the SessionStart hook in place of `${CLAUDE_PLUGIN_ROOT}` (section 8), as git-command-guard.md section 7 finds its own. A missing program refuses with its own line.
2. **Python** is the first of `py -3`, `python3` and `python` that runs and reports 3.11 or later, `py -3` first because a `python3` of Windows can be a stub that costs time and fails. None refuses with its own line. The program exits 0 (the start goes ahead) or 2 (refused, its lines already written); any other exit refuses with the line `subagent start refused: the check failed (exit <n>)`.
3. **There is no first step that skips Python.** Whether the start is judged depends on the folder, which only the program reads, so every start of a subagent starts Python, in every folder.
4. **When the command itself fails** (its shell cannot start, or it runs past the time limit), the field `onFailure` with `block` makes the first host refuse the start: measured on version 2.1.332 with a program that does not exist (order item 0ap (5) (d)), and for a time-out on the hook before a shell command (order item 0am (3) (e)). Without the field, or on a host or a version that does not honour it, such a failure lets the start go ahead and the agent is told nothing (order items 0n (1) and 0am (3) (c)); the wrapper of items 1 and 2 still refuses every failure that happens after the shell has started.
5. **The time limit** is 10 seconds. The program starts Python and reads a few files, and, for an implementation dispatch, imports the runner and reads the manifest and the record; it starts no other program. The times measured on this host are in the leaf of ticket 92, decision 5.
6. **What failing closed costs.** Where the check cannot run (no Python 3.11 or later, the program missing, a host that gives the plugin's folder neither in the command nor in `CLAUDE_PLUGIN_ROOT`, a host that starts the command through a shell that is not POSIX and refuses on failure, or a host or a version whose input is not the input of section 2, which is the fault `INPUT_UNREADABLE` before any folder is read), no subagent of any kind is started, in any folder, by the main session or by a subagent. The agent cannot get out by itself: the user installs Python 3.11 or later, or updates the plugin, or removes the plugin with the commands of README section 3 or 4 until the cause is fixed, and reports the line the agent showed.

## 8. The two hosts

- **The first host** (measured on version 2.1.332, order item 0ap (5)): the hook before a tool call fires for the tool that starts a subagent, named `Agent`, and its input holds the whole instruction in `prompt`; an exit 2 refuses the start and the agent reads the hook's lines; an instruction that the hook lets through is started; with `onFailure` set to `block` a hook whose program does not exist refuses the start; a subagent's start carries `agent_id`; a start in the background is seen the same way. The keys of the input other than those of section 2, the matcher `Agent|Task` and the three lines on standard error are the control plane's record of the same sessions, not that row's. An older version is not measured: whether its tool is named `Task`, and whether it honours `onFailure`.
- **The second host** (not measured): whether it has a tool that starts a subagent, its name, whether a plugin's hook sees that tool, what its input holds and whether it honours `timeout` and `onFailure` are not known. Its SessionStart hook did write the plugin's folder in place of `${CLAUDE_PLUGIN_ROOT}` (an owner finding of 2026-11-26 in `REQ-20261103-043`), and it runs a plugin's hook only after the user has trusted it, again after each change (git-command-guard.md section 8). Until it is verified, a start of a subagent on the second host may go ahead unjudged.

## 9. Not held here

- **A way round the kind line.** A control seat can start a seat whose first line declares a kind of section 4 item 1 and tell it to write product code, or to "also fix what it finds". The program does not judge what an instruction asks after its first line. The review of the seat's work, the runner's `check`, the boundary gate and CI are the guard for the code that seat writes.
- **A way round with any confirmed bundle.** An instruction whose first line is that of the seat instruction and that names any manifest of the project whose record names its digest goes ahead, whatever ticket that bundle belongs to, however old it is, and whatever else the instruction asks. A seat that follows the seat instruction then meets the runner's `check`, which refuses a worktree that is not at the bundle's base and branch; an instruction that asks for other work is not judged here.
- **Who starts a seat.** A subagent that starts a seat is judged as the main session is (section 4). The hook does not stop a subagent, an implementation seat among them, from starting another agent, which the P0 of `AGENTS.md` forbids to an implementation owner.
- **A way round the folder.** A start whose `cwd` is outside the project is not judged. Whether the host gives in `cwd` the folder the session started in or the folder a shell command of the agent moved to is not measured; if it is the latter, a control seat can move out of the project before it starts a seat.
- **A project before its first bundle**, and a project whose bundles stand anywhere other than the place of section 3 item 3, is not judged.
- **A control seat that writes the code itself** starts no subagent and is not seen by this hook. The P0 of `AGENTS.md`, the review and git's own hooks are the guard.
- **What a started seat does** is not checked here: the runner's `check`, `install` and `red`, the boundary gate and the review judge that.
- **A record that is forged**: the record is a file of the repository; this check, as the runner's, stops a dispatch whose read-back was forgotten or skipped, not one whose record was written without the owner (spec-bundle.md section 6).
- **A person** starting a seat in a session of their own is not stopped; neither is a script or a program that starts an agent host.
- **The second host** is not verified (section 8), and on a host or a version without `onFailure` a time-out or a failed start of the shell lets the start go ahead (section 7 item 4).
