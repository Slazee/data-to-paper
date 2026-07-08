import pytest

from data_to_paper.conversation.stage import (
    Stage, get_all_keys_following_stage, delete_all_stages_following_stage,
)


class SampleStage(Stage):
    A = ("Stage A", True)
    B = ("Stage B", True)
    C = ("Stage C", False)


def test_stage_value_and_resettable():
    assert SampleStage.A.value == "Stage A"
    assert SampleStage.A.resettable is True
    assert SampleStage.C.resettable is False


def test_get_all_keys_following_stage_with_stage_keys():
    data = {SampleStage.A: 1, SampleStage.B: 2, SampleStage.C: 3}
    keys = get_all_keys_following_stage(data, SampleStage.A)
    assert SampleStage.A in keys
    assert SampleStage.B in keys
    assert SampleStage.C in keys


def test_get_all_keys_following_stage_include_stage_false():
    data = {SampleStage.A: 1, SampleStage.B: 2, SampleStage.C: 3}
    keys = get_all_keys_following_stage(data, SampleStage.A, include_stage=False)
    assert SampleStage.A not in keys
    assert SampleStage.B in keys
    assert SampleStage.C in keys


def test_get_all_keys_following_stage_with_string_keys():
    data = {"Stage A": 1, "Stage B": 2, "Stage C": 3}
    keys = get_all_keys_following_stage(data, SampleStage.A)
    assert "Stage A" in keys
    assert "Stage B" in keys
    assert "Stage C" in keys


def test_get_all_keys_following_stage_with_invalid_string_key():
    data = {"Unknown Stage": 1}
    with pytest.raises(ValueError):
        get_all_keys_following_stage(data, SampleStage.A)


def test_delete_all_stages_following_stage():
    data = {SampleStage.A: 1, SampleStage.B: 2, SampleStage.C: 3}
    delete_all_stages_following_stage(data, SampleStage.B)
    assert SampleStage.A in data
    assert SampleStage.B not in data
    assert SampleStage.C not in data
