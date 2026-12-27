"""Run the interactive examples with the regular pytest suite."""

import doctest

from ptwordfinder.commands import pt_word_finder


def test_word_finder_examples():
    """Keep the examples in sync with the public functions."""
    result = doctest.testmod(pt_word_finder)
    assert result.attempted > 0
    assert result.failed == 0
