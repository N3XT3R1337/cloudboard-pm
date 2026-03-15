import apiClient from './client'
import type { Board, BoardColumn } from '@/types'

export function getBoards(projectId: string): Promise<Board[]> {
  return apiClient.get(`/projects/${projectId}/boards`).then((r) => r.data)
}

export function getBoard(projectId: string, boardId: string): Promise<Board> {
  return apiClient.get(`/projects/${projectId}/boards/${boardId}`).then((r) => r.data)
}

export function createBoard(projectId: string, data: Partial<Board>): Promise<Board> {
  return apiClient.post(`/projects/${projectId}/boards`, data).then((r) => r.data)
}

export function updateBoard(projectId: string, boardId: string, data: Partial<Board>): Promise<Board> {
  return apiClient.put(`/projects/${projectId}/boards/${boardId}`, data).then((r) => r.data)
}

export function deleteBoard(projectId: string, boardId: string): Promise<void> {
  return apiClient.delete(`/projects/${projectId}/boards/${boardId}`).then(() => undefined)
}

export function updateColumn(projectId: string, boardId: string, columnId: string, data: Partial<BoardColumn>): Promise<BoardColumn> {
  return apiClient.put(`/projects/${projectId}/boards/${boardId}/columns/${columnId}`, data).then((r) => r.data)
}

export function reorderColumns(projectId: string, boardId: string, columnIds: string[]): Promise<void> {
  return apiClient.put(`/projects/${projectId}/boards/${boardId}/columns/reorder`, { columnIds }).then(() => undefined)
}
