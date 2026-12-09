import pytest
from tool_agent import dispatch


def test_add_numbers():
    assert dispatch("add_numbers", {"a": 2, "b": 3}) == "5"


def test_unknown_tool_is_blocked():
    with pytest.raises(PermissionError):
        dispatch("run_shell", {"command": "whoami"})


def test_bad_arguments_are_rejected():
    with pytest.raises(ValueError):
        dispatch("add_numbers", {"a": "two", "b": 3})
