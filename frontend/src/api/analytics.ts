import apiClient from './client'
import type { BurndownData, VelocityData, CumulativeFlowData, CycleTimeData, WorkloadEntry } from '@/types'

export function getBurndown(projectId: string, sprintId: string): Promise<BurndownData[]> {
  return apiClient.get(`/projects/${projectId}/analytics/burndown`, { params: { sprintId } }).then((r) => r.data)
}

export function getVelocity(projectId: string): Promise<VelocityData[]> {
  return apiClient.get(`/projects/${projectId}/analytics/velocity`).then((r) => r.data)
}

export function getCumulativeFlow(projectId: string, days = 30): Promise<CumulativeFlowData[]> {
  return apiClient.get(`/projects/${projectId}/analytics/cumulative-flow`, { params: { days } }).then((r) => r.data)
}

export function getCycleTime(projectId: string, days = 30): Promise<CycleTimeData[]> {
  return apiClient.get(`/projects/${projectId}/analytics/cycle-time`, { params: { days } }).then((r) => r.data)
}

export function getWorkload(projectId: string, weeks = 4): Promise<WorkloadEntry[]> {
  return apiClient.get(`/projects/${projectId}/analytics/workload`, { params: { weeks } }).then((r) => r.data)
}
