from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.schemas.board import BoardCreate, BoardUpdate, BoardResponse, BoardColumnsUpdate
from app.services.auth import get_current_user
from app.services.board import create_board, get_boards, get_board_by_id, update_board, delete_board, update_board_columns

router = APIRouter(prefix="/api/boards", tags=["boards"])


@router.post("", response_model=BoardResponse, status_code=status.HTTP_201_CREATED)
async def create_board_endpoint(
    board_data: BoardCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_board(db, board_data)


@router.get("", response_model=list[BoardResponse])
async def list_boards(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_boards(db, project_id)


@router.get("/{board_id}", response_model=BoardResponse)
async def get_board(
    board_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_board_by_id(db, board_id)


@router.put("/{board_id}", response_model=BoardResponse)
async def update_board_endpoint(
    board_id: int,
    board_data: BoardUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_board(db, board_id, board_data)


@router.delete("/{board_id}", status_code=204)
async def delete_board_endpoint(
    board_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_board(db, board_id)


@router.put("/{board_id}/columns", response_model=BoardResponse)
async def update_columns(
    board_id: int,
    columns_data: BoardColumnsUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_board_columns(db, board_id, columns_data)
