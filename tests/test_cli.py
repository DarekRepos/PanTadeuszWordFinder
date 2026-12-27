"""Exercise the Click group used by the installed ptwordf command."""

from click.testing import CliRunner

from ptwordfinder.main import cli


def test_calculate_words_from_cli(tmp_path):
    """Count words through the command group, including command registration."""
    text = tmp_path / "sample.txt"
    text.write_text("Pan Tadeusz\nPan", encoding="utf-8")

    result = CliRunner().invoke(
        cli, ["calculate-words", "--single-word", "Pan", "--searched-file", str(text)]
    )

    assert result.exit_code == 0, result.output
    assert "Found 'Pan' 2 times" in result.output
