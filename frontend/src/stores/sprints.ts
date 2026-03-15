import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { Sprint, SprintStatus } from '@/types'
import * as sprintsApi from '@/api/sprints'

export const useSprintsStore = defineStore('sprints', () => {
  const sprints = ref<Sprint[]>([])
  const loading = ref(false)

  const activeSprint = computed(() => sprints.value.find((s) => s.status === 'active' as SprintStatus))
  const futureSprints = computed(() => sprints.value.filter((s) => s.status === 'planning' as SprintStatus))
  const completedSprints = computed(() => sprints.value.filter((s) => s.status === 'completed' as SprintStatus))

  async function fetchSprints(projectId: string) {
    loading.value = true
    try {
      sprints.value = await sprintsApi.getSprints(projectId)
    } finally {
      loading.value = false
    }
  }

  async function createSprint(projectId: string, data: Partial<Sprint>) {
    const sprint = await sprintsApi.createSprint(projectId, data)
    sprints.value.push(sprint)
    return sprint
  }

  async function updateSprint(projectId: string, sprintId: string, data: Partial<Sprint>) {
    const sprint = await sprintsApi.updateSprint(projectId, sprintId, data)
    const idx = sprints.value.findIndex((s) => s.id === sprintId)
    if (idx !== -1) sprints.value[idx] = sprint
    return sprint
  }

  async function deleteSprint(projectId: string, sprintId: string) {
    await sprintsApi.deleteSprint(projectId, sprintId)
    sprints.value = sprints.value.filter((s) => s.id !== sprintId)
  }

  async function startSprint(projectId: string, sprintId: string, data: { startDate: string; endDate: string }) {
    const sprint = await sprintsApi.startSprint(projectId, sprintId, data)
    const idx = sprints.value.findIndex((s) => s.id === sprintId)
    if (idx !== -1) sprints.value[idx] = sprint
    return sprint
  }

  async function completeSprint(projectId: string, sprintId: string, moveToSprintId?: string) {
    const sprint = await sprintsApi.completeSprint(projectId, sprintId, { moveToSprintId })
    const idx = sprints.value.findIndex((s) => s.id === sprintId)
    if (idx !== -1) sprints.value[idx] = sprint
    return sprint
  }

  return { sprints, loading, activeSprint, futureSprints, completedSprints, fetchSprints, createSprint, updateSprint, deleteSprint, startSprint, completeSprint }
})
