# 88｜A commit in a target project is refused when its ticket index and its ticket leaves disagree: a content pin, the check of a commit at git's own hook, and one command that turns it on

| 欄位 | 內容 |
| --- | --- |
| 對應規格 ID | `SPEC-AI-WORKFLOW-WORKFLOW-GOVERNANCE-20260805-01KZ6T8V2R4Y6B8D0F2H4J6M8P`（`REQ-20261120-044` themes T3, T12 and T22 (5); order items 0n (option A1), 0ak items 1 to 3, 0al answers 1 to 3, and 0am） |
| 規格撰寫 AI | the ticket-drafting seat D88-1, from the control plane's brief; the acceptance tests and the data files of bundle `88-1` by the same seat |
| 第一步排查起點 | `doc/context/workflow-governance/main.md` |
| PRD 索引 | `PRD-20261120-044` |
| 需求變更 | `CHG-20261120-044` |
| Sealed Context binding | 不適用 |
| Agent Context binding | ticket revision02 / receipt under the `out_dir` that the dispatch names / owner implementation seat, a new agent / worktree: a new worktree under `.worktrees/` that the dispatch names / branch: the manifest's `branch` / baseline: the manifest's `base` |
| 實作語言 | Python 3.11 with the standard library only, and one POSIX shell hook（CONTEXT.md Implementation language; the hook form of `.githooks/pre-push`） |
| Closure revision | revision02, which is revision01 with the exact fixes of the rule-only review RR88-1 (S88R1-01 to S88R1-13); revision01 was never dispatched. It is the closure revision of a new ticket; its first code review is its initial review (`CodeReview.md` §5, rule-review-label) |
| Strict checker | `mypy --strict --python-version 3.11` (mypy 2.3.0): cell T1 of the manifest |
| Profile / resource | the manifest's `seat` (`doc/runbooks/dispatch-model-profile.md`) |
| XSS classification | 不適用：no browser, WebView or DOM input; the scripts read git objects and files and print lines |
| 狀態 | `PLANNED` |
| 共同基準 | the manifest's `base` |
| 實作者 | `implementation-standard` seat, a new agent, in the worktree of the Agent Context binding |
| 審閱者 | `ticket-review` seat |
| 責任邊界 | two scripts, the hook file, a reference and three kept release edits, all in the folder `doc/handoffs/2026/workflow-governance/release-edits/88/`; a test helper and three acceptance test files |
| 禁止修改 | every published path, `unreleased/`, the files of tickets 83 to 87, `library/`, `modules/`, `ci/`, `.github/`, `.githooks/`, the root documents |
| 環境 | `LOCAL` and GitHub Actions on the development repository; nothing is published |

## 邊界宣告（機器可讀，整合前由閘門讀取）

```johnny-boundary
modify = doc/handoffs/2026/workflow-governance/release-edits/88/index_pins.py
modify = doc/handoffs/2026/workflow-governance/release-edits/88/project_hooks.py
create = doc/handoffs/2026/workflow-governance/release-edits/88/index_pins.py
create = doc/handoffs/2026/workflow-governance/release-edits/88/project_hooks.py
create = doc/handoffs/2026/workflow-governance/release-edits/88/reference-transaction
create = doc/handoffs/2026/workflow-governance/release-edits/88/tickets-index-template.old
create = doc/handoffs/2026/workflow-governance/release-edits/88/tickets-index-template.new
create = doc/handoffs/2026/workflow-governance/release-edits/88/project-hooks.md
create = doc/handoffs/2026/workflow-governance/release-edits/88/workflow-ownership.old
create = doc/handoffs/2026/workflow-governance/release-edits/88/workflow-ownership.new
create = doc/handoffs/2026/workflow-governance/release-edits/88/agents-ownership.old
create = doc/handoffs/2026/workflow-governance/release-edits/88/agents-ownership.new
create = tests/project_hooks_support.py
create = tests/test_index_pins_content_kind.py
create = tests/test_project_hooks_commit.py
create = tests/test_project_hooks_install.py
forbid = skills/
forbid = .claude-plugin/
forbid = commands/
forbid = template/
forbid = hooks/
forbid = library/
forbid = modules/
forbid = unreleased/
forbid = ci/
forbid = .github/
forbid = .githooks/
forbid = doc/requirements/
forbid = doc/reviews/
forbid = doc/runbooks/
forbid = doc/handoffs/2026/workflow-governance/bundle/
forbid = doc/handoffs/2026/workflow-governance/dispatch/
forbid = doc/handoffs/2026/workflow-governance/release-edits/87/
forbid = tests/spec_bundle_support.py
forbid = tests/spec_bundle_readback_support.py
forbid = tests/ticket_ownership_support.py
forbid = tests/defect_record_support.py
forbid = tests/test_defect_record_*
forbid = tests/test_gate_index_pins.py
forbid = tests/test_spec_bundle_*
forbid = tests/test_ticket_ownership_*
forbid = tests/test_wave4_release.py
forbid = tests/wave4_release_sample/
forbid = tests/test_plugin_*
forbid = tests/test_gate_contract.py
forbid = tests/test_entry_read_only_lookup.py
forbid = .gitattributes
forbid = AGENTS.md
forbid = Workflow.md
forbid = CodeReview.md
forbid = README.md
```

### 歸屬宣告與歸屬查核（機器可讀，推送與整合時由閘門讀取）

```johnny-ownership
feature = content pin of an index row
feature = commit check of a target project
feature = project hooks command
```

