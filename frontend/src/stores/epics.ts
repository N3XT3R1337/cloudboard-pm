import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Epic } from '@/types'
import * as epicsApi from '@/api/epics'

export const useEpicsStore = defineStore('epics', () => {
  const epics = ref<Epic[]>([])
  const loading = ref(false)

  async function fetchEpics(projectId: string) {
    loading.value = true
    try {
      epics.value = await epicsApi.getEpics(projectId)
    } finally {
      loading.value = false
    }
  }

  async function createEpic(projectId: string, data: Partial<Epic>) {
    const epic = await epicsApi.createEpic(projectId, data)
    epics.value.push(epic)
    return epic
  }

  async function updateEpic(projectId: string, epicId: string, data: Partial<Epic>) {
    const epic = await epicsApi.updateEpic(projectId, epicId, data)
    const idx = epics.value.findIndex((e) => e.id === epicId)
    if (idx !== -1) epics.value[idx] = epic
    return epic
  }

  async function deleteEpic(projectId: string, epicId: string) {
    await epicsApi.deleteEpic(projectId, epicId)
    epics.value = epics.value.filter((e) => e.id !== epicId)
  }

  return { epics, loading, fetchEpics, createEpic, updateEpic, deleteEpic }
})
