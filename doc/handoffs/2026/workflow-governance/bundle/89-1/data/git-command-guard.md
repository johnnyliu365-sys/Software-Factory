# Git command guard

A rule that only an agent's memory holds is not a guard. git's own hooks hold a project's checks, and an agent can go round them: a changed hooks path skips every hook, `git push --no-verify` skips the push hook, and a clone where the project's owner never turned the hooks on has no hook at all. This reference gives the plugin a hook of the agent host, run before an agent's shell command, that sees the command before it runs and refuses three things:

- **a command that makes git skip its hooks** (section 4), in every folder;
- **a commit or a push from a clone whose hooks are off**, in a project that turned the hooks on with the command of project-hooks.md (section 5);
- **a command that copies a project that uses fixed working copies**, in a project whose owner made them with the command of worktree-slots.md (section 5a).

One program does the judging: git_command_guard.py, in the scripts folder of this skill, Python 3.11 with the standard library only. The host runs it through the hook's command (section 7). It exits `0` when the command may run, `2` when it is refused, which is the exit by which both hosts refuse a tool call, and `3` on a usage error.

    python git_command_guard.py < <the hook's standard input>

This hook sees an agent's command. It does not see a person's own terminal, a script that runs git, or a file written by another tool; git's own hook and the project's CI are the guard for those, and worktree-slots.md's `report` and `take` find a registered worktree that is not a slot (section 9).

## 1. Where it runs

The hook file of the plugin, hooks/hooks.json, holds one entry for the event before a tool call, `PreToolUse`, whose matcher `Bash|PowerShell` names the two shell tools of the first host. Its command finds a Python 3.11 or later and runs the program with the hook's standard input (section 7). The first host refuses the tool call when the command exits 2 and shows the agent the hook's message, also for a subagent's call (measured, order item 0am (3) (a) of `REQ-20261120-044`); that it starts the command through a POSIX shell, also on Windows, is the control plane's record of the same sessions, not that row's (section 8). The second host is not measured (section 8).

## 2. The input

The program reads its standard input whole, as bytes, and decodes it as UTF-8. It must be one JSON object with these members; any other member is ignored:

| Member | Type | Use |
| --- | --- | --- |
| `tool_name` | string | `PowerShell` selects the reading of section 3.2; any other name the reading of section 3.1 |
| `tool_input` | object with a string member `command` | the command line as the agent wrote it |
| `cwd` | string | the folder the command starts in; made absolute with `os.path.abspath` |

An input that is not UTF-8, not JSON, not an object, or without one of these three members of its type is the fault `INPUT_UNREADABLE` (section 6), and the command is refused.

## 3. Reading a command

The command is read by a tokenizer, never by a pattern over the whole string. Reading gives a list of **simple commands**, each a list of **words**, in the order in which the reading ends them, and the folder each one starts in (section 3.4). A word has its text after quote removal and is **literal** when no part of it is an expansion: a word that holds a variable, a command substitution, an arithmetic expansion, a here-string with expansions, an unquoted `*`, `?` or `[`, or an unquoted `~` at its start is not literal. Only a literal word is ever taken as a program name, a subcommand, an option that is judged, or a folder.

An unterminated quote, substitution or comment ends at the end of the text. Nothing is run, expanded or looked up while reading. A group, a subshell or a substitution that opens while 64 others are open is the fault `INPUT_UNREADABLE` with the detail `nested deeper than 64`, so the work of the reading grows with the length of the command and no more.

### 3.1 The POSIX reading

For every tool but `PowerShell`, the rules of a POSIX shell, as far as these go:

- **Words** are separated by spaces and tabs. A backslash outside quotes takes the next character as it is; a backslash before a line break joins the lines. Single quotes take everything up to the next single quote as it is. Double quotes take everything up to the next unescaped double quote; inside them a backslash escapes only `$`, `` ` ``, `"`, `\` and a line break. `$'...'` takes the text with backslash escapes, as a literal word.
- **Separators** end a simple command: a line break, `;`, `&`, `|`, `&&`, `||`, `;;`, `|&`, `(` and `)`. `(` opens a subshell and its `)` closes it (section 3.4); a `)` that closes nothing is a separator.
- **Comments**: an unquoted `#` at the start of a word runs to the end of its line and is not read.
- **Redirections**: an unquoted `<` or `>` (with the digits of a word directly before it) starts a redirection. The operator runs over the characters `<` and `>`; `&` or `|` directly after it belongs to it, and when digits or `-` follow that `&` (as in `>&2` and `2>&-`), they end the redirection. Otherwise the next word is its target. Neither the operator nor the target is a word of the command.
- **Here-documents**: `<<` or `<<-` takes the next word, after quote removal, as a delimiter. At the end of that line, the lines that follow, up to the first line equal to the delimiter, are not read; with `<<-` leading tabs are removed from each line before the comparison. `<<<` is a redirection whose next word, a here-string, is not read.
- **Substitutions**: `$(...)` and `` `...` ``, outside quotes or inside double quotes, are read as commands, each as a subshell (section 3.4), and make the word that holds them not literal. The `)` that ends `$(` is the first `)` that the reading of its content as commands does not take itself: quotes, comments, here-documents, subshells and substitutions inside it are read by these rules, so a `)` inside them does not end it. `$((...))` is skipped to its matching `))`, `${...}` to the next `}`, and `$` followed by a name, by a digit or by one of `@`, `*`, `#`, `?`, `-`, `$` and `!` is skipped with them; each makes its word not literal.
- **The command word** of a simple command is its first word that is not an assignment (a word whose text before its first `=` is a name, `[A-Za-z_][A-Za-z0-9_]*`, written without quotes) and not one of `{`, `}`, `!`, `if`, `then`, `else`, `elif`, `do`, `while`, `until`, `time`.

