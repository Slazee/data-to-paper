import json
from pathlib import Path

import pytest

from data_to_paper.research_types.hypothesis_testing.scientific_stage import ScientificStage
from data_to_paper.servers.api_cost import StageToCost


def test_stage_to_cost_total():
    costs = StageToCost({ScientificStage.DATA: 1.2, ScientificStage.GOAL: 2.3})
    assert costs.get_total_cost() == pytest.approx(3.5)
    assert costs.get_total_cost(with_deleted=False) == pytest.approx(3.5)


def test_stage_to_cost_delete_from_stage():
    costs = StageToCost({
        ScientificStage.DATA: 1.0,
        ScientificStage.GOAL: 2.0,
        ScientificStage.PLAN: 3.0,
    })
    costs.delete_from_stage(ScientificStage.GOAL)
    assert ScientificStage.GOAL not in costs
    assert ScientificStage.PLAN not in costs
    assert ScientificStage.DATA in costs
    assert costs[None] == pytest.approx(5.0)
    assert costs.get_total_cost() == pytest.approx(6.0)
    assert costs.get_total_cost(with_deleted=False) == pytest.approx(1.0)


def test_stage_to_cost_save_and_load_from_json(tmp_path):
    costs = StageToCost({ScientificStage.DATA: 1.234, ScientificStage.GOAL: 2.567})
    path = tmp_path / "costs.json"
    costs.save_to_json(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data == {ScientificStage.DATA.value: 1.23, ScientificStage.GOAL.value: 2.57}

    loaded = StageToCost.load_from_json(path)
    assert loaded == {ScientificStage.DATA.value: pytest.approx(1.23), ScientificStage.GOAL.value: pytest.approx(2.57)}


def test_stage_to_cost_as_html():
    costs = StageToCost({ScientificStage.DATA: 1.2, ScientificStage.GOAL: 2.3})
    costs[None] = 0.5
    html = costs.as_html()
    assert "<h2>API usage cost</h2>" in html
    assert "Get Data" in html
    assert "Research Goal" in html
    assert "Deleted stages" in html
    assert "$4.00" in html
