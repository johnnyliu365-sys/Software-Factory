"""Per-user Johnny root layout.

Every path derives from one base directory so a disposable override
(`JOHNNY_ROOT`) relocates the entire runtime for qualification, and the
canonical per-user location is used only when no override exists.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path
from typing import Self

from pydantic import BaseModel, ConfigDict, model_validator

_ENVIRONMENT_KEY = "JOHNNY_ROOT"
_DEFAULT_DIRECTORY_NAME = "JohnnyRouter"
_JOURNAL_FILE_NAME = "install-journal.jsonl"
_LEDGER_FILE_NAME = "ledger.json"

_OWNED_DIRECTORY_NAMES: tuple[str, ...] = (
    "plugin",
    "venv",
    "launcher",
    "queue",
    "telemetry",
)


class _StrictModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        strict=True,
        revalidate_instances="always",
        arbitrary_types_allowed=True,
    )


class JohnnyRootLayout(_StrictModel):
    """One absolute per-user root; every owned path is derived, never configured."""

    base: Path

    @model_validator(mode="after")
    def base_is_absolute(self) -> Self:
        if not self.base.is_absolute():
            raise ValueError("the Johnny root must be an absolute path")
        return self

    @classmethod
    def resolve(cls, environ: Mapping[str, str] | None = None) -> "JohnnyRootLayout":
        """Resolve the override root when present, else the canonical per-user root."""

        source = os.environ if environ is None else environ
        override = source.get(_ENVIRONMENT_KEY)
        if override:
            return cls(base=Path(override))
        local_app_data = source.get("LOCALAPPDATA")
        if not local_app_data:
            raise ValueError("LOCALAPPDATA is required to locate the per-user root")
        return cls(base=Path(local_app_data) / _DEFAULT_DIRECTORY_NAME)

    @property
    def plugin_root(self) -> Path:
        return self.base / "plugin"

    @property
    def venv_root(self) -> Path:
        return self.base / "venv"

    @property
    def launcher_root(self) -> Path:
        return self.base / "launcher"

    @property
    def queue_root(self) -> Path:
        return self.base / "queue"

    @property
    def telemetry_root(self) -> Path:
        return self.base / "telemetry"

    @property
    def runtime_root(self) -> Path:
        return self.base / "runtime"

    @property
    def venv_python(self) -> Path:
        return self.venv_root / "Scripts" / "python.exe"

    @property
    def runtime_entry(self) -> Path:
        return self.runtime_root / "johnny_router_entry.py"

    @property
    def journal_path(self) -> Path:
        return self.base / _JOURNAL_FILE_NAME

    @property
    def ledger_path(self) -> Path:
        return self.base / _LEDGER_FILE_NAME

    def owned_receipt_path(self, receipt: str) -> Path:
        """Map one ledger receipt to its owned directory; foreign names stay out."""

        if receipt not in _OWNED_DIRECTORY_NAMES and receipt != "runtime":
            raise ValueError("unknown owned receipt name")
        return self.base / receipt


__all__ = [
    "JohnnyRootLayout",
]
