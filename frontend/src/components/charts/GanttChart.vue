<template>
  <div class="gantt-chart" ref="containerRef">
    <svg v-if="items.length > 0" :width="svgWidth" :height="svgHeight" class="gantt-svg">
      <g class="grid">
        <line
          v-for="(line, i) in gridLines"
          :key="'gl-' + i"
          :x1="line.x"
          :y1="0"
          :x2="line.x"
          :y2="svgHeight"
          stroke="#1e293b"
          stroke-width="1"
        />
        <text
          v-for="(label, i) in monthLabels"
          :key="'ml-' + i"
          :x="label.x"
          :y="16"
          fill="#64748b"
          font-size="11"
        >{{ label.text }}</text>
      </g>
      <g class="bars">
        <g v-for="(item, index) in items" :key="item.id">
          <rect
            :x="getBarX(item)"
            :y="30 + index * rowHeight"
            :width="getBarWidth(item)"
            :height="barHeight"
            :fill="item.color + '66'"
            :stroke="item.color"
            stroke-width="1"
            rx="3"
            ry="3"
          />
          <rect
            :x="getBarX(item)"
            :y="30 + index * rowHeight"
            :width="getBarWidth(item) * item.progress / 100"
            :height="barHeight"
            :fill="item.color + 'aa'"
            rx="3"
            ry="3"
          />
          <text
            :x="getBarX(item) + 6"
            :y="30 + index * rowHeight + barHeight / 2 + 4"
            fill="#e2e8f0"
            font-size="11"
            font-weight="500"
          >{{ item.name }}</text>
        </g>
      </g>
      <g class="dependencies">
        <line
          v-for="(dep, i) in dependencyLines"
          :key="'dep-' + i"
          :x1="dep.x1"
          :y1="dep.y1"
          :x2="dep.x2"
          :y2="dep.y2"
          stroke="#64748b"
          stroke-width="1"
          marker-end="url(#arrowhead)"
        />
      </g>
      <defs>
        <marker id="arrowhead" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto">
          <polygon points="0 0, 6 2, 0 4" fill="#64748b" />
        </marker>
      </defs>
    </svg>
    <div v-else class="no-data">No data for Gantt chart</div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import dayjs from 'dayjs'
import type { GanttItem } from '@/types'
import * as epicsApi from '@/api/epics'

const props = defineProps<{ projectId: string }>()

const containerRef = ref<HTMLElement | null>(null)
const items = ref<GanttItem[]>([])
const rowHeight = 36
const barHeight = 24

onMounted(async () => {
  try {
    const epics = await epicsApi.getEpics(props.projectId)
    items.value = epics
      .filter((e) => e.startDate && e.endDate)
      .map((e) => ({
        id: e.id,
        name: e.name,
        startDate: e.startDate!,
        endDate: e.endDate!,
        progress: e.progress,
        dependencies: [],
        color: e.color,
        type: 'epic' as const
      }))
  } catch {
    items.value = []
  }
})

const timeRange = computed(() => {
  const now = dayjs()
  return {
    start: now.subtract(1, 'month').startOf('month'),
    end: now.add(5, 'month').endOf('month')
  }
})

const totalDays = computed(() => timeRange.value.end.diff(timeRange.value.start, 'day'))
const svgWidth = computed(() => Math.max(800, totalDays.value * 4))
const svgHeight = computed(() => 40 + items.value.length * rowHeight)

const gridLines = computed(() => {
  const lines: { x: number }[] = []
  let current = timeRange.value.start
  while (current.isBefore(timeRange.value.end)) {
    const dayOffset = current.diff(timeRange.value.start, 'day')
    lines.push({ x: dayOffset / totalDays.value * svgWidth.value })
    current = current.add(1, 'month').startOf('month')
  }
  return lines
})

const monthLabels = computed(() => {
  const labels: { x: number; text: string }[] = []
  let current = timeRange.value.start
  while (current.isBefore(timeRange.value.end)) {
    const dayOffset = current.diff(timeRange.value.start, 'day')
    labels.push({
      x: dayOffset / totalDays.value * svgWidth.value + 4,
      text: current.format('MMM')
    })
    current = current.add(1, 'month').startOf('month')
  }
  return labels
})

function getBarX(item: GanttItem): number {
  const start = dayjs(item.startDate)
  const dayOffset = Math.max(0, start.diff(timeRange.value.start, 'day'))
  return dayOffset / totalDays.value * svgWidth.value
}

function getBarWidth(item: GanttItem): number {
  const start = dayjs(item.startDate)
  const end = dayjs(item.endDate)
  const days = end.diff(start, 'day')
  return Math.max(20, days / totalDays.value * svgWidth.value)
}

const dependencyLines = computed(() => {
  const lines: { x1: number; y1: number; x2: number; y2: number }[] = []
  const itemMap = new Map(items.value.map((item, idx) => [item.id, idx]))
  for (const item of items.value) {
    for (const depId of item.dependencies) {
      const fromIdx = itemMap.get(depId)
      const toIdx = itemMap.get(item.id)
      if (fromIdx !== undefined && toIdx !== undefined) {
        const fromItem = items.value[fromIdx]
        lines.push({
          x1: getBarX(fromItem) + getBarWidth(fromItem),
          y1: 30 + fromIdx * rowHeight + barHeight / 2,
          x2: getBarX(item),
          y2: 30 + toIdx * rowHeight + barHeight / 2
        })
      }
    }
  }
  return lines
})
</script>

<style scoped>
.gantt-chart {
  overflow-x: auto;
  padding: 8px 0;
}

.gantt-svg {
  display: block;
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
