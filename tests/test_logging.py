"""Check that progress logging leaves search results alone."""

import logging

import pytest
from click.testing import CliRunner

from ptwordfinder.commands.pt_word_finder import calculate_words
from word_counter import calculate_words as script_command


@pytest.mark.parametrize("command", [calculate_words, script_command])
@pytest.mark.parametrize("option, value, mode", [
    ("-w", "hello", "a single word"),
    ("-p", "hello", "a pattern"),
    ("-i", "words.txt", "2 distinct words"),
])
def test_verbose_logging(command, option, value, mode):
    runner = CliRunner()
    root = logging.getLogger()
    before = root.level, list(root.handlers)
    with runner.isolated_filesystem():
        with open("text.txt", "w", encoding="utf8") as text:
            text.write("hello world")
        with open("words.txt", "w", encoding="utf8") as words:
            words.write("hello\nhello\nworld")
        args = ["-s", "text.txt", option, value]
        verbose = runner.invoke(command, ["--verbose", *args])
        default = runner.invoke(command, args)

    assert verbose.exit_code == default.exit_code == 0
    assert verbose.stdout.splitlines()[0] == default.stdout.splitlines()[0]
    assert verbose.stdout.startswith("Found ")
    assert default.stderr == ""
    start, end = verbose.stderr.splitlines()
    assert start == f"Searching for {mode}"
    assert end.startswith("Search completed in ")
    assert (root.level, root.handlers) == before
