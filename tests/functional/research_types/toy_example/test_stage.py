from data_to_paper.research_types.toy_example.stage import DemoStages


def test_demo_stages_values_and_resettable():
    assert DemoStages.DATA.value == "Get Data"
    assert DemoStages.DATA.resettable is False
    assert DemoStages.CODE.value == "Write Code"
    assert DemoStages.CODE.resettable is True
    assert DemoStages.WRITING.value == "Write Abstract"
    assert DemoStages.COMPILE.value == "Compile pdf"


def test_demo_stages_ordering():
    assert DemoStages.GOAL < DemoStages.CODE
    assert DemoStages.CODE < DemoStages.WRITING
    assert DemoStages.DATA == DemoStages.DATA
    assert DemoStages.COMPILE > DemoStages.WRITING
