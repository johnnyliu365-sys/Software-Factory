"""Ticket 83 revision04 acceptance: the six names of spec_bundle_runner.py that ticket_ownership.py imports
from it, held by contract (reference section 5.8; the carried row "ticket 84 code review (runner names)").

A change of one of these names without ticket_ownership.py is a red here. The runner is loaded as a
module without writing bytecode beside it, and removed from `sys.modules` afterwards.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from collections.abc import Iterator
from types import ModuleType

import pytest

from spec_bundle_support import RUNNER


@pytest.fixture(name="module")
def fixture_module() -> Iterator[ModuleType]:
    name = "spec_bundle_runner_contract_t83"
    written = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location(name, RUNNER)
        assert spec is not None and spec.loader is not None
        loaded = importlib.util.module_from_spec(spec)
        sys.modules[name] = loaded
        spec.loader.exec_module(loaded)
        yield loaded
    finally:
        sys.modules.pop(name, None)
        sys.dont_write_bytecode = written


def name_of(module: ModuleType, name: str) -> object:
    assert hasattr(module, name), f"spec_bundle_runner.py has no {name}"
    value: object = getattr(module, name)
    return value


def parsed(module: ModuleType, body: str) -> tuple[object, object, object, object]:
    parse_block = name_of(module, "parse_block")
    assert callable(parse_block)
    boundary: object = parse_block(body)
    return (
        getattr(boundary, "modify"),
        getattr(boundary, "create"),
        getattr(boundary, "delete"),
        getattr(boundary, "forbid"),
    )


def test_block_finds_the_body_of_the_first_boundary_block(module: ModuleType) -> None:
    block = name_of(module, "BLOCK")
    assert isinstance(block, re.Pattern)
    text = "intro ```johnny-boundary\r\nmodify = a.md\n```\n```johnny-boundary\nmodify = b.md\n```\n"
    found = block.search(text)
    assert found is not None
    assert found.group(1) == "modify = a.md\n"
    assert block.search("```johnny-boundary-x\nmodify = a.md\n```\n") is None
    assert block.search("```johnny-ownership\nfeature = a\n```\n") is None


def test_parse_block_gives_the_four_lists_in_the_order_written(module: ModuleType) -> None:
    body = "# note\nmodify = a.md\nmodify = docs/\ncreate = b/*.md\ndelete = c.md\nforbid = secret/\n"
    assert parsed(module, body) == (("a.md", "docs/"), ("b/*.md",), ("c.md",), ("secret/",))


@pytest.mark.parametrize(
    "body",
    ["create = a.md\n", "modify = a.md\nmodify = a.md\n", "modify = a.md\nowner = me\n", "modify = /a.md\n"],
    ids=["no-modify", "twice", "unknown-key", "leading-slash"],
)
def test_a_block_that_does_not_parse_raises_boundary_unparsable(module: ModuleType, body: str) -> None:
    unparsable = name_of(module, "BoundaryUnparsable")
    assert isinstance(unparsable, type) and issubclass(unparsable, Exception)
    parse_block = name_of(module, "parse_block")
    assert callable(parse_block)
    with pytest.raises(unparsable):
        parse_block(body)


@pytest.mark.parametrize(
    ("entry", "components"),
    [
        ("a/b.md", ("a", "b.md")),
        ("a/b/", ("a", "b", "**")),
        ("a/*.md", ("a", "*.md")),
        ("", None),
        ("/a", None),
        ("a\\b", None),
        ("a//b", None),
        ("a/../b", None),
        ("a/**/b", None),
    ],
    ids=["file", "directory", "wildcard", "empty", "leading-slash", "backslash", "empty-segment", "dot-dot", "inner-recursive"],
)
def test_pattern_components_cuts_an_entry_as_the_boundary_gate_does(
    module: ModuleType, entry: str, components: tuple[str, ...] | None
) -> None:
    pattern_components = name_of(module, "pattern_components")
    assert callable(pattern_components)
    result: object = pattern_components(entry)
    assert result == components


def test_recursive_is_the_component_of_a_trailing_slash(module: ModuleType) -> None:
    assert name_of(module, "RECURSIVE") == "**"


def test_wildcards_are_the_three_pattern_characters(module: ModuleType) -> None:
    assert name_of(module, "WILDCARDS") == ("*", "?", "[")
