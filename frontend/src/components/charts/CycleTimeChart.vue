<template>
  <div class="cycle-time-chart">
    <Scatter v-if="data.length > 0" :data="chartData" :options="chartOptions" />
    <div v-else class="no-data">No cycle time data available</div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { Scatter } from 'vue-chartjs'
import {
  Chart as ChartJS,
  LinearScale,
  PointElement,
  Tooltip,
  Legend
} from 'chart.js'
import type { CycleTimeData } from '@/types'

ChartJS.register(LinearScale, PointElement, Tooltip, Legend)

const props = defineProps<{ data: CycleTimeData[] }>()

const chartData = computed(() => ({
  datasets: [
    {
      label: 'Cycle Time (days)',
      data: props.data.map((d, i) => ({ x: i + 1, y: d.cycleTime })),
      backgroundColor: 'rgba(99, 102, 241, 0.6)',
      borderColor: '#6366f1',
      pointRadius: 4
    }
  ]
}))

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { labels: { color: '#94a3b8' } },
    tooltip: {
      callbacks: {
        label: (context: any) => {
          const idx = context.dataIndex
          const item = props.data[idx]
          return `${item.issueKey}: ${item.cycleTime} days`
        }
      }
    }
  },
  scales: {
    x: { ticks: { color: '#64748b' }, grid: { color: '#1e293b' }, title: { display: true, text: 'Issue', color: '#64748b' } },
    y: { ticks: { color: '#64748b' }, grid: { color: '#1e293b' }, title: { display: true, text: 'Days', color: '#64748b' }, beginAtZero: true }
  }
}
</script>

<style scoped>
.cycle-time-chart {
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
