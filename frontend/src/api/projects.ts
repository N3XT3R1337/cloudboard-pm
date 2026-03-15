import apiClient from './client'
import type { Project } from '@/types'

export function getProjects(): Promise<Project[]> {
  return apiClient.get('/projects').then((r) => r.data)
}

export function getProject(id: string): Promise<Project> {
  return apiClient.get(`/projects/${id}`).then((r) => r.data)
}

export function createProject(data: Partial<Project>): Promise<Project> {
  return apiClient.post('/projects', data).then((r) => r.data)
}

export function updateProject(id: string, data: Partial<Project>): Promise<Project> {
  return apiClient.put(`/projects/${id}`, data).then((r) => r.data)
}

export function deleteProject(id: string): Promise<void> {
  return apiClient.delete(`/projects/${id}`).then(() => undefined)
}