```johnny-ownership-lookup
candidate = modules/tickets/workflow-governance/18-scrub-before-publication.md | a publication scrub whose boundary covers the whole of doc/ and tests/; it owns no index pin, no commit check and no hook command
candidate = modules/tickets/workflow-governance/65-retire-engine-and-private-router.md | it retired the router library and may modify any file under tests/ for those deletions; it owns no index pin, no commit check and no hook command
candidate = modules/tickets/workflow-governance/66-retire-bridge.md | it retired the cross-lifetime bridge and may modify any file under tests/ for those deletions; it owns no index pin, no commit check and no hook command
```

The lookup block holds what `ticket_ownership.py lookup` printed for this leaf (decision 1).

## 使用者拍板與可觀察結果

Process tier: strict.

The tier is strict because the ticket changes a gate script's grammar and lines (index_pins.py gains a kind of pin and a check of a commit), adds a script with its own commands, lines and exit codes, binds a check to a git hook, and holds two kept edits of `AGENTS.md` and `Workflow.md` and one of the shipped ticket index template (`skills/johnny-project-takeover/references/specification-ticketing.md`, section rule-process-tier).

**The owner's words**, each verbatim from `doc/requirements/active/2026/workflow-governance/REQ-20261120-044.md`; the bundle's manifest carries the same quotations in `owner_words`:

- row "Owner finding and decision 2026-12-09 (a refusal bound at git's own hook, "AA")": "AA" (order item 0n). The second A is option A1, in the control plane's words that the owner chose: "插件提供腳本，由專案擁有者自己按一行指令啟用，健康檢查回報有沒有啟用。T3 那句改成「插件不會自動安裝」。"
- row "Owner instruction 2026-12-22 (hooks join the plugin; five gaps found by comparing with another project, "把掛勾補進工廠", "12345都做")": "把掛勾補進工廠", "不然任何代理都不會遵守規則" and "12345都做" (order item 0ak): items 1 to 5 of the gap table are built, the hooks (items 1 to 3) first.
- row "Owner answer 2026-12-23 (the four questions of the hook package, "4項都A")": "4項都A" (order item 0al). Answer 2 is option A, in the control plane's words: "新增一種釘「已暫存內容」的釘值，票和索引同一個提交，提交前就能比對，也比較快".
- row "Owner answer 2026-12-23 (where the commit check binds, "A，已登入"; the host hook measurement)": "A，已登入" (order item 0am, recorded in commit `79cf0cd0`). "A" chose, in the control plane's words, "提交關卡綁在跳不過的掛勾，人或代理加 `--no-verify` 一樣被拒絕", at the cost the owner was told, "啟用的專案每次提交多約 0.3 到 0.7 秒" (decision 2 gives the time measured with the check itself); "已登入" is the renewed login, not an answer about this ticket.

**The problem.** The plugin has more gate scripts than trigger points. A target project gets no git hook and no CI step (README, section 9), so whether a rule is followed depends on the agent reading it ("不然任何代理都不會遵守規則"). A pin of today names the commit that last changed the leaf, which does not exist before the commit, so a ticket index cannot be checked when the commit is made.

**What the owner will see after this ticket:**

- In a target project, the project's owner runs one command once: `project_hooks.py install`. The project then holds four files of its own in `.githooks/`, and that clone has the hook on.
- A commit whose ticket index and ticket leaf disagree is refused before the branch moves, with the code, the index file, the row and the command that fixes it. `--no-verify` does not skip it. After the fix the next commit passes.
- A ticket and its index row are written in one commit: a new kind of pin, `same-commit`, pins the leaf as staged. The pins of this repository keep their kind and are judged exactly as before.
- After the release, the shipped ticket index template has the three pin columns, so a new project's index rows are content pins from its first ticket (decision 4).
- `project_hooks.py status` says in one last line whether the hook is on in a clone, and the one command to run when it is not.
- The project's CI can run the same check with one command line on the tested commit.
- The published 0.6.0 commit does not change: `--verify-only` still prints `verified` with the pin of ticket 86.

The bundle is `doc/handoffs/2026/workflow-governance/bundle/88-1/`. Its files are the contract; this leaf does not restate them. The pin, the check, the hook, the commands, their lines and exits, and the CI text are in the reference `data/project-hooks.md` of the bundle, installed whole to `doc/handoffs/2026/workflow-governance/release-edits/88/project-hooks.md`.

### Items

- **A. The content pin** (answer 2A): reference section 1; index_pins.py `--check` and `--write`.
- **B. The check of a commit**: reference section 2; index_pins.py `--check --tree REV`.
- **C. Bound at git's own hook**: reference section 3; the hook file reference-transaction (decision 2).
- **D. One command turns it on and says whether it is on** (option A1): reference sections 4 and 5; project_hooks.py `install` and `status` (decision 5).
- **E. The same check in CI**: reference section 6; a command line and a step text the project's owner adds (decision 8).
- **F. The push side** and **G. a seat's push to a protected branch**: not in this revision; they reopen this ticket after its integration, as decisions 1 and 7 set out.

### Not in this ticket

- Items F and G (decisions 1 and 7).
- A hook of an agent host: refusing an agent's command that carries `--no-verify` or changes the hooks path, and the refusal of an agent's commit or push in a clone where the hooks are off (answer 3A). That is the next ticket; decision 7 and reference section 7 say what it takes over.
- Items 4 and 5 of the table of order item 0ak and its items 6 to 11; the check at push of a passing evidence record (the reopened ticket 84 of order item 0n); any change of where the ownership gate binds (order item 0l stands).
- A release: the files wait outside the payload and are published by the release ticket that follows the hook tickets (decision 10).
- This repository's own indexes and hooks (decisions 3 and 9).
- Taking in a disagreeing commit that a clone without the hook pushed: a plain pull of it is refused until a commit that agrees is on top of it, or it is taken in with the repair of reference section 3. A reset or `git checkout -B` to a commit without `.githooks/` runs no hook.
- T3's trace of a pin change to an approval record: the check shows that a leaf and its row agree in a commit, not that the change was approved; an agent that edits a leaf and runs `--write` passes.
- Two of the four parts of T4 (a): the refusal names what was stopped, the rows and the fix, and not what the check protects the user from or how to go on if the user insists. A line that tells how to go on would tell an agent how to skip the check (order item 0ak); the read-back puts this to the owner.

