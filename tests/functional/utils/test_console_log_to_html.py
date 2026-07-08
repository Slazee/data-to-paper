import pytest
from pathlib import Path

from data_to_paper.utils.console_log_to_html import (
    convert_ansi_to_html, filter_text, convert_console_log_to_html,
)


def test_convert_ansi_to_html_wraps_text_in_html():
    html = convert_ansi_to_html("plain text")
    assert "<html" in html
    assert "plain text" in html


def test_filter_text_removes_error_lines_and_bibtex_and_collapses_newlines():
    text = (
        "line1\n"
        " [31mERROR: None embedding attr.\n"
        "line2\n"
        "This is BibTeX, ignore the rest\n"
        "more\n"
        "\n"
        "\n"
        "\n"
        "end"
    )
    filtered = filter_text(text)
    assert " [31mERROR" not in filtered
    assert "This is BibTeX" not in filtered
    assert "more" not in filtered
    assert "end" not in filtered
    assert filtered == "line1\nline2"


def test_filter_text_collapses_three_or_more_newlines():
    text = "a\n\n\n\nb"
    assert filter_text(text) == "a\nb"


def test_convert_console_log_to_html_creates_html_file(tmp_path):
    log_file = tmp_path / "console.log"
    log_file.write_text("plain text", encoding="utf-8")
    html_file = convert_console_log_to_html(log_file)
    assert html_file == log_file.with_suffix(".html")
    assert html_file.exists()
    assert "<html" in html_file.read_text(encoding="utf-8")


def test_convert_console_log_to_html_raises_for_missing_file(tmp_path):
    missing = tmp_path / "missing.log"
    with pytest.raises(FileNotFoundError):
        convert_console_log_to_html(missing)


def test_convert_console_log_to_html_raises_for_empty_file(tmp_path):
    empty = tmp_path / "empty.log"
    empty.write_text("", encoding="utf-8")
    with pytest.raises(FileNotFoundError):
        convert_console_log_to_html(empty)
