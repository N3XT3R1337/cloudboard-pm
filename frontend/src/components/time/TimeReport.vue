<template>
  <div class="time-report">
    <div v-if="loading" class="loading">Loading...</div>
    <div v-else class="report-summary">
      <div class="summary-card">
        <span class="summary-value">{{ formatHours(totalHours) }}</span>
        <span class="summary-label">Total Logged</span>
      </div>
      <div class="summary-card">
        <span class="summary-value">{{ entries.length }}</span>
        <span class="summary-label">Entries</span>
      </div>
      <div class="summary-card">
        <span class="summary-value">{{ formatHours(avgHoursPerDay) }}</span>
        <span class="summary-label">Avg / Day</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { TimeEntry } from '@/types'
import { formatHours } from '@/utils/formatters'

const props = defineProps<{
  entries: TimeEntry[]
  loading: boolean
}>()

const totalHours = computed(() =>
  props.entries.reduce((sum, e) => sum + e.hours, 0)
)

const uniqueDays = computed(() => {
  const days = new Set(props.entries.map((e) => e.date))
  return days.size || 1
})

const avgHoursPerDay = computed(() => totalHours.value / uniqueDays.value)
</script>

<style scoped>
.time-report {
  margin-bottom: 16px;
}

.loading {
  text-align: center;
  padding: 20px;
  color: var(--color-text-muted);
}

.report-summary {
  display: flex;
  gap: 12px;
}

.summary-card {
  flex: 1;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.summary-value {
  font-size: 24px;
  font-weight: 700;
  color: var(--color-primary);
}

.summary-label {
  font-size: 12px;
  color: var(--color-text-muted);
}
</style>
