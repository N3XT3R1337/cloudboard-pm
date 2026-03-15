<template>
  <div class="cf-chart">
    <Line v-if="data.length > 0" :data="chartData" :options="chartOptions" />
    <div v-else class="no-data">No data available</div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { Line } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Filler,
  Tooltip,
  Legend
} from 'chart.js'
import type { CumulativeFlowData } from '@/types'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Filler, Tooltip, Legend)

const props = defineProps<{ data: CumulativeFlowData[] }>()

const chartData = computed(() => ({
  labels: props.data.map((d) => d.date),
  datasets: [
    {
      label: 'Done',
      data: props.data.map((d) => d.done),
      backgroundColor: 'rgba(34, 197, 94, 0.3)',
      borderColor: '#22c55e',
      fill: true,
      pointRadius: 0
    },
    {
      label: 'In Review',
      data: props.data.map((d) => d.inReview),
      backgroundColor: 'rgba(168, 85, 247, 0.3)',
      borderColor: '#a855f7',
      fill: true,
      pointRadius: 0
    },
    {
      label: 'In Progress',
      data: props.data.map((d) => d.inProgress),
      backgroundColor: 'rgba(59, 130, 246, 0.3)',
      borderColor: '#3b82f6',
      fill: true,
      pointRadius: 0
    },
    {
      label: 'To Do',
      data: props.data.map((d) => d.todo),
      backgroundColor: 'rgba(148, 163, 184, 0.3)',
      borderColor: '#94a3b8',
      fill: true,
      pointRadius: 0
    },
    {
      label: 'Backlog',
      data: props.data.map((d) => d.backlog),
      backgroundColor: 'rgba(100, 116, 139, 0.3)',
      borderColor: '#64748b',
      fill: true,
      pointRadius: 0
    }
  ]
}))

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { labels: { color: '#94a3b8' } }
  },
  scales: {
    x: { ticks: { color: '#64748b' }, grid: { color: '#1e293b' }, stacked: true },
    y: { ticks: { color: '#64748b' }, grid: { color: '#1e293b' }, stacked: true }
  }
}
</script>

<style scoped>
.cf-chart {
  height: 280px;
}

.no-data {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: var(--color-text-muted);
  font-size: 13px;
}
</style>
