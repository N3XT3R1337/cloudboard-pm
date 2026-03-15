import apiClient from './client'
import type { Issue, IssueFilter, PaginatedResponse } from '@/types'

export function getIssues(projectId: string, filter?: IssueFilter, page = 1, pageSize = 50): Promise<PaginatedResponse<Issue>> {
  return apiClient.get(`/projects/${projectId}/issues`, {
    params: { ...filter, page, pageSize }
  }).then((r) => r.data)
}

export function getIssue(projectId: string, issueId: string): Promise<Issue> {
  return apiClient.get(`/projects/${projectId}/issues/${issueId}`).then((r) => r.data)
}

export function createIssue(projectId: string, data: Partial<Issue>): Promise<Issue> {
  return apiClient.post(`/projects/${projectId}/issues`, data).then((r) => r.data)
}

export function updateIssue(projectId: string, issueId: string, data: Partial<Issue>): Promise<Issue> {
  return apiClient.put(`/projects/${projectId}/issues/${issueId}`, data).then((r) => r.data)
}

export function deleteIssue(projectId: string, issueId: string): Promise<void> {
  return apiClient.delete(`/projects/${projectId}/issues/${issueId}`).then(() => undefined)
}

export function moveIssue(projectId: string, issueId: string, data: { status?: string; sprintId?: string | null; position?: number }): Promise<Issue> {
  return apiClient.put(`/projects/${projectId}/issues/${issueId}/move`, data).then((r) => r.data)
}

export function getIssuesByKey(projectId: string, key: string): Promise<Issue> {
  return apiClient.get(`/projects/${projectId}/issues/key/${key}`).then((r) => r.data)
}

export function bulkUpdateIssues(projectId: string, issueIds: string[], data: Partial<Issue>): Promise<Issue[]> {
  return apiClient.put(`/projects/${projectId}/issues/bulk`, { issueIds, ...data }).then((r) => r.data)
}
