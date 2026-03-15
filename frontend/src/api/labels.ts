import apiClient from './client'
import type { Label } from '@/types'

export function getLabels(projectId: string): Promise<Label[]> {
  return apiClient.get(`/projects/${projectId}/labels`).then((r) => r.data)
}

export function createLabel(projectId: string, data: Partial<Label>): Promise<Label> {
  return apiClient.post(`/projects/${projectId}/labels`, data).then((r) => r.data)
}

export function updateLabel(projectId: string, labelId: string, data: Partial<Label>): Promise<Label> {
  return apiClient.put(`/projects/${projectId}/labels/${labelId}`, data).then((r) => r.data)
}

export function deleteLabel(projectId: string, labelId: string): Promise<void> {
  return apiClient.delete(`/projects/${projectId}/labels/${labelId}`).then(() => undefined)
}
