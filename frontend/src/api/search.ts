import apiClient from './client'
import type { SearchResult } from '@/types'

export function searchIssues(projectId: string, query: string): Promise<SearchResult> {
  return apiClient.get(`/projects/${projectId}/search`, { params: { q: query } }).then((r) => r.data)
}

export function globalSearch(query: string): Promise<SearchResult> {
  return apiClient.get('/search', { params: { q: query } }).then((r) => r.data)
}
