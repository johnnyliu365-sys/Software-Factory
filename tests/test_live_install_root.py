"""L1 closure tests: Johnny root layout."""

from __future__ import annotations

import unittest
from pathlib import Path

from pydantic import ValidationError

from library.local_orchestration.johnny_root_layout import JohnnyRootLayout


class JohnnyRootLayoutTests(unittest.TestCase):
    def test_override_and_default_resolution(self) -> None:
        with self.subTest(source="override"):
            layout = JohnnyRootLayout.resolve(
                {"JOHNNY_ROOT": "C:\\disposable\\jr", "LOCALAPPDATA": "C:\\x"}
            )
            self.assertEqual(layout.base, Path("C:/disposable/jr"))
        with self.subTest(source="default"):
            layout = JohnnyRootLayout.resolve({"LOCALAPPDATA": "C:\\Users\\u\\AppData\\Local"})
            self.assertEqual(
                layout.base, Path("C:/Users/u/AppData/Local/JohnnyRouter")
            )
        with self.subTest(source="missing_localappdata"):
            with self.assertRaises(ValueError):
                JohnnyRootLayout.resolve({})

    def test_every_owned_path_derives_from_base(self) -> None:
        layout = JohnnyRootLayout(base=Path("C:/disposable/jr"))
        derived = (
            layout.plugin_root,
            layout.venv_root,
            layout.launcher_root,
            layout.queue_root,
            layout.telemetry_root,
            layout.runtime_root,
            layout.venv_python,
            layout.runtime_entry,
            layout.journal_path,
            layout.ledger_path,
        )
        for path in derived:
            with self.subTest(path=str(path)):
                self.assertTrue(str(path).startswith(str(layout.base)))
        self.assertEqual(layout.owned_receipt_path("plugin"), layout.plugin_root)
        with self.assertRaises(ValueError):
            layout.owned_receipt_path("..\\escape")

    def test_relative_base_is_untypable(self) -> None:
        with self.assertRaises(ValidationError):
            JohnnyRootLayout(base=Path("relative/root"))


if __name__ == "__main__":
    unittest.main()