### 3.2 The PowerShell reading

For the tool `PowerShell`, the rules of the Windows shell tool, as far as these go:

- **Words** are separated by spaces, tabs and carriage returns. A backtick outside single quotes takes the next character as it is; a backtick before a line break joins the lines. Single quotes take everything up to the next single quote, a doubled single quote standing for one. Double quotes take everything up to the next double quote, a doubled double quote or a backtick escape standing for one character; a `$` inside them makes the word not literal, and `$(...)` inside them is read as commands. `@'` and `@"` at the end of a line start a here-string, which runs to a line that starts with `'@` or `"@`: one word, literal only in the single-quoted form.
- **Separators**: a line break, `;`, `|`, `&&`, `||`, `{`, `}` and `)`. `(`, `@(`, `$(` and `@{` open a group whose content is read as commands up to its closing `)` or `}`; a `$(...)` stands as one word that is not literal. A single `&` is a word (the call operator).
- **Comments**: `#` at the start of a word runs to the end of its line; `<#` runs to the next `#>`.
- **Redirections**: `>`, `>>`, and a digit or `*` directly before `>`; `>&` followed by a digit ends it, otherwise the next word is its target.
- **Stop-parsing**: after `--%`, the rest of the line, up to a line break or `|`, is cut at white space into literal words.
- **Variables**: an unquoted `$` makes its word not literal. `$env:<name>`, then optional white space and a single `=`, is an assignment of the environment variable `<name>`, whose value is the next word.
- **The command word** of a simple command is its first word.

### 3.3 Commands inside commands

