"""Ticket 85 revision05 acceptance: what the block of the answers leaves as it was, and what it stands on.

A bundle without the key `cases` gets the bytes it got before: the read-back cases of ticket 85 pass against the
new script beside the lint of the list, and every bundle committed in this repository without the key gets the
same lines and the same read-back from the new script as from the published one. The reference of the list that
the script reads states what the script reads of it, the new reference states the block, and the kept edit of the
scripts README still finds its old text.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

from spec_bundle_readback_support import BRANCH, obj, run, write_manifest
from spec_bundle_readback_cases_support import (
    COMMITTED_BUNDLES,
    LIST_REFERENCE,
    NEW_REFERENCE,
    NEW_SCRIPT,
    PUBLISHED_README,
    README_NEW,
    README_OLD,
    REPO_ROOT,
    new_readback,
    published_readback,
    scripts_beside,
)

PATCHED_RUN = (
    "import pathlib, sys\n"
    "sys.path.insert(0, 'tests')\n"
    "import spec_bundle_readback_support\n"
    "spec_bundle_readback_support.READBACK = pathlib.Path(sys.argv[1])\n"
    "import pytest\n"
    "raise SystemExit(pytest.main(['-q', '-p', 'no:cacheprovider', '--color=no', *sys.argv[2:]]))\n"
)

# What the script reads of the list, as the reference of ticket 83 states it (spec-bundle.md, section 7).
LIST_STATEMENTS = (
    "The list is the file modules/tickets/CASES.md of the project, beside its ticket leaves;",
    "    | id | state | case | closed because |\n    | --- | --- | --- | --- |\n",
    "The file is cut into lines at each LF, and one CR at the end of a line is removed.",
    "A table line is a line that, with white space at both ends removed, starts with `|`;",
    "A table line must also end with `|`; its cells are the text between its first and its last `|`, cut at each"
    " `|`, each with white space at both ends removed.",
    "- The first table line is the header: exactly the four cells `id`, `state`, `case` and `closed because`, in"
    " this order.",
    "- The second table line is the rule: four cells, each one or more `-`, with an optional `:` at either end.",
    "- Each later table line is a row of four cells.",
    "The id of the k-th row is `C<k>`, where `<k>` is the row's place counted from 1 (rule V15)",
    "The state is `open` or `closed`.",
    "The case is a plain sentence of rule V13 that names one case to test.",
    "- **V13 Plain sentence.** A string that is not blank, has no white space at either end, is at most 200 characters"
    " (Unicode code points) long, holds no character of the Unicode general categories `Cc`, `Cf`, `Co`, `Cs`, `Cn`,"
    " `Zl` and `Zp`",
    "or `does_not_apply`, a plain sentence of V13 that says why the row's case is not a case of this revision.",
    "| `list_sha256` | string | the sha256 of the bytes of the list at the manifest's base, as git holds them"
    " (rule V3) |",
    '- `{"row": "C1", "covered_by": ["<case>", ...]}`: the row is covered by these cases of the bundle. A covering'
    " case is the `case` of an entry of `sentences`,",
    "or an entry of `pass_at_base`, a case that already passes at the base and pins behaviour that the revision"
    " keeps.",
    '- `{"row": "C2", "does_not_apply": "<reason>"}`: the row\'s case is not a case of this revision, for the'
    " reason given, written in the language of `sentence_language`.",
    "It runs `git ls-tree -z <base> -- modules/tickets/` there, which lists the entries of the folder"
    " modules/tickets at the base.",
    "A list's entry of mode `100644` or `100755` and type `blob` is the list, whose bytes `git cat-file blob"
    " <object id>` gives;",
    "`GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`,"
    " `GIT_COMMON_DIR`, `GIT_NAMESPACE` and `GIT_PREFIX`",
    "When no directory holds one, the bundle is in no git work tree: a bundle without `cases` is compared with"
    " nothing and gets no line of this section, and a bundle with `cases` gets `CASES_LIST_UNREADABLE cases`",
    "Whether and how the read-back shows them is the matter of spec-bundle-readback.md.",
    "The lint checks that each open row of the list at the base has exactly one answer, that each answer names an open"
    " row, that a covering case is a case that the bundle names in `sentences` or `pass_at_base`, that a reason is given"
    " and is a plain sentence, and that the answers name the list at the base by its sha256.",
)

# What the new reference states of the block (spec-bundle-readback.md, section 3).
BLOCK_STATEMENTS = (
    "5. Only when the manifest holds the key `cases`: the block of the answers",
    "| heading of the answers | `Answers to the list of cases to test` | `要測的情況清單的回答` |",
    "| label list | `list` | `清單` |",
    "| list value | `modules/tickets/CASES.md at the base, sha256 <sha256>` |"
    " `modules/tickets/CASES.md，基準提交裡的版本，指紋（sha256）：<sha256>` |",
    "| label answers | `answers` | `回答` |",
    '| answers value | `<open> open rows: <covered> covered by tests of this ticket, <na> answered "does not apply";'
    " <closed> closed rows, which take no answer` | `開著的列 <open> 列：測試涵蓋 <covered> 列，回答不適用 <na> 列；"
    "已關閉的列 <closed> 列，不必回答` |",
    "| answer headers | `#`, `Case to test`, `This ticket's answer` | `#`, `要測的情況`, `這張票的回答` |",
    "| cover with a sentence | `covered by S<i>: <text>` | `涵蓋：S<i> <text>` |",
    "| cover without a sentence | `covered by a test that passes at the base, which has no sentence: <name>` |"
    " `涵蓋：基準提交時就通過的測試 <name>（沒有句子）` |",
    "| does not apply | `does not apply: <reason>` | `不適用：<reason>` |",
    "| closing of the answers | `This part only lists the answer to each row: no program checks that a covering"
    " test truly tests its row, or that a reason holds.` | `這一段只列出每一列的回答：沒有程式檢查涵蓋的測試是否真的測到"
    "那一列，也沒有檢查不適用的理由是否成立。` |",
    "`CASES_LIST_DIFFERS modules/tickets/CASES.md: the base holds no list, and cases answers one; to fix: make the"
    " read-back with the lint of the list beside this script and the bundle's repository as --repo`",
    "`CASES_LIST_DIFFERS modules/tickets/CASES.md: the list at the base has sha256 <sha256>, not"
    " cases.list_sha256; to fix: answer the open rows of the list at the base again and write this sha256`",
    "`UNSHOWABLE cases.answers[<i>].covered_by[<j>]: U+<hex>`",
)


def test_the_read_back_cases_of_ticket_85_pass_against_the_new_script(tmp_path: Path) -> None:
    script = scripts_beside(tmp_path / "scripts")
    completed = subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8",
            "-c",
            PATCHED_RUN,
            str(script),
            "tests/test_spec_bundle_readback_show.py",
            "tests/test_spec_bundle_readback_record.py",
            "tests/test_spec_bundle_readback_unit.py",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        check=False,
    )
    output = completed.stdout.decode("utf-8", errors="backslashreplace")
    assert completed.returncode == 0, output
    assert " passed" in output and " failed" not in output, output


def committed_bundles() -> list[Path]:
    """Every bundle directory committed under doc/handoffs without the key `cases`, in path order."""
    found: list[Path] = []
    for manifest in sorted(COMMITTED_BUNDLES.glob("*/*/bundle/*/manifest.json")):
        if "cases" not in obj(json.loads(manifest.read_bytes().decode("utf-8"))):
            found.append(manifest.parent)
    return found


def same_answer(script: Path, bundle: Path, out_folder: Path) -> bool:
    """The new script and the published one give the same exit, lines and read-back for `bundle`; True when written."""
    out_folder.mkdir(parents=True)
    new_out = out_folder / "new.md"
    published_out = out_folder / "published.md"
    args = ("show", "--bundle", str(bundle), "--repo", str(REPO_ROOT))
    new = new_readback(script, *args, "--out", str(new_out))
    published = published_readback(*args, "--out", str(published_out))
    assert (new.code, new.raw) == (published.code, published.raw), f"{bundle}\n{new.explain()}\n{published.explain()}"
    assert new_out.exists() == published_out.exists(), bundle
    if new_out.exists():
        assert new_out.read_bytes() == published_out.read_bytes(), bundle
    return new_out.exists()


def test_every_committed_bundle_without_answers_gets_the_bytes_of_the_published_script(tmp_path: Path) -> None:
    script = scripts_beside(tmp_path / "scripts")
    head = run(["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"]).stdout.strip()
    bundles = committed_bundles()
    assert len(bundles) >= 10, bundles
    written = 0
    for number, bundle in enumerate(bundles):
        written += same_answer(script, bundle, tmp_path / f"as-committed-{number}")
        filled = tmp_path / f"filled-{number}" / bundle.name
        shutil.copytree(bundle, filled)
        manifest = obj(json.loads((filled / "manifest.json").read_bytes().decode("utf-8")))
        manifest["base"] = head
        manifest["branch"] = BRANCH
        write_manifest(filled, manifest)
        written += same_answer(script, filled, tmp_path / f"filled-out-{number}")
    # The frozen bundles 83-4, 85-1, 86-1 and 86-2, whose bases are fixed, are read back as committed.
    assert written >= 4, written


def require_the_script() -> None:
    """Every case fails at the base, for the right reason, while the new script does not exist."""
    assert NEW_SCRIPT.is_file(), "the script does not exist"


def test_the_reference_of_the_list_states_what_this_script_reads() -> None:
    require_the_script()
    assert LIST_REFERENCE.is_file(), f"the reference of the list does not exist: {LIST_REFERENCE}"
    text = LIST_REFERENCE.read_bytes().decode("utf-8")
    missing = [statement for statement in LIST_STATEMENTS if text.count(statement) != 1]
    assert not missing, missing


def test_the_new_reference_states_the_block_its_words_and_its_refusals() -> None:
    require_the_script()
    assert NEW_REFERENCE.is_file(), f"the new reference does not exist: {NEW_REFERENCE}"
    text = NEW_REFERENCE.read_bytes().decode("utf-8")
    missing = [statement for statement in BLOCK_STATEMENTS if statement not in text]
    assert not missing, missing


def test_the_kept_edit_finds_its_old_text_once_in_the_published_scripts_readme() -> None:
    require_the_script()
    assert README_OLD.is_file() and README_NEW.is_file(), "the kept edit does not exist"
    old = README_OLD.read_bytes()
    new = README_NEW.read_bytes()
    assert PUBLISHED_README.read_bytes().count(old) == 1
    assert new.startswith(old[:-1]) and new.endswith(b"\n") and new != old
    assert b"`cases`" in new and b"`CASES_LIST_DIFFERS`" in new
