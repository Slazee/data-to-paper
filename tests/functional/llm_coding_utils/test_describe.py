import numpy as np
import pandas as pd
import pytest

from data_to_paper.llm_coding_utils.describe import (
    describe_value, describe_df, df_to_numerically_labeled_latex,
)


@pytest.mark.parametrize("value, expected", [
    (None, "None"),
    ("hello", "'hello'"),
    (True, "True"),
    (42, "42"),
    (3.14, "3.14"),
    ([1, 2, "a"], "[1, 2, 'a']"),
    ({"a": 1}, "{'a': 1}"),
    ((1, 2), "(1, 2)"),
])
def test_describe_value_python_types(value, expected):
    assert describe_value(value) == expected


def test_describe_value_dataframe():
    df = pd.DataFrame({"a": [1, 2]})
    assert describe_value(df) == "DataFrame(shape=(2, 1), columns=Index(['a'], dtype='object'))"


def test_describe_value_series():
    s = pd.Series([1, 2, 3], name="x")
    assert describe_value(s) == "Series(shape=(3,), type=int64)"


def test_describe_value_ndarray():
    arr = np.array([1.0, 2.0])
    assert describe_value(arr) == "np.ndarray(shape=(2,), dtype=float64)"


def test_describe_value_custom_object():
    class Thing:
        def __str__(self):
            return "thing"

    assert describe_value(Thing()) == "thing"


def test_describe_df_fits_within_limits():
    df = pd.DataFrame({
        "num": [1, 2, 3, 4, 5],
        "text": ["a", "b", "c", "d", "e"],
    })
    result = describe_df(df, max_rows_and_columns_to_show=(10, 10))
    assert "num" in result
    assert "text" in result
    assert "... total" not in result  # because num lines (5) <= max_rows (10)


def test_describe_df_truncates_shape_when_too_many_columns():
    df = pd.DataFrame({f"col_{i}": [1, 2] for i in range(10)})
    result = describe_df(df, max_rows_and_columns_to_show=(10, 5))
    assert "DataFrame(shape=(2, 10)" in result


def test_describe_df_truncates_rows_when_too_many():
    df = pd.DataFrame({"a": range(20)})
    result = describe_df(df, max_rows_and_columns_to_show=(5, 5))
    assert "... total 20 rows" in result
    assert "@@<0>@@" in result
    assert "@@<2>@@" in result


def test_df_to_numerically_labeled_latex():
    df = pd.DataFrame({"a": [1, 2], "b": [3.1, 4.2]})
    latex = df_to_numerically_labeled_latex(df)
    assert r"\begin{tabular}" in latex
    assert r"\end{tabular}" in latex
    assert "@@<" in latex
