<template>
  <div class="epic-timeline">
    <div class="timeline-header">
      <div class="timeline-label">Epic</div>
      <div class="timeline-months">
        <span v-for="month in months" :key="month" class="month-label">{{ month }}</span>
      </div>
    </div>
    <div class="timeline-body">
      <div v-for="epic in epics" :key="epic.id" class="timeline-row">
        <div class="row-label">
          <span class="epic-dot" :style="{ background: epic.color }"></span>
          {{ epic.name }}
        </div>
        <div class="row-bar-container">
          <div
            v-if="epic.startDate && epic.endDate"
            class="row-bar"
            :style="getBarStyle(epic)"
          >
            <span class="bar-progress" :style="{ width: epic.progress + '%' }"></span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import dayjs from 'dayjs'
import type { Epic } from '@/types'

const props = defineProps<{ epics: Epic[] }>()

const timeRange = computed(() => {
  const now = dayjs()
  const start = now.subtract(1, 'month').startOf('month')
  const end = now.add(5, 'month').endOf('month')
  return { start, end, totalDays: end.diff(start, 'day') }
})

const months = computed(() => {
  const result: string[] = []
  let current = timeRange.value.start
  while (current.isBefore(timeRange.value.end)) {
    result.push(current.format('MMM YYYY'))
    current = current.add(1, 'month')
  }
  return result
})

function getBarStyle(epic: Epic) {
  const { start, totalDays } = timeRange.value
  const epicStart = dayjs(epic.startDate)
  const epicEnd = dayjs(epic.endDate)
  const left = Math.max(0, epicStart.diff(start, 'day') / totalDays * 100)
  const width = Math.min(100 - left, epicEnd.diff(epicStart, 'day') / totalDays * 100)
  return {
    left: left + '%',
    width: Math.max(width, 1) + '%',
    background: epic.color + '44',
    borderLeft: `3px solid ${epic.color}`
  }
}
</script>

<style scoped>
.epic-timeline {
  overflow-x: auto;
}

.timeline-header {
  display: flex;
  border-bottom: 1px solid var(--color-border);
  padding-bottom: 8px;
  margin-bottom: 8px;
}

.timeline-label {
  width: 200px;
  flex-shrink: 0;
  font-size: 12px;
  font-weight: 600;
  color: var(--color-text-muted);
}

.timeline-months {
  flex: 1;
  display: flex;
}

.month-label {
  flex: 1;
  font-size: 12px;
  color: var(--color-text-muted);
  text-align: center;
}

.timeline-body {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.timeline-row {
  display: flex;
  align-items: center;
  height: 36px;
}

.row-label {
  width: 200px;
  flex-shrink: 0;
  font-size: 13px;
  font-weight: 500;
  display: flex;
  align-items: center;
  gap: 8px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.epic-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  flex-shrink: 0;
}

.row-bar-container {
  flex: 1;
  position: relative;
  height: 24px;
}

.row-bar {
  position: absolute;
  height: 100%;
  border-radius: var(--radius-sm);
  overflow: hidden;
}

.bar-progress {
  display: block;
  height: 100%;
  background: inherit;
  filter: brightness(1.4);
}
</style>
