<template>
  <div class="workload-heatmap">
    <div v-if="data.length > 0" class="heatmap-container">
      <div class="heatmap-header">
        <div class="name-col"></div>
        <div v-for="period in periods" :key="period" class="period-col">{{ period }}</div>
      </div>
      <div v-for="entry in data" :key="entry.userId" class="heatmap-row">
        <div class="name-col">{{ entry.userName }}</div>
        <div
          v-for="p in entry.periods"
          :key="p.period"
          class="cell"
          :style="{ background: getCellColor(p.points) }"
          :title="`${p.points} pts / ${p.hours}h`"
        >
          {{ p.points }}
        </div>
      </div>
      <div class="legend">
        <span class="legend-label">Low</span>
        <div class="legend-gradient"></div>
        <span class="legend-label">High</span>
      </div>
    </div>
    <div v-else class="no-data">No workload data available</div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { WorkloadEntry } from '@/types'

const props = defineProps<{ data: WorkloadEntry[] }>()

const periods = computed(() => {
  if (props.data.length === 0) return []
  return props.data[0].periods.map((p) => p.period)
})

const maxPoints = computed(() => {
  let max = 1
  for (const entry of props.data) {
    for (const p of entry.periods) {
      if (p.points > max) max = p.points
    }
  }
  return max
})

function getCellColor(points: number): string {
  const intensity = points / maxPoints.value
  const r = Math.round(99 + (239 - 99) * intensity)
  const g = Math.round(102 + (68 - 102) * intensity)
  const b = Math.round(241 + (68 - 241) * intensity)
  const a = 0.1 + intensity * 0.6
  return `rgba(${r}, ${g}, ${b}, ${a})`
}
</script>

<style scoped>
.workload-heatmap {
  overflow-x: auto;
}

.heatmap-container {
  min-width: 500px;
}

.heatmap-header,
.heatmap-row {
  display: flex;
  gap: 2px;
}

.heatmap-header {
  margin-bottom: 4px;
}

.name-col {
  width: 140px;
  flex-shrink: 0;
  font-size: 13px;
  font-weight: 500;
  padding: 6px 8px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.period-col {
  flex: 1;
  font-size: 11px;
  color: var(--color-text-muted);
  text-align: center;
  padding: 4px;
}

.cell {
  flex: 1;
  text-align: center;
  padding: 8px 4px;
  border-radius: var(--radius-sm);
  font-size: 12px;
  font-weight: 600;
  min-height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.heatmap-row {
  margin-bottom: 2px;
}

.legend {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-top: 12px;
  justify-content: flex-end;
}

.legend-label {
  font-size: 11px;
  color: var(--color-text-muted);
}

.legend-gradient {
  width: 100px;
  height: 8px;
  border-radius: 4px;
  background: linear-gradient(to right, rgba(99, 102, 241, 0.1), rgba(239, 68, 68, 0.7));
}

.no-data {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 200px;
  color: var(--color-text-muted);
  font-size: 13px;
}
</style>