### Decisions, with their evidence

The drafting seat D88-1 ran each probe below in a disposable clone of `cp/wave3` at `50d0696d1d52d2622d67a6b47b63dcc65c721e00` and in scratch repositories of its own, every git command with an empty global configuration and `GIT_CONFIG_NOSYSTEM=1`. Python 3.11.9, pytest 9.1.1, mypy 2.3.0, git 2.54.0.windows.1, Git Bash. Where it says "the prototype", it means a throwaway implementation of the seat's of the two scripts, written to see that the acceptance tests can pass, and not kept; a prototype result is the seat's statement, not evidence. The evidence is what the cells give at the dispatch base.

1. **A new ticket, and items F and G a reopening of it.** The features of items A to E are declared by no leaf: the map built from the leaves names no feature of an index pin, a commit check or a hook command. index_pins.py is a path of tickets 48 and 58 (and of ticket 18's trees), and none of them has a `johnny-ownership` block, so by `ticket-ownership.md` section 4 their features are empty and they own no feature; "a new ticket number is for a feature no ticket owns" (section 5). This ticket changes no path of theirs: the new index_pins.py is written under `release-edits/88/` (decision 10), and the release ticket that moves it over the published script judges that move. `.githooks/pre-push` and `.github/workflows/ci.yml` (ticket 84, feature `repository pre-push hook`) and `hooks/hooks.json` (ticket 82) are not touched: the hook of this ticket is a file a target project gets, not this repository's hook. So the id is 88, the next after `87-defect-after-integration.md`. The lookup, run in the scratch clone with the leaf added to the index, printed three candidates, tickets 18, 65 and 66, each through its `modify = tests/` entry; with the block filled it printed `LOOKUP PASS 3`. The control plane runs it again before it commits the leaf, because a leaf committed after this draft can add a candidate. **How many tickets** (`ticket-decomposition.md`, Decomposition method, items 1 and 4): the commit side (A to E) and the push side (F, G) are two behaviours bound at two events, each independently verifiable, so the rules give two closures: `SPLIT_REQUIRED` for all seven items in one, `READY_LOW_MODEL` for A to E. This revision is A to E. Items F and G change the command of item D (it then also writes a pre-push hook, the two ownership scripts and the list of protected branches), a feature of this ticket, so after this ticket is integrated they are its reopening (`ticket-ownership.md` section 5), not a new ticket; order: this revision, then that reopening, then the release that follows the hook tickets; the host-hook ticket may come before or after the reopening, as its measurement allows. Order item 0n placed option A1 with the reopened ticket 84; this ticket builds A1's command for the commit check, and the reopened ticket 84 keeps the check of an evidence record and the two shapes of T22 (5).
2. **Where the commit check binds: `reference-transaction`, option A** (order item 0am, recorded in commit `79cf0cd0`: "A，已登入"). Measured in a scratch repository: a `pre-commit` hook that exits 1 refused `git commit` (exit 1) and did not run under `git commit --no-verify` (exit 0); a `reference-transaction` hook that exits 1 in the state `prepared` refused `git commit -m … --no-verify`, exit 128, with its own lines on standard error followed by `fatal: in 'prepared' phase, update aborted by the reference-transaction hook`; the branch did not move and the staged file stayed staged; the hook's standard output also reached standard error, so the refusal reaches the terminal; `git -c core.hooksPath=/dev/null commit` ran no hook and the branch moved. Which lines the hook saw in `prepared` (git 2.54, which also calls it in `preparing`): a commit, an amend, a merge and `git commit -a`: `refs/heads/main` once, plus `AUTO_MERGE`; `git checkout -b` and `git worktree add -b`: the new `refs/heads/<name>` with old zeros, then `HEAD` as `ref:refs/heads/<name>`; `git checkout main`: `HEAD` as `ref:` only; `git branch -d`: the branch with new zeros; a rebase of three commits: `HEAD` (detached) at each step and `refs/heads/feature` once at the end; `git stash`: `refs/stash`, then `refs/heads/main` with the old value equal to the new one; `git stash pop`: `refs/stash` to zeros; a tag: `refs/tags/t1`; a fetch: `refs/remotes/origin/main` and the symbolic `refs/remotes/origin/HEAD`; `git branch -m`: the old name with new zeros, no line for the new name. githooks (`reference-transaction`, git 2.54) says an old value of zeros also means a forced update, so the hook does not read zeros in the old value as "created". So the hook judges a line of `refs/heads/` whose new value is not zeros, not `ref:` and not equal to the old one, and nothing else, and starts Python only then (reference section 3). So it also refuses a pull, a merge, `git fetch` into a local branch, `git branch`, `git branch -f`, `git checkout -b` and `-B`, `git switch -c`, `git worktree add -b`, `git update-ref`, a reset and the end of a rebase to a commit that disagrees, whoever made that commit; after a refused pull, merge, reset or switch the work tree and the index already hold that commit's files, and a reset or `git checkout -B` to a commit without `.githooks/` runs no hook and moves the branch (reference sections 3 and 7). The rule-only review measured each of these with a prototype in a scratch project. The check reads the tree of the new commit (reference section 2). **The oldest git**: the release notes of git 2.29.0 list a fix to how git finds "the ref transaction hook script" (the topic `ps/ref-transaction-hook`), so the hook works there, and what an older git does is not measured; `install` refuses an older git (`GIT_TOO_OLD`) and `status` reports it. This is the one branch no acceptance case proves, because a test cannot make the real git older; the reviewer reads it. The `preparing` state is new in 2.54 (`RelNotes/2.54.0.adoc:100-101`), and the hook exits 0 in it. **No `pre-commit` beside it**: one hook file is smaller, and every refusal comes from one place; a `pre-commit` would only give the same lines earlier and would be skipped by `--no-verify`. **Time on this host**, in a project with one ticket index of thirty content rows, every commit changing one leaf and its row. First draft (D88-1), with a prototype that starts one git process per leaf, eight commits: without the hook 99 to 125 ms, with the hook 1241 to 2280 ms; the check alone 1442 ms. Revision (D88-2), with a prototype that starts four git processes per check whatever the number of rows (one `git rev-parse`, one `git ls-tree`, one `git cat-file --batch` for the index files and one for the leaves; the reference asks for one), the same hook file, and the check run by `py -3` as the hook runs it: ten commits without the hook 97 to 572 ms, median 104 ms; ten commits with a hook that only exits 0, to see the cost of git starting the shell, 261 to 1005 ms, median 301 ms (git calls the hook seven times in one commit: preparing, prepared, committed, preparing, aborted, prepared, committed); ten commits with the full hook 538 to 1322 ms, median 1040 ms, and five more 1032 to 1718 ms, median 1257 ms; the check alone 190 to 206 ms, five runs, with one run of 698 ms; one git process 62 to 93 ms and one shell start 57 to 63 ms, with single runs near 520 ms, which this host shows for any process from time to time. So the batched check is clearly below the first prototype (median about 1.0 to 1.3 s against about 1.9 s), and it is above the 0.3 to 0.8 s the owner was told, which was measured with a hook that only started Python: the check adds a `git rev-parse --show-toplevel`, the version probe of the Python and the check itself, about 0.45 s. The control plane gives the owner this number with the read-back. Operations that are not judged, five runs each, with the hook and without it: `git tag` 128 to 140 ms (one run 747) against 62 to 72 ms (one run 1122); `git checkout` of a branch 309 to 824 ms against 67 to 70 ms (one run 531); `git stash` 949 to 2844 ms; `git checkout -b`, which is judged, 1163 to 2036 ms. The rule-only review measured with its prototype on the same host, five runs each: a commit with the hook 1021 to 1440 ms (medians 1048 and 1059) against 58 to 71 ms without; `git checkout` of a branch 751 to 1190 ms (median 1153) against about 50 ms without; `git tag` 108 to 612 ms (median 520). The read-back gives the owner the times of a checkout and a tag beside the time of a commit, because the owner was told only that other operations become "也變慢一點". Finding Python costs 97 to 105 ms with `py -3` and 123 to 214 ms for each failing `python3` or `python` on this host (the store stub, exit 49), which is why the hook tries `py -3` first. **The leaf's limit**: a commit with the hook, in a project whose ticket index holds thirty content rows, takes at most 1500 ms on this host, the median of five commits (cell MH, by the reviewer). It is derived from the two medians measured with the batched prototype, 1040 ms and 1257 ms, with room for the real script's larger imports and for this host's single slow runs; a check that starts a git process per leaf, as the first prototype did, does not hold it (median about 1.9 s). The alternative put to the owner and not chosen was B, `pre-commit` only, a commit made with `--no-verify` being caught by the host hook and by CI.
3. **The content pin** (reference section 1). Its cell is the word `same-commit` in the revision cell, so a row says its kind by that cell and the header names of index_pins.py stay fixed; the digest cell keeps `sha256:<64 hex>` of the leaf's bytes, so one digest rule holds for both kinds. Without `--tree` a content row is judged against the leaf's staged blob, because the owner's option says "已暫存內容" and because the fix line then always converges: after a refusal the leaf is staged, `--write` reads it, and staging the index does not change it. The prototype showed that a repository without a commit can pin and commit (`test_a_repository_without_a_commit_pins_its_staged_leaf`). No new code for `--check` and `--write`: a content row uses `STALE`, `SKIP_NO_HASH_IN_CELL`, `SKIP_UNTRACKED`, `SEALED_PIN_INVALID` and `SEALED_PIN_MISSING` with their existing lines and exits. That every existing index is read as before is shown three ways: the 97 tests of `tests/test_gate_index_pins.py`, copied unchanged beside the new script in a temporary layout, pass against it (`test_the_existing_tests_pass_unchanged_against_the_new_script`; with the prototype `97 passed, 295 subtests passed`); `tests/test_gate_index_pins.py` itself still passes against the published script (cell P1); and cells X1 and X2 run the published and the new script with `--check` on this repository, whose captures the reviewer compares byte for byte (in the scratch clone both printed the same bytes, `drift=3 files=1 defects=1 indexes=2`, exit 1, so their `expect_exit` is `null`). **This repository's indexes do not change kind** in this ticket. A migration would be a ticket of its own: rewrite the revision cell of each open row of the work log's pinned index and of the other pinned indexes to `same-commit`, repin with the new script, change the control plane's record procedure that repins at each commit, and decide what a sealed row of the commit kind becomes; it needs the released script.
4. **Which index files are read at a commit**: the fixed place of a ticket index in "Target project 正式來源" of `AGENTS.md`, `modules/tickets/<feature>/README.md`, one folder deep, read from the tree. A list in a file of the project would be a second grammar and a file to keep; the brief asks for the ticket index. A project with no ticket index passes with the one line `COMMIT PASS 0` (`test_a_project_without_a_ticket_index_passes_in_one_line`). An index elsewhere is not read at a commit (reference section 7; `not_built`). **The shipped index template.** `template/modules/tickets/README.TEMPLATE.md` (lines 10 to 12 at `2c16a5a4`) has no `revision`, `digest` and `leaf` columns, so without a change the index of a new project holds no content row and the check refuses nothing there, which is not what the ticket is for. So this ticket holds a third kept edit, `tickets-index-template.old` to `.new`: the table gains the three columns, its sample row `same-commit` with a digest of 64 zeros and a link to the leaf, and one paragraph in Chinese, the template's language, says how a row is written and repinned. The old text occurs once in the template at `2c16a5a4`; no test reads the template. A row of 64 zeros, or the sample row left as it is, is refused at a commit until `--write` pins it or the row names a real leaf. After the release this repository's own `index_pins.py --check` without an index argument finds the template as an index and reports its sample row (`SKIP_UNRESOLVED`, as the sample row of the scripts README already is). This is the control plane's default before the owner's answer (the control plane puts A to the owner as its recommendation). If the owner answers B, the two data entries `data/tickets-index-template.old` and `.new` are removed from the manifest, with their two `create` lines of the boundary, their two lines of D1 and this paragraph; no test and no case changes.
5. **What the command writes, and the rules** (reference section 4). `Workflow.md` at governance-document-ownership (lines 45 to 51) says the plugin's governance content, skills included, is not copied into a target project, and that a target project forms no runtime, CI or hook dependency on the plugin cache; `AGENTS.md` P0 (lines 51 and 52) says the same in short. A hook that runs the plugin's own script would be such a dependency, so the only form the rules leave is a copy that is the project's own file, which README section 9 of 0.6.0 already asks a project to make by hand for two gate scripts. The two texts conflict with that README and with this command, so this ticket holds two kept edits that add one exception, the hook files and the check script that `project_hooks.py install` writes into `.githooks/` (`workflow-ownership.old` to `.new`, `agents-ownership.old` to `.new`; each old text occurs once in its target at the draft's commit). They are written in Chinese, the language of both files. The command writes four files at the fixed place `.githooks/`: the hook and a copy of index_pins.py, each with CR LF written as LF (a checkout with `core.autocrlf=true`, as on the Windows runner of CI, holds the files beside the command with CR LF), an attributes file `* text eol=lf` (measured: in a clone with `core.autocrlf=true` a nested `.githooks/.gitattributes` of that line checked the hook out with LF while a file at the top got CR LF), and the mark `hooks-manifest.json`, which lists each file with its sha256 and the version it came from. A file is the command's when the mark lists it with its current sha256; a later run updates such a file and refuses any other (`PROJECT_FILE`, `CHANGED_COPY`). It stages the files, so the hook keeps mode `100755` on a clone where git does not keep file modes, and does not commit. It sets one git setting, `core.hooksPath .githooks`, with `--local`, in the clone it is run in, by the project's owner's own command. `status` compares each copy with what `install` would write now and prints `STALE` for an old copy. The list of protected branches and the pre-push hook are not written in this revision (items F and G). The CI text is not written by the command (decision 8).
6. **The hook file** (reference section 3): POSIX shell, as `.githooks/pre-push`. It finds the work tree with `git rev-parse --show-toplevel` (in the probe the hook ran at the top of the work tree with `GIT_DIR`, `GIT_INDEX_FILE` and `GIT_WORK_TREE` unset) and runs `<top>/.githooks/index_pins.py`; a missing script or Python refuses with one line. A linked worktree shares `core.hooksPath`, and git runs the hook file of the worktree's own checkout (`ticket-ownership.md` section 7, line 138; `test_a_linked_worktree_whose_branch_holds_the_hook_is_judged`). A worktree whose branch lacks the files runs no hook and nothing on the git layer says so; this ticket does better only in that `status` run there says `OFF NOT_INSTALLED` (`test_status_in_a_worktree_whose_branch_lacks_the_hook_files`). Doing better at the git layer would take an absolute `core.hooksPath` to the main worktree's folder: every worktree would then run the main worktree's hook and script, at the cost of a setting that breaks when the clone moves, which then silently runs no hook at all, and of a hook whose version is not the branch's. Not chosen.
7. **Item G, and what the next ticket takes over.** git's pre-push hook sees the refs of a push and not who pushes, so how the git layer tells a seat's push from a person's is decided by the reopening of this ticket for items F and G, with its own measurement; this revision writes no list of protected branches and no pre-push hook. The host hook of the next ticket takes over: an agent's command that carries `--no-verify` or changes the hooks path; an agent's `git push` to a protected branch, from the command it sees before it runs; and, by answer 3A, an agent's commit and push in a clone where `status` does not print `HOOKS ON`, with the `fix:` line of `status`. The remote's own branch protection is the only thing that holds every push; turning it on is the owner's.
8. **Item E** (reference section 6): `python .githooks/index_pins.py --check --tree HEAD` on the commit the CI tests, which is the tip of the push or of the pull request. It needs no history, which `test_the_ci_command_judges_the_tip_in_a_clone_of_depth_one_without_hooks` shows in a clone of depth 1. It judges the tip, not each commit, because a pin says what is true in a tree. The reference gives the step for a GitHub Actions workflow and says that any CI that runs the line works the same; the project's owner adds it.
9. **This repository** does not get the commit hook in this ticket. Its index rows are of the commit kind, which the check does not judge, so the hook would cost every commit and branch move of the control plane and of the seats in its worktrees about a second and refuse nothing. To add it would take the migration of decision 3, then the command run in this checkout by the owner beside the existing `.githooks/pre-push` (the command accepts that, because `core.hooksPath` already names `.githooks`: `test_install_refuses_files_of_the_project_in_githooks_unless_the_path_already_names_it`).
10. **Where the files stand until the release**, as ticket 87 decided (its decision 2): after ticket 86 every file under `skills/` is published, so the two scripts, the hook file, the reference and the three kept edits wait in `doc/handoffs/2026/workflow-governance/release-edits/88/`, outside the payload, and the tests reach them through one constant, `RELEASE` of `tests/project_hooks_support.py`. project_hooks.py reads index_pins.py and reference-transaction from its own folder, before and after the release. The seat starts the new index_pins.py as a copy of the published one. The release ticket then: moves index_pins.py over `skills/johnny-project-takeover/scripts/index_pins.py`, and project_hooks.py and reference-transaction to the same folder; moves project-hooks.md to `skills/johnny-project-takeover/references/`; changes `RELEASE`; sets the version that project_hooks.py records; applies the three kept edits; adds the content pin and `--tree` to the index_pins.py section of the scripts README and a section for project_hooks.py, with its name and the count in the introduction and the paragraph on an unexpected error (`ReadmeNamesEveryScript` of `tests/test_gate_contract.py` counts the `*.py` files only, so the hook file needs no entry); replaces the sentence of README section 9 that 0.6.0 adds no hook, and adds the command; adds a row for the reference to the 流程索引 of `AGENTS.md`; adds `.githooks/` and the paths under it that the reference and the kept edits name to the references that leave the payload (`_REFERENCES_OUTSIDE_PAYLOAD` of `tests/test_plugin_payload_boundary.py`: with the kept edits applied and no such entry, four of its tests fail); and the control plane changes the text of T3: "the plugin installs no git hook in a target project" becomes "by itself", as order item 0n says, and "a pre-commit hook blocks drift" becomes "a hook that git runs before a branch moves blocks drift", as order item 0am decided. T22 (5) changes with the reopened ticket 84 (order item 0n), not here. Nothing under a published path changes here, so V1 prints `verified` with the pin of ticket 86.
11. **Which runner, the tests and the mutations.** The runner does not change: the seat runs every step with `skills/johnny-project-takeover/scripts/spec_bundle_runner.py` of its worktree (ticket 85, decision 8). The acceptance tests are three files and a helper, black-box: each makes its own target project in a temporary folder, runs the real git, the real hook file and the real command, and imports nothing of the scripts. Every program they start runs with an empty global git configuration, no system configuration and a home folder in the temporary folder, so they read and write no git setting of the host or the user; index_pins.py removes the `GIT_CONFIG*` variables from its own git children by its existing rule, so those children read the home folder of the test and the host's system file, and write nothing. The only setting written is the `--local` setting of a test's own project. The tests pass `mypy --strict --python-version 3.11` with no `Any`, `cast` or `type: ignore` (`Success: no issues found in 4 source files`). They collect at the base, and every case fails there because the files of the ticket do not exist: the helper asserts that they do before each run. With the prototype the three files gave `54 passed`. `pass_at_base` is empty: a new ticket (`spec-bundle.md` 5.4). Twenty-eight mutations name their case; the seat applied nine of them to the prototype (M02, M03, M04, M05, M11, M12, M17, M25 and M28) and ran the case: each failed. The implementing seat writes the patches after its commit.
12. **The plain sentences and `not_built`.** One sentence per case, fifty-four, in `zh-Hant`, each saying what the owner would see when the case passes. `not_built` holds fourteen entries, among them the four the brief requires and the four the rule-only review added. `owner_words` holds six quotations, each found in its row, the answer of order item 0am among them.
13. **The full-suite cells, the boundary, the tier, the profile and the difficulty.** F0 (base clone, host lock) and F1 (worktree, host lock), as `spec-bundle.md` 5.5 and 5.7 require; F1's failure set is a subset of F0's. The boundary creates the sixteen paths of the bundle and the two scripts; `modify` names the two scripts because the gate's grammar needs one `modify` entry; `forbid` holds every published tree, the files of tickets 83 to 87 and `tests/test_gate_index_pins.py`, which must stay unchanged. Tier strict (above). `implementation-standard` with the reviewer `ticket-review` (`doc/runbooks/dispatch-model-profile.md`, selection rule 2); no `HardTicketAssessment`. The manifest's `seat` takes its profile from the registry and its model and effort from `doc/handoffs/2026/workflow-governance/usage-expectation.json`; before the seat starts, the control plane looks up the provider's current model tiers (order item 0x). Difficulty medium: one change of an existing script's scan and argument reading, one new standard-library script of two commands, one fixed shell file.
14. **What must hold at this ticket's dispatch.** Ticket 86 is `INTEGRATED` on `cp/wave3`; at the dispatch base `doc/handoffs/2026/workflow-governance/release-edits/` holds no folder `88`, `refs/heads/publication-0.6.0` names the commit that `.claude-plugin/marketplace.json` pins and V1 at the base prints `verified` with it, and each kept old text occurs once in its target (`workflow-ownership.old` in `Workflow.md`, `agents-ownership.old` in `AGENTS.md`, `tickets-index-template.old` in `template/modules/tickets/README.TEMPLATE.md`), which the control plane checks again. The control plane fills `base` and `branch`, runs the lint with the leaf, makes the read-back with `spec_bundle_readback.py show`, writes the record after the owner's answer with `record`, and runs RED0.

