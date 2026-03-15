import apiClient from './client'
import type { Epic } from '@/types'

export function getEpics(projectId: string): Promise<Epic[]> {
  return apiClient.get(`/projects/${projectId}/epics`).then((r) => r.data)
}

export function getEpic(projectId: string, epicId: string): Promise<Epic> {
  return apiClient.get(`/projects/${projectId}/epics/${epicId}`).then((r) => r.data)
}

export function createEpic(projectId: string, data: Partial<Epic>): Promise<Epic> {
  return apiClient.post(`/projects/${projectId}/epics`, data).then((r) => r.data)
}

export function updateEpic(projectId: string, epicId: string, data: Partial<Epic>): Promise<Epic> {
  return apiClient.put(`/projects/${projectId}/epics/${epicId}`, data).then((r) => r.data)
}

export function deleteEpic(projectId: string, epicId: string): Promise<void> {
  return apiClient.delete(`/projects/${projectId}/epics/${epicId}`).then(() => undefined)
}
