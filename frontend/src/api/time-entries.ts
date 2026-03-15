import apiClient from './client'
import type { TimeEntry } from '@/types'

export function getTimeEntries(projectId: string, issueId?: string): Promise<TimeEntry[]> {
  const url = issueId
    ? `/projects/${projectId}/issues/${issueId}/time-entries`
    : `/projects/${projectId}/time-entries`
  return apiClient.get(url).then((r) => r.data)
}

export function createTimeEntry(projectId: string, issueId: string, data: Partial<TimeEntry>): Promise<TimeEntry> {
  return apiClient.post(`/projects/${projectId}/issues/${issueId}/time-entries`, data).then((r) => r.data)
}

export function updateTimeEntry(projectId: string, issueId: string, entryId: string, data: Partial<TimeEntry>): Promise<TimeEntry> {
  return apiClient.put(`/projects/${projectId}/issues/${issueId}/time-entries/${entryId}`, data).then((r) => r.data)
}

export function deleteTimeEntry(projectId: string, issueId: string, entryId: string): Promise<void> {
  return apiClient.delete(`/projects/${projectId}/issues/${issueId}/time-entries/${entryId}`).then(() => undefined)
}

export function getTimeReport(projectId: string, params: { startDate: string; endDate: string; userId?: string }): Promise<TimeEntry[]> {
  return apiClient.get(`/projects/${projectId}/time-entries/report`, { params }).then((r) => r.data)
}
