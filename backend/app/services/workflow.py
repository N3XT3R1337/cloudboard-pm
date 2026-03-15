from fastapi import HTTPException, status

TRANSITIONS = {
    "backlog": ["todo", "cancelled"],
    "todo": ["in_progress", "backlog", "cancelled"],
    "in_progress": ["in_review", "todo", "done", "cancelled"],
    "in_review": ["in_progress", "done", "cancelled"],
    "done": ["in_progress", "todo"],
    "cancelled": ["backlog", "todo"],
}


def validate_transition(current_status: str, new_status: str) -> bool:
    if current_status == new_status:
        return True
    allowed = TRANSITIONS.get(current_status, [])
    if new_status not in allowed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot transition from '{current_status}' to '{new_status}'. Allowed: {allowed}",
        )
    return True


def get_available_transitions(current_status: str) -> list[str]:
    return TRANSITIONS.get(current_status, [])
