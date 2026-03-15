from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.board import Board
from app.schemas.board import BoardCreate, BoardUpdate, BoardColumnsUpdate


DEFAULT_KANBAN_COLUMNS = [
    {"name": "Backlog", "status_mapping": ["backlog"], "wip_limit": None, "order": 0},
    {"name": "To Do", "status_mapping": ["todo"], "wip_limit": None, "order": 1},
    {"name": "In Progress", "status_mapping": ["in_progress"], "wip_limit": 5, "order": 2},
    {"name": "In Review", "status_mapping": ["in_review"], "wip_limit": 3, "order": 3},
    {"name": "Done", "status_mapping": ["done", "cancelled"], "wip_limit": None, "order": 4},
]

DEFAULT_SCRUM_COLUMNS = [
    {"name": "To Do", "status_mapping": ["backlog", "todo"], "wip_limit": None, "order": 0},
    {"name": "In Progress", "status_mapping": ["in_progress"], "wip_limit": None, "order": 1},
    {"name": "In Review", "status_mapping": ["in_review"], "wip_limit": None, "order": 2},
    {"name": "Done", "status_mapping": ["done"], "wip_limit": None, "order": 3},
]


async def create_board(db: AsyncSession, board_data: BoardCreate) -> Board:
    columns = None
    if board_data.columns:
        columns = [c.model_dump() for c in board_data.columns]
    elif board_data.board_type == "scrum":
        columns = DEFAULT_SCRUM_COLUMNS
    else:
        columns = DEFAULT_KANBAN_COLUMNS

    board = Board(
        name=board_data.name,
        project_id=board_data.project_id,
        board_type=board_data.board_type,
        columns=columns,
    )
    db.add(board)
    await db.flush()
    await db.refresh(board)
    return board


async def get_boards(db: AsyncSession, project_id: int) -> list[Board]:
    result = await db.execute(select(Board).where(Board.project_id == project_id))
    return list(result.scalars().all())


async def get_board_by_id(db: AsyncSession, board_id: int) -> Board:
    result = await db.execute(select(Board).where(Board.id == board_id))
    board = result.scalar_one_or_none()
    if not board:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Board not found")
    return board


async def update_board(db: AsyncSession, board_id: int, board_data: BoardUpdate) -> Board:
    board = await get_board_by_id(db, board_id)
    update_dict = board_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(board, key, value)
    await db.flush()
    await db.refresh(board)
    return board


async def delete_board(db: AsyncSession, board_id: int) -> None:
    board = await get_board_by_id(db, board_id)
    await db.delete(board)
    await db.flush()


async def update_board_columns(db: AsyncSession, board_id: int, columns_data: BoardColumnsUpdate) -> Board:
    board = await get_board_by_id(db, board_id)
    board.columns = [c.model_dump() for c in columns_data.columns]
    await db.flush()
    await db.refresh(board)
    return board
