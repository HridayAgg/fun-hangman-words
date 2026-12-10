"""Tests for the command-line entry point."""

import runpy
import sys

import pytest

from fun_hangman_words import __version__
from fun_hangman_words.cli import build_parser, main


def test_parser_defaults_name_to_world():
    assert build_parser().parse_args([]).name == "world"


def test_parser_accepts_a_name():
    assert build_parser().parse_args(["factory"]).name == "factory"


def test_parser_rejects_unknown_option():
    with pytest.raises(SystemExit) as excinfo:
        build_parser().parse_args(["--nope"])
    assert excinfo.value.code == 2


def test_parser_rejects_extra_positionals():
    with pytest.raises(SystemExit) as excinfo:
        build_parser().parse_args(["one", "two"])
    assert excinfo.value.code == 2


def test_version_flag_prints_version_and_exits_zero(capsys):
    with pytest.raises(SystemExit) as excinfo:
        build_parser().parse_args(["--version"])
    assert excinfo.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_help_flag_exits_zero(capsys):
    with pytest.raises(SystemExit) as excinfo:
        build_parser().parse_args(["--help"])
    assert excinfo.value.code == 0
    assert "usage:" in capsys.readouterr().out.lower()


def test_main_prints_greeting_and_returns_zero(capsys):
    assert main(["ci"]) == 0
    assert capsys.readouterr().out == "hello, ci\n"


def test_main_defaults_to_world(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out == "hello, world\n"


def test_main_rejects_unknown_option(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--bogus"])
    assert excinfo.value.code == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "bogus" in captured.err


def test_module_entry_point_runs(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["fun_hangman_words.cli"])
    # runpy warns when re-executing an already imported module as __main__.
    monkeypatch.delitem(sys.modules, "fun_hangman_words.cli")
    with pytest.raises(SystemExit) as excinfo:
        runpy.run_module("fun_hangman_words.cli", run_name="__main__")
    assert excinfo.value.code == 0
    assert capsys.readouterr().out == "hello, world\n"
