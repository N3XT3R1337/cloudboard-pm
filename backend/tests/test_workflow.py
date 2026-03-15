import pytest
from fastapi import HTTPException

from app.services.workflow import validate_transition, get_available_transitions, TRANSITIONS


def test_valid_transition():
    result = validate_transition("backlog", "todo")
    assert result is True


def test_invalid_transition():
    with pytest.raises(HTTPException) as exc_info:
        validate_transition("backlog", "done")
    assert exc_info.value.status_code == 400
    assert "Cannot transition" in exc_info.value.detail


def test_get_available_transitions():
    transitions = get_available_transitions("in_progress")
    assert "in_review" in transitions
    assert "todo" in transitions
    assert "done" in transitions
    assert "cancelled" in transitions


def test_all_transitions_map():
    assert "backlog" in TRANSITIONS
    assert "todo" in TRANSITIONS
    assert "in_progress" in TRANSITIONS
    assert "in_review" in TRANSITIONS
    assert "done" in TRANSITIONS
    assert "cancelled" in TRANSITIONS
    assert validate_transition("todo", "todo") is True
