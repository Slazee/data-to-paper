import pytest

from data_to_paper.latex.latex_doc import (
    LatexDocument, replace_scientific_exponent_with_latex,
)


@pytest.mark.parametrize("text, expected, with_dollars", [
    ("1.2e-3", "$1.2\\ 10^{-3}$", True),
    ("5e+2", "$5\\ 10^{2}$", True),
    ("1e0", "$10^{0}$", True),
    ("-2.5e+1", "$-2.5\\ 10^{1}$", True),
    ("3.0e4", "3.0\\ 10^{4}", False),
])
def test_replace_scientific_exponent_with_latex(text, expected, with_dollars):
    assert replace_scientific_exponent_with_latex(text, with_dollar_signs=with_dollars) == expected


def test_latex_document_get_document_with_string_content():
    doc = LatexDocument()
    latex = doc.get_document(content="Hello")
    assert r"\documentclass[11pt]{article}" in latex
    assert r"\begin{document}" in latex
    assert "Hello" in latex
    assert r"\end{document}" in latex


def test_latex_document_get_document_with_iterable_content():
    doc = LatexDocument()
    latex = doc.get_document(content=["Section A", "Section B"])
    assert "Section A" in latex
    assert "Section B" in latex


def test_latex_document_get_document_with_dict_content():
    doc = LatexDocument()
    latex = doc.get_document(content={"Intro": "intro text", "Methods": "methods text"})
    assert r"\section*{Intro}" in latex
    assert "intro text" in latex
    assert r"\section*{Methods}" in latex


def test_latex_document_get_document_with_metadata():
    doc = LatexDocument()
    latex = doc.get_document(
        content="Hello",
        title="My Title",
        abstract="A short abstract.",
        author="John Doe",
    )
    assert r"\title{My Title}" in latex
    assert r"\maketitle" in latex
    assert r"\begin{abstract}" in latex
    assert "A short abstract." in latex
    assert r"\author{John Doe}" in latex


def test_latex_document_style_section_without_numbering():
    doc = LatexDocument(section_numbering=False)
    styled = doc._style_section(r"\section{Intro}")
    assert r"\section*{Intro}" in styled


def test_latex_document_style_section_with_numbering():
    doc = LatexDocument(section_numbering=True)
    styled = doc._style_section(r"\section*{Intro}")
    assert r"\section{Intro}" in styled


def test_latex_document_package_names():
    doc = LatexDocument()
    assert "hyperref" in doc.package_names
    assert "amsmath" in doc.package_names
