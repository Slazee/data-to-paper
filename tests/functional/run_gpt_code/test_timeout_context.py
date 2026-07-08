import os
import pytest

from data_to_paper.run_gpt_code.timeout_context import (
    timeout_context, BaseTimeoutContext, TimeoutWindowsContext, TimeoutUnixContext,
)


@pytest.mark.skipif(os.name != "nt", reason="Windows context behavior")
def test_timeout_context_returns_windows_context_on_windows():
    ctx = timeout_context(0.1)
    assert isinstance(ctx, TimeoutWindowsContext)
    assert ctx.seconds == 0.1
    assert ctx.exception == TimeoutError


@pytest.mark.skipif(os.name == "nt", reason="Unix context behavior")
def test_timeout_context_returns_unix_context_on_unix():
    ctx = timeout_context(0.1)
    assert isinstance(ctx, TimeoutUnixContext)
    assert ctx.seconds == 0.1
    assert ctx.exception == TimeoutError


def test_base_timeout_context_defaults():
    ctx = BaseTimeoutContext()
    assert ctx.seconds == 10
    assert ctx.exception == TimeoutError


@pytest.mark.skipif(os.name != "nt", reason="Windows context behavior")
def test_timeout_context_raises_timeout_error_on_windows():
    with pytest.raises(TimeoutError):
        with timeout_context(0.01):
            pass