## 實作範圍、依賴與 ticket elements

### 角色指派（必填）

- 流程／Grill／ticket owner：control plane.
- implementation owner：`implementation-standard` seat in the worktree of the Agent Context binding, started with the model and effort of the manifest's `seat`.
- reviewer：`ticket-review` seat in its own worktree.
- **Owner override record**：`N/A`
- `ImplementationHandoff`：this ticket and the bundle `doc/handoffs/2026/workflow-governance/bundle/88-1/` at the digest on the state row, with its confirmation record beside it.
- `ImplementationReturn`：`COMPLETED → ACTION_COMPLETED`／`BLOCKED → HALT`／`CHANGE_DETECTED → REQUIREMENT_CHANGED → Grill`。An acceptance test that cannot pass without contradicting the reference, or the reference contradicting a test, is a `CHANGE_DETECTED` return naming the test and the section; the seat changes neither.

### 前端組合與依賴注入

**N/A reason**：command-line scripts and a git hook; no UI boundary.

- element 路徑：不適用
- 實際原始碼路徑：the paths in the boundary block
- 公開契約／資料模型：the content pin (reference section 1), the lines and exits of the check (section 2), the hook's rules (section 3), the commands, the mark, the lines and exits (sections 4 and 5), the CI line (section 6).

## TDD 設計

