import pytest
import pandas as pd

from data_to_paper.utils.iterators import interleave, apply_deeply


@pytest.mark.parametrize("iterators, expected", [
    ([[1, 2, 3], [4, 5, 6]], [1, 4, 2, 5, 3, 6]),
    ([[1, 2, 3], [4, 5], [7, 8, 9, 10]], [1, 4, 7, 2, 5, 8, 3, 9, 10]),
    ([[1, 2], [3, 4], [5, 6], [7, 8]], [1, 3, 5, 7, 2, 4, 6, 8]),
    ([[], [1, 2]], [1, 2]),
    ([[1, 2], []], [1, 2]),
])
def test_interleave(iterators, expected):
    assert list(interleave(*iterators)) == expected


def test_apply_deeply_on_nested_dict_and_list():
    data = {"a": [1, 2], "b": (3, 4), "c": {5, 6}}
    result = apply_deeply(data, lambda x: x + 1)
    assert result == {"a": [2, 3], "b": (4, 5), "c": {6, 7}}


def test_apply_deeply_with_should_apply():
    data = {"a": "x", "b": 1}
    result = apply_deeply(data, str.upper, should_apply=lambda x: isinstance(x, str))
    assert result == {"a": "X", "b": 1}


def test_apply_deeply_on_pandas_series():
    series = pd.Series(["x", "y", "z"])
    result = apply_deeply(series, str.upper, should_apply=lambda x: isinstance(x, str))
    assert list(result) == ["X", "Y", "Z"]
