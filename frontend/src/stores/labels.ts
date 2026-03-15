import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Label } from '@/types'
import * as labelsApi from '@/api/labels'

export const useLabelsStore = defineStore('labels', () => {
  const labels = ref<Label[]>([])
  const loading = ref(false)

  async function fetchLabels(projectId: string) {
    loading.value = true
    try {
      labels.value = await labelsApi.getLabels(projectId)
    } finally {
      loading.value = false
    }
  }

  async function createLabel(projectId: string, data: Partial<Label>) {
    const label = await labelsApi.createLabel(projectId, data)
    labels.value.push(label)
    return label
  }

  async function updateLabel(projectId: string, labelId: string, data: Partial<Label>) {
    const label = await labelsApi.updateLabel(projectId, labelId, data)
    const idx = labels.value.findIndex((l) => l.id === labelId)
    if (idx !== -1) labels.value[idx] = label
    return label
  }

  async function deleteLabel(projectId: string, labelId: string) {
    await labelsApi.deleteLabel(projectId, labelId)
    labels.value = labels.value.filter((l) => l.id !== labelId)
  }

  return { labels, loading, fetchLabels, createLabel, updateLabel, deleteLabel }
})
