import pytest

from data_to_paper.llm_coding_utils.label_latex_source import (
    DISPLAYITEM_COMMENT_HEADER,
    embed_source_filename_as_comment_in_latex_displayitem,
    extract_source_filename_from_latex_displayitem,
)


def test_extract_source_filename_from_latex_displayitem():
    latex = embed_source_filename_as_comment_in_latex_displayitem("myfile.py") + "table content"
    assert extract_source_filename_from_latex_displayitem(latex) == "myfile.py"


def test_extract_source_filename_returns_none_without_comment():
    assert extract_source_filename_from_latex_displayitem("table content") is None


def test_embed_source_filename_contains_comment():
    latex = embed_source_filename_as_comment_in_latex_displayitem("myfile.py")
    assert latex.startswith(DISPLAYITEM_COMMENT_HEADER)
    assert "myfile.py" in latex
