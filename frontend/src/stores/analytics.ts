import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { BurndownData, VelocityData, CumulativeFlowData, CycleTimeData, WorkloadEntry } from '@/types'
import * as analyticsApi from '@/api/analytics'

export const useAnalyticsStore = defineStore('analytics', () => {
  const burndown = ref<BurndownData[]>([])
  const velocity = ref<VelocityData[]>([])
  const cumulativeFlow = ref<CumulativeFlowData[]>([])
  const cycleTime = ref<CycleTimeData[]>([])
  const workload = ref<WorkloadEntry[]>([])
  const loading = ref(false)

  async function fetchBurndown(projectId: string, sprintId: string) {
    loading.value = true
    try {
      burndown.value = await analyticsApi.getBurndown(projectId, sprintId)
    } finally {
      loading.value = false
    }
  }

  async function fetchVelocity(projectId: string) {
    loading.value = true
    try {
      velocity.value = await analyticsApi.getVelocity(projectId)
    } finally {
      loading.value = false
    }
  }

  async function fetchCumulativeFlow(projectId: string, days = 30) {
    loading.value = true
    try {
      cumulativeFlow.value = await analyticsApi.getCumulativeFlow(projectId, days)
    } finally {
      loading.value = false
    }
  }

  async function fetchCycleTime(projectId: string, days = 30) {
    loading.value = true
    try {
      cycleTime.value = await analyticsApi.getCycleTime(projectId, days)
    } finally {
      loading.value = false
    }
  }

  async function fetchWorkload(projectId: string, weeks = 4) {
    loading.value = true
    try {
      workload.value = await analyticsApi.getWorkload(projectId, weeks)
    } finally {
      loading.value = false
    }
  }

  async function fetchAll(projectId: string, sprintId?: string) {
    loading.value = true
    try {
      const promises: Promise<void>[] = [
        fetchVelocity(projectId),
        fetchCumulativeFlow(projectId),
        fetchCycleTime(projectId),
        fetchWorkload(projectId)
      ]
      if (sprintId) promises.push(fetchBurndown(projectId, sprintId))
      await Promise.allSettled(promises)
    } finally {
      loading.value = false
    }
  }

  return { burndown, velocity, cumulativeFlow, cycleTime, workload, loading, fetchBurndown, fetchVelocity, fetchCumulativeFlow, fetchCycleTime, fetchWorkload, fetchAll }
})