The acceptance tests are written; the seat makes them pass and does not change them.

1. 正常行為：`test_write_pins_the_staged_leaf_and_keeps_the_rest_of_the_row`, `test_check_reports_a_stale_content_row_and_write_repairs_it`, `test_a_file_with_both_kinds_is_judged_row_by_row`, `test_a_repository_without_a_commit_pins_its_staged_leaf`, `test_a_commit_whose_row_and_leaf_agree_is_made`, `test_the_fix_the_refusal_names_lets_the_next_commit_through`, `test_a_rebase_is_judged_once_at_its_last_commit`, `test_a_project_without_a_ticket_index_passes_in_one_line`, `test_install_writes_the_files_stages_them_and_turns_the_hook_on`, `test_a_second_install_keeps_what_it_wrote`, `test_an_install_updates_a_copy_it_wrote_after_a_plugin_update`, `test_status_says_on_after_install_and_gives_one_fix_when_the_setting_is_missing`, `test_the_ci_command_judges_the_tip_in_a_clone_of_depth_one_without_hooks`.
2. 規則違反／輸入錯誤：`test_a_commit_whose_row_and_leaf_disagree_is_refused_with_the_code_the_row_and_the_fix`, `test_no_verify_does_not_skip_the_check`, `test_a_branch_created_or_reset_to_a_commit_that_disagrees_is_refused`, `test_a_row_whose_leaf_is_not_in_the_commit_is_refused`, `test_a_sealed_row_whose_leaf_changed_is_refused`, `test_a_sealed_content_row_is_verified_and_never_rewritten`, `test_every_red_row_is_listed_in_order_with_one_fix_line_per_code`, `test_the_check_reads_the_commit_not_the_work_tree_or_the_index`, `test_the_staged_bytes_are_pinned_not_the_work_tree`, the seven refusals of `install`, the five `status` cases, and the usage cases of both scripts.
3. 外部失敗／fail-closed：`test_a_missing_python_or_script_refuses_the_commit`, `test_a_tree_that_names_no_commit_is_a_fault_and_prints_nothing`, `test_a_folder_outside_git_is_a_fault_and_prints_nothing`.
4. 回歸保護：`test_the_existing_tests_pass_unchanged_against_the_new_script`, `test_rows_of_the_commit_kind_are_not_judged_at_a_commit`, `test_only_a_branch_that_moves_is_judged`, the files of cell P1 unchanged, cells X1 and X2, and V1.