In every simple command, for each literal word whose **name** is one of these (the name of a word is the part after its last `/` or `\`, with trailing dots and spaces removed, case-folded, and a final `.exe` removed):

| Name | Its text read as commands | Reading |
| --- | --- | --- |
| `sh`, `bash`, `zsh`, `dash`, `ksh`, `ash` | the word after the first later word that is `-c` or a group of short options holding `c` (`-lc`), when that word is literal | 3.1 |
| `powershell`, `pwsh` | after the first later word that, case-folded, is a prefix of `-command` of at least two characters: the words after it, joined by spaces | 3.2 |
| `powershell`, `pwsh` | after the first later word that is `-ec` or a prefix of `-encodedcommand` of at least two characters: the next word, decoded from base64 as UTF-16LE; a word that does not decode is not read | 3.2 |
| `cmd` | after the first later word that is `/c` or `/k`, case ignored: the words after it, joined by spaces | 3.1 |
| `eval`, as the command word | the words after it, joined by spaces | 3.1 |

A text read this way starts in the folder of the simple command that holds it, and a folder it changes does not leave it. The command of the input is at depth 0, and a text read here from a simple command at depth d is at depth d + 1. A text at depth 9 or more is not read, and the input is then the fault `INPUT_UNREADABLE` with the detail `nested deeper than 8`, because a text that is not read could run git unjudged.

### 3.4 The folder of a simple command

The first simple command starts in the input's `cwd`. A **folder change** is a simple command whose command word is:

- in the POSIX reading, `cd` or `pushd`, with the words `-P`, `-L` and `--` passed over; its folder is the next word;
- in the PowerShell reading, case-folded, `cd`, `chdir`, `sl`, `set-location`, `pushd` or `push-location`; its folder is the word after a prefix of `-path` or `-literalpath` of at least two characters, else its first word that does not start with `-`.

After it, the folder is that word resolved against the current folder when it is literal, and **unknown** when it is not, when there is none, or when it is `-`; against an unknown folder an absolute word gives its folder and a relative one leaves the folder unknown. `pushd` and `push-location` first keep the current folder on a stack; `popd` and `pop-location` take it back, and an empty stack leaves the folder unknown. A folder stays unknown until the next folder change gives one. In the POSIX reading a subshell `( ... )` and a substitution keep the folder they started with for what follows them; in the PowerShell reading a folder change holds for the rest of the text, as the Windows shell tool keeps it.

A folder word is resolved as a path relative to the current folder, then normalised (`os.path.normpath`). When the program runs on Windows, a word that is `/<letter>` or starts with `/<letter>/` is read as the drive `<letter>:`, as the POSIX shell of git on Windows writes it, and any other word that starts with a single `/` gives an unknown folder.

### 3.5 git in a simple command

A simple command **runs git** when one of its literal words has the name `git` (section 3.3). Its **git words** are the words after the first such word, to the end of the simple command. So `git`, `/usr/bin/git`, `"C:/Program Files/Git/cmd/git.exe"`, `GIT.EXE`, `env A=1 git`, `xargs git` and `sudo git` each run git; `echo git commit` does too, a doubtful shape decided toward judging (section 9).

The git words are read as git reads them. First the options of git itself:

| Option | Taken as |
| --- | --- |
| `-C <path>` | changes the folder: the path is resolved against the folder so far, as a folder word of section 3.4 is; a word that is not literal makes it unknown |
| `-c <name>=<value>` | a setting on the command line (section 4.2) |
| `--config-env=<name>=<variable>`, `--config-env <name>=<variable>` | the same |
| `--git-dir`, `--work-tree`, `--namespace`, `--super-prefix`, `--attr-source`, each with `=<value>` or with the next word; `--exec-path` and `--list-cmds`, with or without `=<value>` | passed over |
| `-p`, `--paginate`, `-P`, `--no-pager`, `--no-replace-objects`, `--no-lazy-fetch`, `--no-optional-locks`, `--no-advice`, `--bare`, `--literal-pathspecs`, `--glob-pathspecs`, `--noglob-pathspecs`, `--icase-pathspecs`, `--html-path`, `--man-path`, `--info-path` | passed over |

The first word that is none of these is the **subcommand** when it is literal and does not start with `-`. A word that starts with `-` and is none of these, and a word that is not literal, leave the command without a subcommand; the options read before it still count. The words after the subcommand are its **arguments**.

## 4. A command that makes git skip its hooks

Measured on this host with git 2.54.0 in a scratch repository whose hooks each record that they ran (the leaf of ticket 89, decision 2). Each rule below gives one finding line (section 6) for each word it names.

### 4.1 The skipping flag: `NO_VERIFY`

In the arguments of any subcommand but `grep`, `log`, `show`, `shortlog`, `rev-list` and `whatchanged`, up to a word `--`:

- a word that is a prefix of `--no-verify` of at least six characters (`--no-v` to `--no-verify`), because git takes an unambiguous prefix of a long option (`--no-veri` skipped the hooks of a commit and `--no-verif` those of a push) and refuses an ambiguous one;
- for the subcommands `commit` and `am`, where `-n` is that flag: a group of short options that starts with one `-` and holds `n`. The group is read from the left: `n` is the flag; a letter that takes a value ends the group, and when it is the group's last letter the next word is its value and is judged by neither item of this section (git took `git commit -m --no-verify` as the message `--no-verify` and ran the hooks; measured by the rule-only review of revision01). For `commit` the letters `F`, `m`, `c`, `C`, `t` and `U` take a value, and `S` and `u` take the rest of the group; for `am` `C` and `p` take a value and `S` the rest of the group. So `-n`, `-nm` and `-an` are the flag, and `-mn` (the message `n`) and the `-n` of `-m -n` are not.

The subject of the line is the word as written. The rule holds for every other subcommand, an alias among them, because the long flag skips the hooks of `commit`, `merge`, `push`, `am`, `rebase` and `pull` (each measured) and is refused by the subcommands that do not have it. `-n` of `push` (a dry run), of `merge` and of `rebase` (no diffstat) is not the flag. `--no-verify-signatures` is not a prefix of the flag. The six subcommands left out are git's own commands, which run no hook and have no such flag, and git ignores an alias that has the name of one of them (measured by the rule-only review of revision01); their arguments are often a search pattern, as in `git grep -e --no-verify` and `git log --grep --no-verify`, which skip nothing.

### 4.2 A hooks path on the command line: `HOOKS_PATH_OPTION`

A `-c` or `--config-env` item of git's own options (section 3.5) whose name, the text before its first `=`, case-folded, is `core.hookspath`, `include.path`, or starts with `includeif.` and ends with `.path`. A changed hooks path, empty or not, ran no hook, in any case of its letters; an included file can set one (`-c include.path=<file>` ran no hook, also in a clone whose own setting names `.githooks`). The subject is the item as written.

### 4.3 A hooks path through the environment: `HOOKS_PATH_ENV`

An assignment, anywhere in any simple command, of the variable `GIT_CONFIG_PARAMETERS` or `GIT_CONFIG_COUNT`, its name compared in upper case: a word that is an assignment as section 3.1 defines it, in either reading and in any place of the simple command (so also after `env`, `export` or `set`), or a `$env:` assignment (section 3.2). These two variables carry settings that override the clone's own, a hooks path among them (both ran no hook); the program does not read their values. The subject is the name in upper case.

`GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` are not judged, and neither are `HOME` and `XDG_CONFIG_HOME`, which move the global file: they replace a file of lower rank than the clone's own, so they cannot turn off a hooks path that the clone sets (measured), and the tests and scratch work of the harness set them on purpose. In a clone that sets no hooks path of its own, whose hooks stand in `.git/hooks`, each of them can set one, and then no hook ran (measured by the rule-only review of revision01); a clone of a project that turned the hooks on sets its own.

### 4.4 A write of the hooks path: `HOOKS_PATH_CONFIG`

The subcommand `config`, unless it is a read: an argument is `--get`, `--get-all`, `--get-regexp`, `--get-urlmatch`, `--list` or `-l`, or the first argument is `get` or `list`. A `config` that is not a read is refused when:

- an argument, case-folded, is `core.hookspath` or `include.path`, or starts with `includeif.` and ends with `.path`; this includes `git config core.hooksPath` with no value, which reads it, decided toward refusal because `--get` says the same without doubt;
- an argument is `--remove-section`, `remove-section`, `--rename-section` or `rename-section`, and a later argument, case-folded, is `core` or `include` or starts with `includeif.`;
- an argument is `--edit` or `-e`, or the first argument is `edit`, because an editor can change any setting.

The subject is the argument that matched first, in that order of the three items.

## 5. A commit or a push from a clone whose hooks are off: `HOOKS_OFF`

This rule asks for nothing in a project that never turned the hooks on. It judges a simple command that runs git with one of the subcommands `commit`, `merge`, `cherry-pick`, `revert`, `am`, `rebase`, `pull` and `push`, the commands that make a commit or send one, when its folder (sections 3.4 and 3.5) is known and is a folder. Each such folder, and each top of a work tree, is judged once, in the order the commands are read:

1. **The clone.** The program runs `git -C <folder> rev-parse --show-toplevel --git-common-dir`, with its own environment less the variables `GIT_DIR`, `GIT_WORK_TREE`, `GIT_COMMON_DIR`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY` and `GIT_ALTERNATE_OBJECT_DIRECTORIES` (case ignored) and with an empty standard input. When it exits other than 0, or does not print two lines, the folder is no git repository that git can use there, and nothing is judged: git will refuse the command itself. The first line, normalised, is the **top** of the work tree; the second, resolved against the folder when it is relative, is the clone's common folder. This command starts no program of the project.
2. **The mark.** The project turned the hooks on when the mark of project-hooks.md, `.githooks/hooks-manifest.json`, is a file in the top, or in the main worktree of the clone: the folder that holds the common folder, when the common folder's name, case-folded, is `.git`. So a linked worktree whose branch was made before the hooks were turned on is still in such a project. Without the mark nothing is judged and nothing is said.
3. **The status.** With the mark, the program runs `project_hooks.py status --repo <top>` (project-hooks.md section 5) with the Python that runs it (`-I -X utf8`), the program project_hooks.py of its own folder, the top as working folder, the environment of step 1 and an empty standard input. The status's lines are those of its standard output; its standard error is not read. Exit 0 is hooks on: nothing is judged. Exit 1 with a last line that starts `HOOKS OFF (` and one line that starts `fix: ` is hooks off: a finding `HOOKS_OFF <top>`, then each line of the status that starts `OFF `, written as `status: <line>`, and the fix of section 6. Anything else is the fault `STATUS_FAILED`; a missing project_hooks.py is `STATUS_MISSING`, one that cannot be started `STATUS_NOT_STARTED`.

The program reads the mark as a file and runs nothing of the project: not its hooks, not its copy of index_pins.py, not its CI. The status reads the clone's setting and compares the project's copies with its own; it is the one place that says whether the hooks are on, so this program does not judge that itself.

## 5a. A copy of a project that uses fixed working copies: `PROJECT_COPY`

This rule asks for nothing in a project that does not use fixed working copies. What counts as copying the project, the mark and the fix line are section 8 of worktree-slots.md, which pins them; this section reads them. It judges three kinds of simple command, and only for them does it ask git anything; a command of any other kind costs this rule no git command.

1. **The project of a folder.** For a folder that is known and is a folder, the program runs the command of section 5 step 1, once for each folder, shared with section 5. A folder whose path has a component `.git` (case ignored) is first replaced by the folder that holds the first such component, because that command fails inside a git folder. When the command exits other than 0, or does not print two lines, the folder has no project. Otherwise its top and its main worktree are found as in section 5 steps 1 and 2. The project **uses fixed working copies** when the mark of worktree-slots.md, `.worktree-slots.json`, is a file in the top or in the main worktree; the mark is read as a file's existence only. The project's **folder** is its main worktree, or its top when there is no main worktree.
2. **A new worktree.** A simple command that runs git (section 3.5) with the subcommand `worktree` and the literal first argument `add`, whose folder is known and whose project uses fixed working copies. The subject is `worktree add`. No other subcommand of `git worktree` is judged: `list`, `lock`, `unlock`, `prune` and `remove` make no copy; `move` moves a worktree that exists, and a slot moved away is then a stray that worktree-slots.md's `take` refuses and `report` lists; `repair` rewrites the links of worktrees that exist.
3. **A clone.** A simple command that runs git with the subcommand `clone`. Its **source** is its first argument that is not an option. Every argument after a word `--` is not an option. A word `--<name>` is an option; when `<name>` is one of `jobs`, `template`, `reference`, `reference-if-able`, `origin`, `branch`, `revision`, `upload-pack`, `depth`, `shallow-since`, `shallow-exclude`, `separate-git-dir`, `ref-format`, `config`, `server-option`, `filter` and `bundle-uri` and the word holds no `=`, the next word is its value. Any other word that starts with `-` and is longer than one character is a group of short options, read from the left, in which `j`, `o`, `b`, `u` and `c` take a value: the rest of the group, or the next word when the letter is the group's last. These are the options that take a value in `git clone -h` of git 2.54.0. A source that is not literal is not judged. The source is **local**, as git reads it, when it starts with `file://` (case ignored), or holds no `://` and holds no `:`, or holds a `/` before its first `:`, or, when the program runs on Windows, starts with a letter and `:`; any other source is an **address**. The command is refused when one of these holds, in this order:
   - the source is local and, with `file://` removed and then a `/` removed when a letter and `:` follow it, resolves against the folder of the simple command, as a folder word does (section 3.4), to a folder whose project uses fixed working copies. So the top, a folder inside it, its git folder and a slot are each refused, and so is a clone of the project's clone or copy wherever it stands, since the mark is a tracked file. A repository of its own inside the project's folder is another repository, and is not refused;
   - the project of the input's `cwd`, or of the folder of the simple command when it is known, uses fixed working copies, and the source equals one of its remotes. The remotes are the values that `git -C <top> config -z --get-regexp "^remote\..*\.(url|pushurl)$"` prints, run as the command of step 1 is; exit 1 is no remote, and any other exit but 0 is the fault `UNEXPECTED`. A source is compared only with a remote of its own kind, local or address, by the rule above. A local source equals a local remote when the two paths, each with `file://` removed as in the item above, the source's resolved against the folder of the simple command and the remote's against the top, each normalised (`os.path.normcase` of `os.path.normpath`) and without a final `.git` component or suffix, are equal. An address equals an address when their normal forms are equal. The project of the input's `cwd` is compared first; the first project one of whose remotes equals the source is the project of the finding. The normal form is the host, then `/`, then the path, the whole case-folded: the host is written without a user before its last `@` and without a port after its last `:` that is not inside `[` and `]`; the path is what follows the host in `<scheme>://[<user>@]<host>[:<port>]<path>`, and what follows the first `:` in `[<user>@]<host>:<path>`, without the `/` signs at its start, without `/` at its end, then without a final `.git` and without `/` at its end again. So `https://example.invalid/owner/project`, `https://example.invalid/Owner/Project.git/` and `git@example.invalid:owner/project.git` are one address, and `https://example.invalid/owner/project-tools` is another. git's rewriting of an address by `url.<base>.insteadOf` is not applied.

   The subject is `clone`, a space and the source as written.
4. **A recursive copy.** In a simple command, the first literal word whose name (section 3.3) is in the table below starts the copy's words, the words after it. It is judged when the table says it is recursive. Each of its sources, in order, is judged when it is literal and resolves against the folder of the simple command, as a folder word does (section 3.4), to a folder that holds an entry `.git`, so the top of a work tree, whose project uses fixed working copies. The first such source gives the finding, and its subject is the name, a space and the source as written.

| Name | Reading | Recursive when | Its sources |
| --- | --- | --- | --- |
| `cp` | 3.1 | a word before `--` that is a group of short options holding `r`, `R` or `a` before any `t` or `S`, or a prefix of `--recursive` of at least five characters or of `--archive` of at least four, before any `=` | the operands, every word that does not start with `-` and every word after `--`, less the values of `-t` and `-S` (the rest of the group, or the next word when the letter is the group's last) and of `--target-directory` and `--suffix` (after `=`, or the next word); all of them when `-t` or `--target-directory` is given, else all but the last |
| `rsync` | 3.1 and 3.2 | a word before `--` that is a group of short options holding `r` or `a` before any `e`, or a prefix of `--recursive` of at least five characters or of `--archive` of at least four, before any `=` | every word that does not start with `-` and every word after `--`, less the values of `-e` (the rest of the group, or the next word when the letter is the group's last) and of `--rsh` (after `=`, or the next word); all but the last. A `t` or an `S` in a group neither ends it nor takes a value |
| `robocopy` | 3.1 and 3.2 | a switch that is `/S`, `/E` or `/MIR`, case ignored | the first word that is not a switch |
| `xcopy` | 3.1 and 3.2 | a switch that is `/S` or `/E`, case ignored | the first word that is not a switch |
| `copy-item`, `copy`, `cp`, `cpi` | 3.2 | a parameter that is, case-folded, a prefix of `-recurse` of at least two characters | the word after a parameter that is a prefix of `-path` of at least four characters, of `-literalpath` of at least three, or `-lp` or `-pspath`, case ignored; when there is none, the first word that is neither a parameter nor the value of one. A parameter that holds no `:` and is not a prefix of `-recurse`, `-force`, `-container`, `-passthru`, `-whatif`, `-confirm`, `-verbose` or `-debug` takes the next word as its value |

A switch is a word of `/` followed only by letters, digits and the characters `:`, `*`, `+` and `-`; in the POSIX reading a word of `//` followed only by those is a switch as well, and is compared with its first `/` removed, because the POSIX shell of git on Windows turns `/E` into the path `E:/` and passes `//E` on as `/E` (measured by the rule-only review RR89-3: there `robocopy <source> <target> /E` copied nothing and exited 16, while `//E` copied the folder and its subfolders, and so did `xcopy` with `//E //I`). A parameter is a literal word that starts with `-` and is longer than one character.

The program runs nothing of the project: the mark is a file's existence, and the remotes are read by git from the clone's settings. worktree_slots.py's own `git worktree add`, which its `make` runs, is not an agent's command: the hook sees the command line it is given, not what a program that the command starts runs (worktree-slots.md section 8; order item 0am). So `make`, `take` and `give` are not refused.

## 6. Output and exits

With nothing found the program writes nothing and exits 0. Otherwise it writes on standard error, and nothing on standard output, and exits 2:

    git command refused (<k>)
    <finding lines>
    <fix lines>
    if the user insists: the user runs the command in their own terminal; this check stops agents only

`<k>` is the number of finding lines with a code. The finding lines come in the order the reading ends the simple commands, so a command inside a substitution or a shell's string comes before the command that holds it; within one simple command, first its `HOOKS_PATH_ENV` lines in word order, then the lines of its git words in word order (git's own options, then the arguments); after all of them, the `HOOKS_OFF` lines, each followed by its `status:` lines; last, the `PROJECT_COPY` lines, in the order the reading ends the simple commands.

The fix lines: one for each rule present, in this order, each written once:

| Rule | Fix lines |
| --- | --- |
| `NO_VERIFY` | `fix: run it without that option; an agent does not skip git's hooks, which are the project's checks` |
| `HOOKS_PATH_OPTION`, `HOOKS_PATH_ENV`, `HOOKS_PATH_CONFIG` | `fix: run it without changing core.hooksPath; to read the setting, use git config --get core.hooksPath` |
| `HOOKS_OFF`, for each top in order | `fix: the project's hooks are off in this clone; the project's owner runs this once, in <top>:`, then two spaces and the status's fix line after its `fix: `, then, when that line names project_hooks.py, two spaces and `project_hooks.py is <the absolute path of the program's project_hooks.py>` |
| `PROJECT_COPY`, for each project's folder in order | `fix: this project uses fixed working copies; take one instead, and give it back when you are done: "<python>" "<program>" take --repo "<top>" --holder <run id> --commit <commit>`, the fix line of worktree-slots.md section 8, where `<python>` is the absolute path of the interpreter that runs the program, `<program>` the absolute path of worktree_slots.py in the program's own folder and `<top>` the project's folder (section 5a), each written with forward slashes, and `<run id>` and `<commit>` are written as they stand; then, when no file stands at `<program>`, two spaces and `worktree_slots.py is missing at <program>; the user updates the plugin`. In the Windows shell tool the line's command runs only with `& ` before it (worktree-slots.md section 2); the refusal does not say so, and the agent writes it there as it fills `<run id>` and `<commit>` |

A **fault** replaces every other line:

    git command refused (1)
    CHECK_FAULT <reason> <detail>
    fix: the check could not judge the command, so it refuses it; tell the user the line above
    if the user insists: the user runs the command in their own terminal; this check stops agents only

The reasons are `INPUT_UNREADABLE` (sections 2, 3 and 3.3), `GIT_NOT_STARTED` (git cannot be started in section 5 or 5a), `STATUS_MISSING`, `STATUS_NOT_STARTED`, `STATUS_FAILED` (section 5) and `UNEXPECTED`, any other error, with its type and message. A fault refuses: a check that passes when it gets no answer is no guard.

A **usage error**, any argument, writes one line `usage: git_command_guard.py < hook-input.json` on standard error, nothing on standard output, and exits 3 without reading its input. Under the hook's command an exit 3 is a refusal (section 7).

Every line is written as UTF-8.

## 7. The hook entry and its command

The entry in hooks/hooks.json, after the `SessionStart` entry, which does not change:

    "PreToolUse": [
      {
        "matcher": "Bash|PowerShell",
        "hooks": [
          {
            "type": "command",
            "command": "<the command below>",
            "timeout": 10,
            "onFailure": "block"
          }
        ]
      }
    ]

The command, one line in the file:

    input=$(cat); case "$input" in *[Gg][Ii][Tt]*|*[Cc][Oo][Pp][Yy]*|*[Rr][Ss][Yy][Nn][Cc]*|*[!A-Za-z0-9_][Cc][Pp][!A-Za-z0-9_]*|*[!A-Za-z0-9_][Cc][Pp][Ii][!A-Za-z0-9_]*|*"\\"[nrt][Cc][Pp][!A-Za-z0-9_]*|*"\\"[nrt][Cc][Pp][Ii][!A-Za-z0-9_]*) ;; *) exit 0 ;; esac; check="${CLAUDE_PLUGIN_ROOT}/skills/johnny-project-takeover/scripts/git_command_guard.py"; [ -f "$check" ] || { echo "git command refused: the check $check is missing" >&2; exit 2; }; for p in "py -3" python3 python; do if $p -I -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)" </dev/null >/dev/null 2>&1; then printf '%s' "$input" | $p -I -X utf8 "$check"; s=$?; [ "$s" = 0 ] && exit 0; [ "$s" = 2 ] || echo "git command refused: the check failed (exit $s)" >&2; exit 2; fi; done; echo "git command refused: no Python 3.11 or later (tried py -3, python3, python)" >&2; exit 2

1. **An input that holds none of these words**, in any case of their letters, runs at once, without Python: `git`, `copy`, `rsync`, and `cp` or `cpi` with no letter, digit or `_` directly before or after it, where a JSON escape of a line break, a carriage return or a tab (`\n`, `\r`, `\t`) directly before it counts as no letter, because the input is JSON and a command on a later line, or after a tab, starts after such an escape (measured by the rule-only review RR89-3: without it, `echo start`, a line break and `cp -r . ../x` ran without Python). The whole input is searched, not only the command, so a folder, a transcript path or the description the agent gives the command with one of them only costs the start of Python; a command cannot run git, set `GIT_CONFIG_PARAMETERS` or `GIT_CONFIG_COUNT`, name a hooks path, or start a copy program of section 5a (`robocopy`, `xcopy` and `Copy-Item` hold `copy`) without one of them, unless it builds the name at run time or writes it with quotes or escapes inside (section 9). `g++ main.cpp` and `tcpdump` hold none of them. A host that wrote a letter of the input as a JSON `\u` escape would hide it; neither host's input was seen doing so. So in the states of items 2 and 3 (no program, no Python 3.11 or later, and a host that gives the plugin's folder neither in the command nor in `CLAUDE_PLUGIN_ROOT`, which makes the program's path start with `/skills/`), every command of an agent whose input holds one of those words is refused: every git command and every copy command, and in a folder whose path holds one, such as a folder named GitHub, or for a command whose description holds one, such as `Copy the file`, every shell command (measured by the rule-only review of revision01 for `git`).
2. **The program** is found in the plugin's folder: the first host gives it in `CLAUDE_PLUGIN_ROOT` (the control plane's record of the sessions of order item 0am, not that row's), and the second host wrote it into the command of the SessionStart hook in place of `${CLAUDE_PLUGIN_ROOT}` (section 8). A missing program refuses with its own line.
3. **Python** is the first of `py -3`, `python3` and `python` that runs and reports 3.11 or later, `py -3` first because a `python3` of Windows can be a stub that costs time and fails. None refuses with its own line. The program exits 0 (the command runs) or 2 (refused, its lines already written); any other exit refuses with the line `git command refused: the check failed (exit <n>)`.
4. **When the command itself fails** (its shell cannot start, or it runs past the time limit), the field `onFailure` with `block` makes the first host refuse the call; measured on version 2.1.332 (order item 0am). Without the field, or on a host or a version that does not honour it, such a failure lets the call run and the agent is told nothing (order items 0n (1) and 0am); the wrapper of items 2 and 3 still refuses every failure that happens after the shell has started.
5. **The time limit** is 10 seconds. The longest judging measured on this host, a commit in a clone whose hooks are off, with the status asked, took about 1.5 seconds (the leaf of ticket 89, decision 4). A refused copy of section 5a, with one or two git commands, took 0.3 to 2.6 seconds through the hook's command, five runs each of three commands, and a copy of a file, which now starts Python, 0.3 to 3.6 seconds (the leaf of ticket 89, decision 13).
6. **A shell that is not POSIX, and the way out.** A host that started the command through another shell would fail it for every tool call: Windows PowerShell 5.1 exits 1 and cmd exits 255 on its first word (measured by the rule-only review of revision01). With `onFailure` that refuses every shell command of an agent, not only git; without it, every one runs. In that state, and in those of item 1, the agent cannot get out by itself: the user installs Python 3.11 or later, or updates the plugin, or removes the plugin with the commands of README section 3 or 4 until the cause is fixed, and reports the line the agent showed.

## 8. The two hosts

- **The first host** (measured on version 2.1.332, order item 0am (3)): a plugin's hook before a tool call fires for the main agent and for a subagent, and an exit 2 refuses the call with the hook's message (a); its shell tool of Windows is seen by the same hook under its own tool name (b); without `onFailure` a hook that times out, exits 1 or cannot start lets the call run (c); with `onFailure` set to `block` each of these refuses the call (e). The event name `PreToolUse`, the matcher above, the tool name `PowerShell`, the members of section 2 in the input, the start of the command through `/usr/bin/bash` on Windows and `CLAUDE_PLUGIN_ROOT` in the hook's environment are the control plane's record of the same sessions, not that row's (the review record of ticket 89 names them as resting on its brief). A version that does not honour `onFailure` lets a failure through (section 7 item 4).
- **The second host** (not measured on this machine; from a summary of its documentation, not checked word for word): it reads a plugin's hooks/hooks.json, has an event before a tool call that refuses by exit 2, gives `cwd`, `tool_name` and `tool_input` on standard input, and runs a plugin's hook only after the user has trusted it, again after each change of the hook. Not known: the name of that event and of its shell tool, whether the matcher matches that tool, whether it honours `timeout` and `onFailure`, which shell starts the command. Its SessionStart hook did write the plugin's folder in place of `${CLAUDE_PLUGIN_ROOT}` (an owner finding of 2026-11-26 in `REQ-20261103-043`). Until it is verified, an agent's command on the second host may run unjudged, or, if that host starts the command through a shell that is not POSIX and refuses a tool call whose hook fails, every shell command of an agent there is refused (section 7 item 6).

## 9. Not held here

- **A person's own terminal.** The hook judges an agent's tool calls only. git's own hook (project-hooks.md) and the project's CI hold what a person does.
- **What the program does not see**: a script or a program that runs git (`./commit.sh`, `make`, a test); an alias of git (`git ci -n`), whose `-n` is not judged, though its `--no-verify` is (section 4.1), and an alias whose definition holds the flag, given with `-c alias.<name>=<definition>` or written by `git config alias.<name>`, which skipped the hooks (measured by the rule-only review of revision01); a command, a subcommand or a folder built at run time (`$GIT commit`, `git $(echo commit)`, `cd "$DIR"`); the name git written with quotes or escapes inside it, which the command's first step does not let reach the program; a hooks path set through `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_SYSTEM`, `HOME` or `XDG_CONFIG_HOME` in a clone that sets none of its own (section 4.3); a shell, a wrapper or a syntax this reference does not name. Each runs.
- **Doubtful shapes decided toward refusal**, because a false refusal costs the agent one rewritten command and a miss is a skipped hook: the word git as an argument (`echo git commit --no-verify` unquoted); a word after a long option that takes a value (`git commit --message -n`); `git config core.hooksPath` without a value; `--no-verify` followed by `--verify`.
- **A clone whose folder is unknown** (section 3.4), a clone named with `--git-dir` or `--work-tree`, and a commit made by a command not listed in section 5 (`git stash`, `git reset`, `git update-ref`) are not judged by section 5.
- **Copies this hook does not see** (section 5a): a person's own terminal; a script, a program or an alias that copies (`./copy.sh`, a test, worktree_slots.py's own `make`); a source that is not literal (`git clone "$SRC"`, `cp -r ./* x`); `tar` or `git archive` piped into an extraction, `git init` followed by `git fetch`, `git submodule add`, a bundle file, a long option of `git clone` written as an abbreviation, a clone named with `--git-dir`, and every copy program, flag or syntax that section 5a does not name; a copy of the git folder alone, which section 8 of worktree-slots.md does not name; an address written in a form that `url.<base>.insteadOf` expands, an address that is not among the project's remotes, such as a fork, and the address of one of its remotes when neither the input's `cwd` nor the folder of the simple command is in the project, since only the remotes of those two folders' projects are compared; a `file://` source with `%` escapes, which git decodes and section 5a does not (measured by the rule-only review RR89-3); in the Windows shell tool, a glob as a source, as in `Copy-Item -Path .\* -Recurse -Force`, which copied the git folder too (measured by the rule-only review RR89-3). Each runs; worktree-slots.md's `report` and `take` still find a registered worktree that is not a slot, and do not find a clone or a copied folder.
- **Doubtful shapes of section 5a decided toward refusal**, because a miss leaves a copy that nothing may find and a false refusal costs one rewritten command: a folder inside the project as a clone's source, which git refuses unless it is a repository; the word after a long option of `git clone` that takes a value; two addresses that differ only in their scheme, user, port, case, a trailing `/` or `.git`; a source that is a slot, or another clone or copy of the project; the name of a copy program as an argument (`echo cp -r . x`); a source of `rsync` written with a trailing `/`, which copies the folder's content; a command line that makes a repository with `git init` in a folder of the project that is not one yet and then adds a worktree, clones or copies there, because each folder is judged as it stands before the command runs; a mark that stands only in a linked worktree, which section 8 of worktree-slots.md counts and its program does not: a copy there is refused, and the `take` of the fix line then refuses `NOT_MARKED` (worktree-slots.md section 1) until the project's owner runs `make` in the main worktree.
- **Doubtful shapes of section 5a decided toward running**, because they are an agent's ordinary work or no copy: a copy of a subfolder, of a file or into the project; `git worktree move` and `repair`; a glob as a source, which in the POSIX shell does not match the git folder (in the Windows shell tool it can: above); a repository of its own inside the project's folder.
- **A time-out or a failed start of the shell** on a host or a version without `onFailure` lets the call run (section 7 item 4).
- **The second host** is not verified on this machine and runs the hook only after the user has trusted it (section 8).
- **An agent's push to a protected branch** is not refused here: the list of protected branches is a file that project-hooks.md does not write yet.
