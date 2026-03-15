import apiClient from './client'
import type { Sprint } from '@/types'

export function getSprints(projectId: string): Promise<Sprint[]> {
  return apiClient.get(`/projects/${projectId}/sprints`).then((r) => r.data)
}

export function getSprint(projectId: string, sprintId: string): Promise<Sprint> {
  return apiClient.get(`/projects/${projectId}/sprints/${sprintId}`).then((r) => r.data)
}

export function createSprint(projectId: string, data: Partial<Sprint>): Promise<Sprint> {
  return apiClient.post(`/projects/${projectId}/sprints`, data).then((r) => r.data)
}

export function updateSprint(projectId: string, sprintId: string, data: Partial<Sprint>): Promise<Sprint> {
  return apiClient.put(`/projects/${projectId}/sprints/${sprintId}`, data).then((r) => r.data)
}

export function deleteSprint(projectId: string, sprintId: string): Promise<void> {
  return apiClient.delete(`/projects/${projectId}/sprints/${sprintId}`).then(() => undefined)
}

export function startSprint(projectId: string, sprintId: string, data: { startDate: string; endDate: string }): Promise<Sprint> {
  return apiClient.post(`/projects/${projectId}/sprints/${sprintId}/start`, data).then((r) => r.data)
}

export function completeSprint(projectId: string, sprintId: string, data: { moveToSprintId?: string }): Promise<Sprint> {
  return apiClient.post(`/projects/${projectId}/sprints/${sprintId}/complete`, data).then((r) => r.data)
}
