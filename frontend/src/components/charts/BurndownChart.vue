<template>
  <div class="burndown-chart">
    <Line v-if="data.length > 0" :data="chartData" :options="chartOptions" />
    <div v-else class="no-data">No burndown data available</div>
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
  Title,
  Tooltip,
  Legend,
  Filler
} from 'chart.js'
import type { BurndownData } from '@/types'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, Filler)

const props = defineProps<{ data: BurndownData[] }>()

const chartData = computed(() => ({
  labels: props.data.map((d) => d.date),
  datasets: [
    {
      label: 'Ideal',
      data: props.data.map((d) => d.ideal),
      borderColor: '#64748b',
      borderDash: [5, 5],
      pointRadius: 0,
      fill: false,
      tension: 0
    },
    {
      label: 'Actual',
      data: props.data.map((d) => d.actual),
      borderColor: '#6366f1',
      backgroundColor: 'rgba(99, 102, 241, 0.1)',
      pointRadius: 2,
      fill: true,
      tension: 0.2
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
    x: { ticks: { color: '#64748b' }, grid: { color: '#1e293b' } },
    y: { ticks: { color: '#64748b' }, grid: { color: '#1e293b' }, beginAtZero: true }
  }
}
</script>

<style scoped>
.burndown-chart {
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
