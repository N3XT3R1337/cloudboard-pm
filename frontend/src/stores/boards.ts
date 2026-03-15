import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Board, BoardColumn } from '@/types'
import * as boardsApi from '@/api/boards'

export const useBoardsStore = defineStore('boards', () => {
  const boards = ref<Board[]>([])
  const currentBoard = ref<Board | null>(null)
  const loading = ref(false)

  async function fetchBoards(projectId: string) {
    loading.value = true
    try {
      boards.value = await boardsApi.getBoards(projectId)
    } finally {
      loading.value = false
    }
  }

  async function fetchBoard(projectId: string, boardId: string) {
    loading.value = true
    try {
      currentBoard.value = await boardsApi.getBoard(projectId, boardId)
    } finally {
      loading.value = false
    }
  }

  async function createBoard(projectId: string, data: Partial<Board>) {
    const board = await boardsApi.createBoard(projectId, data)
    boards.value.push(board)
    return board
  }

  async function updateBoard(projectId: string, boardId: string, data: Partial<Board>) {
    const board = await boardsApi.updateBoard(projectId, boardId, data)
    const idx = boards.value.findIndex((b) => b.id === boardId)
    if (idx !== -1) boards.value[idx] = board
    if (currentBoard.value?.id === boardId) currentBoard.value = board
    return board
  }

  async function updateColumn(projectId: string, boardId: string, columnId: string, data: Partial<BoardColumn>) {
    const column = await boardsApi.updateColumn(projectId, boardId, columnId, data)
    if (currentBoard.value?.id === boardId) {
      const idx = currentBoard.value.columns.findIndex((c) => c.id === columnId)
      if (idx !== -1) currentBoard.value.columns[idx] = column
    }
    return column
  }

  return { boards, currentBoard, loading, fetchBoards, fetchBoard, createBoard, updateBoard, updateColumn }
})
