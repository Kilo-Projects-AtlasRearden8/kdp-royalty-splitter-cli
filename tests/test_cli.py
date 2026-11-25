"""Smoke tests for the CLI entry point."""

import subprocess
import sys
import unittest


class TestCLI(unittest.TestCase):
    def test_help_exits_zero(self):
        result = subprocess.run(
            [sys.executable, "-m", "kdp_splitter.cli", "--help"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("add-book", result.stdout)
        self.assertIn("import-sales", result.stdout)
        self.assertIn("report", result.stdout)
        self.assertIn("export", result.stdout)
        self.assertIn("list-books", result.stdout)

    def test_missing_command_fails(self):
        result = subprocess.run(
            [sys.executable, "-m", "kdp_splitter.cli"],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
