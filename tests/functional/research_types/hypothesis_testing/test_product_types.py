from data_to_paper.research_types.hypothesis_testing.product_types import (
    GoalAndHypothesisProduct, NoveltyAssessmentProduct,
    HypothesisTestingPlanProduct, MostSimilarPapersProduct,
    NoveltySummaryProduct,
)
from data_to_paper.servers.custom_types import Citation


class MockCitation(Citation):
    @property
    def bibtex_id(self):
        return "mock_id"

    @property
    def title(self):
        return "Mock Title"

    @property
    def journal_and_year(self):
        return "Nature (2024)"

    @property
    def tldr(self):
        return "A short summary"


def test_goal_and_hypothesis_product_formatted_text():
    product = GoalAndHypothesisProduct(
        value="# Research Goal\n# Hypothesis"
    )
    text = product._get_content_as_formatted_text(level=1, view_purpose=None)
    assert "## Research Goal" in text
    assert "## Hypothesis" in text


def test_novelty_assessment_product_formatted_text():
    product = NoveltyAssessmentProduct(value={
        "similarities": ["similar finding"],
        "differences": ["different scope"],
        "choice": "novel",
        "explanation": "because",
    })
    text = product._get_content_as_formatted_text(level=1, view_purpose=None)
    assert "Similarities" in text
    assert "similar finding" in text
    assert "Differences" in text
    assert "different scope" in text
    assert "Choice" in text
    assert "novel" in text
    assert "Explanation" in text
    assert "because" in text


def test_hypothesis_testing_plan_product_formatted_text():
    product = HypothesisTestingPlanProduct(value={
        "ISSUES": {"issue1": "description1"},
        "HYPOTHESES": {"h1 > h2?": "t-test"},
    })
    text = product._get_content_as_formatted_text(level=1, view_purpose=None)
    assert "Statistical considerations" in text
    assert "issue1" in text
    assert "description1" in text
    assert "Hypotheses" in text
    assert "h1 > h2?" in text
    assert "t-test" in text


def test_most_similar_papers_product_formatted_text():
    product = MostSimilarPapersProduct(value=[MockCitation()])
    text = product._get_content_as_formatted_text(level=1, view_purpose=None)
    assert "mock_id" in text
    assert "Mock Title" in text
    assert "Nature (2024)" in text
    assert "A short summary" in text


def test_most_similar_papers_product_html():
    product = MostSimilarPapersProduct(value=[MockCitation()])
    html = product._get_content_as_html(level=1)
    assert "<b>ID</b>: mock_id" in html
    assert "<b>Title</b>: Mock Title" in html


def test_novelty_summary_product_validity_and_text():
    similar = MostSimilarPapersProduct(value=[MockCitation()])
    assessment = NoveltyAssessmentProduct(value={
        "similarities": ["sim"],
        "differences": ["diff"],
        "choice": "novel",
        "explanation": "because",
    })
    summary = NoveltySummaryProduct(most_similar_papers=similar, novelty_assessment=assessment)

    assert summary.is_valid()
    text = summary._get_content_as_formatted_text(level=1, view_purpose=None)
    assert "Papers Most Similar" in text
    assert "Similarities" in text

    assert not NoveltySummaryProduct().is_valid()
