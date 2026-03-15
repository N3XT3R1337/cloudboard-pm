import apiClient from './client'
import type { Comment } from '@/types'

export function getComments(projectId: string, issueId: string): Promise<Comment[]> {
  return apiClient.get(`/projects/${projectId}/issues/${issueId}/comments`).then((r) => r.data)
}

export function createComment(projectId: string, issueId: string, data: { body: string }): Promise<Comment> {
  return apiClient.post(`/projects/${projectId}/issues/${issueId}/comments`, data).then((r) => r.data)
}

export function updateComment(projectId: string, issueId: string, commentId: string, data: { body: string }): Promise<Comment> {
  return apiClient.put(`/projects/${projectId}/issues/${issueId}/comments/${commentId}`, data).then((r) => r.data)
}

export function deleteComment(projectId: string, issueId: string, commentId: string): Promise<void> {
  return apiClient.delete(`/projects/${projectId}/issues/${issueId}/comments/${commentId}`).then(() => undefined)
}
