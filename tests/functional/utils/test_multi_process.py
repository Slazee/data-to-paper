import operator
import os
import pickle
import tempfile

import pytest

from data_to_paper.utils.multi_process import process_func


def test_process_func_with_queue():
    import multiprocessing
    q = multiprocessing.Queue()
    process_func(q, operator.add, 1, 2)
    assert q.get() == (3, None)


def test_process_func_with_file_path():
    path = os.path.join(tempfile.gettempdir(), "test_process_func.pkl")
    try:
        process_func(path, operator.mul, 3, 4)
        with open(path, "rb") as f:
            result, exception = pickle.load(f)
        assert result == 12
        assert exception is None
    finally:
        if os.path.exists(path):
            os.remove(path)


def test_process_func_exception():
    import multiprocessing
    q = multiprocessing.Queue()
    process_func(q, operator.truediv, 1, 0)
    result, exception = q.get()
    assert result is None
    assert isinstance(exception, ZeroDivisionError)
