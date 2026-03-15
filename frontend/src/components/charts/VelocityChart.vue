<template>
  <div class="velocity-chart">
    <Bar v-if="data.length > 0" :data="chartData" :options="chartOptions" />
    <div v-else class="no-data">No velocity data available</div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { Bar } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js'
import type { VelocityData } from '@/types'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)

const props = defineProps<{ data: VelocityData[] }>()

const chartData = computed(() => ({
  labels: props.data.map((d) => d.sprint),
  datasets: [
    {
      label: 'Committed',
      data: props.data.map((d) => d.committed),
      backgroundColor: 'rgba(99, 102, 241, 0.5)',
      borderColor: '#6366f1',
      borderWidth: 1
    },
    {
      label: 'Completed',
      data: props.data.map((d) => d.completed),
      backgroundColor: 'rgba(34, 197, 94, 0.5)',
      borderColor: '#22c55e',
      borderWidth: 1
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
.velocity-chart {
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