### 適用的缺陷類別

| # | 類別 | 是否適用 | 本工單的必要案例 |
| --- | --- | --- | --- |
| 1 | 路徑前綴誤匹配 | 是 | an index at `modules/tickets/README.md`, at `modules/tickets/<a>/<b>/README.md` and at `doc/INDEX.md`, none read; a ref under `refs/heads/` against `HEAD`, `refs/tags/`, `refs/stash` and `refs/remotes/`; a leaf cell resolved as a repository path and relative to its index; a `.githooks` entry other than the four files; a hook file ending in .sample |
| 2 | null／空字串／陣列 | 是 | a project with no ticket index (`COMMIT PASS 0`); a digest cell without a hash; a repository without a commit; `core.hooksPath` unset against set; a mark that is missing against one that cannot be read |
| 3 | 權限繞過 | 是 | `git commit --no-verify`; a branch created or reset to a commit made where the hook did not run; a rebase whose middle commit disagrees; a hooks path or active hooks of the project's own; a file of the project at a path the command writes; a copy changed by hand |
| 4 | Token 格式與比較 | 是 | the kind cell `same-commit` with and without backticks; `sha256:<64 hex>`; an old value of zeros, a new value of zeros and `ref:<target>`; old equal to new |
| 5 | 錯誤碼是否一致 | 是 | the three codes of the check in their order with one `fix:` line per code; `REFUSED <CODE>` lines in table order with `INSTALL REFUSED (<k>)`; `OFF` lines with one `fix:` line and `HOOKS OFF (<n>)`; usage exit 3 with nothing on standard output |
| 6 | 例外是否會拋出 | 是 | a missing Python and a missing script refuse with one line; a revision that names nothing and a folder outside git are exit 2 with nothing on standard output, never a pass |

