<template>
  <div class="time-tracking-view">
    <div class="time-header">
      <h2>Time Tracking</h2>
      <TimeTracker :project-id="projectId" />
    </div>
    <div class="time-content">
      <div class="time-filters">
        <div class="field">
          <label>Start Date</label>
          <input v-model="startDate" type="date" @change="loadReport" />
        </div>
        <div class="field">
          <label>End Date</label>
          <input v-model="endDate" type="date" @change="loadReport" />
        </div>
      </div>
      <TimeReport :entries="entries" :loading="loading" />
      <TimeEntryList :entries="entries" :project-id="projectId" @delete="handleDelete" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import dayjs from 'dayjs'
import type { TimeEntry } from '@/types'
import * as timeApi from '@/api/time-entries'
import TimeTracker from '@/components/time/TimeTracker.vue'
import TimeReport from '@/components/time/TimeReport.vue'
import TimeEntryList from '@/components/time/TimeEntryList.vue'

const route = useRoute()
const projectId = computed(() => route.params.projectId as string)

const entries = ref<TimeEntry[]>([])
const loading = ref(false)
const startDate = ref(dayjs().subtract(30, 'day').format('YYYY-MM-DD'))
const endDate = ref(dayjs().format('YYYY-MM-DD'))

async function loadReport() {
  loading.value = true
  try {
    entries.value = await timeApi.getTimeReport(projectId.value, {
      startDate: startDate.value,
      endDate: endDate.value
    })
  } finally {
    loading.value = false
  }
}

async function handleDelete(entry: TimeEntry) {
  await timeApi.deleteTimeEntry(projectId.value, entry.issueId, entry.id)
  entries.value = entries.value.filter((e) => e.id !== entry.id)
}

onMounted(loadReport)
</script>

<style scoped>
.time-tracking-view {
  padding: 24px;
  height: 100%;
  overflow-y: auto;
}

.time-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.time-header h2 {
  font-size: 20px;
  font-weight: 700;
}

.time-content {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.time-filters {
  display: flex;
  gap: 12px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.field label {
  font-size: 13px;
  color: var(--color-text-secondary);
}

.field input {
  padding: 8px 12px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 14px;
  outline: none;
}

.field input:focus {
  border-color: var(--color-primary);
}
</style>
