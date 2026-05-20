"""Tests for CLI output helpers and stderr/stdout separation."""

import sys
from io import StringIO

from src.cli.output import stdout, stderr, fail


class TestOutputHelpers:
    def test_stdout_writes_to_stdout(self):
        """Data output goes to stdout."""
        captured = StringIO()
        sys.stdout = captured
        stdout("hello world")
        sys.stdout = sys.__stdout__
        assert captured.getvalue() == "hello world\n"

    def test_stderr_writes_to_stderr(self):
        """Error output goes to stderr."""
        captured = StringIO()
        sys.stderr = captured
        stderr("error message")
        sys.stderr = sys.__stderr__
        assert captured.getvalue() == "error message\n"

    def test_fail_exits_with_code(self):
        """fail() prints to stderr and exits."""
        captured = StringIO()
        sys.stderr = captured
        try:
            fail("something broke", exit_code=2)
        except SystemExit as e:
            assert e.code == 2
        sys.stderr = sys.__stderr__
        assert "error: something broke" in captured.getvalue()

    def test_stdout_separate_from_stderr(self):
        """Data and errors go to different streams."""
        out = StringIO()
        err = StringIO()
        sys.stdout = out
        sys.stderr = err
        stdout("data output")
        stderr("error output")
        sys.stdout = sys.__stdout__
        sys.stderr = sys.__stderr__
        assert out.getvalue() == "data output\n"
        assert err.getvalue() == "error output\n"
