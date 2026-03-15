import apiClient from './client'
import type { Attachment } from '@/types'

export function getAttachments(projectId: string, issueId: string): Promise<Attachment[]> {
  return apiClient.get(`/projects/${projectId}/issues/${issueId}/attachments`).then((r) => r.data)
}

export function uploadAttachment(projectId: string, issueId: string, file: File): Promise<Attachment> {
  const formData = new FormData()
  formData.append('file', file)
  return apiClient.post(`/projects/${projectId}/issues/${issueId}/attachments`, formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  }).then((r) => r.data)
}

export function deleteAttachment(projectId: string, issueId: string, attachmentId: string): Promise<void> {
  return apiClient.delete(`/projects/${projectId}/issues/${issueId}/attachments/${attachmentId}`).then(() => undefined)
}
