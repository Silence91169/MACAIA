import pytest

pytest.importorskip("requests")
from app import extract_json  # noqa: E402


def test_extracts_action_object():
    assert extract_json('Sure! {"action": "open_app", "app_name": "Safari"}') == {
        "action": "open_app",
        "app_name": "Safari",
    }


@pytest.mark.parametrize("text", ["hello", "{not json}", "} reversed {"])
def test_non_json_returns_none(text):
    assert extract_json(text) is None