## 完成定義與證據

Before the dispatch, the control plane fills the manifest's two `<AT_DISPATCH>` values (decision 14), makes the read-back with `spec_bundle_readback.py show`, writes the confirmation record after the owner's answer with `record`, and runs **RED0**: the base runner's `red` on the frozen bundle, `RED VALID`.

- **Order**: the dispatch file gives the steps of the seat instruction, with the runner of the worktree, in this order: `check`, `install` and `red` before the first edit, returning `BLOCKED` at the first exit that is not 0; the code until every cell of the group `tests` exits as expected; the commit; `run` for `base`, `checks` and `final` in manifest order; `verify --candidate` with the last commit; the patches and `mutate`; C1 after the push; `receipt` with the extra cell C1; P9 and E1.
- **CHECK**: five lines, each `OK` or `CLEAN`, the last `EFFORT OK high`. **INSTALL**: the five lines, then `TEST` for the four `tests` entries and `DATA` for the eight data files. **RED**: `RED VALID`, 54 cases, every one failed. RED0 at the dispatch base is the evidence. Before it, the drafting seat ran the base runner's `red` with `base` and `branch` filled in a copy of the manifest: 54 cases collected, `54 failed`, `RED VALID`, each with `AssertionError: the file does not exist`; that is a statement. The draft with `<AT_DISPATCH>` prints `BAD_VALUE base` and `BAD_VALUE branch` at the lint, as every draft does until the control plane fills them; the filled copy printed `LINT PASS`.
- **LOOKUP**: at the dispatch base the control plane runs `ticket_ownership.py lookup` for this leaf, which must print `CANDIDATE` for exactly tickets 18, 65 and 66 and `LOOKUP PASS 3`, and `map --check`, which must pass.
- **P1**, **T1**, **V1** (`verified` with the pin of ticket 86), **L1** (`LINT PASS`): the manifest's cells, exit 0. **X1**, **X2**: their captures are equal byte for byte. **F0**, **F1**: F1's failure set is a subset of F0's.
- **D1**: the manifest's cell D1 prints exactly these lines:

