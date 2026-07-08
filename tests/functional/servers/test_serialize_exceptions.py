import openai
import pytest

from data_to_paper.servers.serialize_exceptions import (
    serialize_exception, is_exception, de_serialize_exception,
)


def test_serialize_exception():
    exc = ValueError("message")
    serialized = serialize_exception(exc)
    assert serialized == {"is_exception": True, "type": "ValueError", "args": ("message",)}
    assert is_exception(serialized)


def test_is_exception_false_for_non_exception_dict():
    assert not is_exception({"is_exception": False})
    assert not is_exception({"type": "ValueError"})


def test_de_serialize_builtin_exception():
    serialized = serialize_exception(ValueError("foo"))
    exc = de_serialize_exception(serialized)
    assert isinstance(exc, ValueError)
    assert exc.args == ("foo",)


def test_de_serialize_openai_invalid_request_error():
    original = openai.error.InvalidRequestError("bad request", "param")
    serialized = serialize_exception(original)
    exc = de_serialize_exception(serialized)
    assert isinstance(exc, openai.error.InvalidRequestError)
    assert exc.args == ("bad request",)


def test_de_serialize_openai_generic_error():
    original = openai.error.APIError("api down")
    serialized = serialize_exception(original)
    exc = de_serialize_exception(serialized)
    assert isinstance(exc, openai.error.APIError)
    assert exc.args == ("api down",)


def test_de_serialize_unknown_exception_type():
    class CustomError(Exception):
        pass

    original = CustomError("custom")
    serialized = serialize_exception(original)
    exc = de_serialize_exception(serialized)
    assert isinstance(exc, Exception)
    assert exc.args == ("custom",)
    assert not isinstance(exc, CustomError)
