from types import SimpleNamespace

from data_to_paper.research_types.hypothesis_testing.literature_search import (
    GoalLiteratureSearchReviewGPT,
    WritingLiteratureSearchReviewGPT,
)


def test_goal_literature_search_default_attributes():
    assert GoalLiteratureSearchReviewGPT.conversation_name == "Literature Search for Goal"
    assert GoalLiteratureSearchReviewGPT.goal_noun == "literature search queries"
    assert "dataset" in GoalLiteratureSearchReviewGPT.requested_keys
    assert "data_file_descriptions_no_headers" in GoalLiteratureSearchReviewGPT.background_product_fields


def test_writing_literature_search_get_abstract_and_title():
    products = SimpleNamespace(
        get_abstract=lambda: "abstract text",
        get_title=lambda: "title text",
    )
    gpt = object.__new__(WritingLiteratureSearchReviewGPT)
    gpt.products = products
    assert gpt.get_abstract() == "abstract text"
    assert gpt.get_title() == "title text"