```text
A	doc/handoffs/2026/workflow-governance/release-edits/88/agents-ownership.new
A	doc/handoffs/2026/workflow-governance/release-edits/88/agents-ownership.old
A	doc/handoffs/2026/workflow-governance/release-edits/88/index_pins.py
A	doc/handoffs/2026/workflow-governance/release-edits/88/project-hooks.md
A	doc/handoffs/2026/workflow-governance/release-edits/88/project_hooks.py
A	doc/handoffs/2026/workflow-governance/release-edits/88/reference-transaction
A	doc/handoffs/2026/workflow-governance/release-edits/88/tickets-index-template.new
A	doc/handoffs/2026/workflow-governance/release-edits/88/tickets-index-template.old
A	doc/handoffs/2026/workflow-governance/release-edits/88/workflow-ownership.new
A	doc/handoffs/2026/workflow-governance/release-edits/88/workflow-ownership.old
A	tests/project_hooks_support.py
A	tests/test_index_pins_content_kind.py
A	tests/test_project_hooks_commit.py
A	tests/test_project_hooks_install.py
```

- **Mode**: the runner copies bytes and sets no mode; `release-edits/88/reference-transaction` stays `100644` in this repository, because the command, not git, makes the project's copy executable (`test_install_writes_the_files_stages_them_and_turns_the_hook_on`).
- **VERIFY**: `verify --candidate <candidate>`: exit 0.
- **反向突變證據**: the manifest's `mutations` M01 to M28, each patch written by the seat against its last commit, run by `mutate`: each `MUTATION RED`. The STATEMENT lists each with its sentence. **MH** (by hand, the reviewer, in its review record): at least two patches applied with `git apply` in a disposable clone of the candidate and the named test file run whole, the named case failing; and the time of decision 2: in a scratch project made with an empty global git configuration and `GIT_CONFIG_NOSYSTEM=1`, with one ticket index `modules/tickets/<folder>/README.md` of thirty content rows and their thirty leaves, turned on with the candidate's `project_hooks.py install` and that commit made, five commits that each change one leaf and the digest of its row, each timed as the wall time of the `git commit` process from its start to its exit; the median of the five is at most 1500 ms on this host, and a median above it is a red of the cell. The cell writes the five times and their median, five commits made the same way with `-c core.hooksPath=/dev/null` and their median, and the versions of git and of the Python the hook found.
- **CI evidence** (C1): one run on a commit of this branch with both jobs `success`, the ownership gate step printing `OWNERSHIP PASS`, and `ci/check_registered_failures.py` printing no mismatch line on either job; the acceptance tests run there on Linux and on Windows.
- **Receipt**: built by `receipt` from the captures in the out directory (CHECK, INSTALL, RED, the manifest's cells, the mutations, VERIFY), with `--extra-cell` for C1, `--tool` for the three scripts of the ticket 48 checker (`doc/reviews/workflow-governance/evidence/48/receipt_check.py:17-19`), and a `--statement` whose first line is `return:` and which lists each mutation with its sentence, the F0 and F1 failure sets side by side, and the residue removed. It passes P9 (`python -I -X utf8 doc/reviews/workflow-governance/evidence/48/receipt_check.py <receipt> <worktree>`) and then E1 (`evidence_gate.py <receipt> --repo <worktree> --candidate <candidate> --tool skills/johnny-project-takeover/scripts/index_pins.py --tool skills/johnny-project-takeover/scripts/receipt_fence_check.py --evidence-root <out> --require-cell P1 --require-cell T1 --require-cell RED --require-cell M01 --require-cell V1 --require-cell X2 --require-cell F1`), E1 last.

## 正式環境移植 SOP

- None. Nothing is published; the publication commit and the marketplace pin do not change (V1). After the integration the control plane adds to the carried rows of `REQ-20261120-044` what the release of the next version does with the folder `release-edits/88/` (decision 10), and drafts the reopening of this ticket for items F and G (decisions 1 and 7).

## 完成回寫

- 實際檔案：
- commit：
- WorkProgress：不適用
