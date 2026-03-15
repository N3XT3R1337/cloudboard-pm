<template>
  <div class="analytics-view">
    <div class="analytics-header">
      <h2>Analytics</h2>
      <select v-model="selectedSprint" class="sprint-select" @change="loadData">
        <option value="">All Sprints</option>
        <option v-for="sprint in sprintsStore.sprints" :key="sprint.id" :value="sprint.id">
          {{ sprint.name }}
        </option>
      </select>
    </div>
    <div v-if="analyticsStore.loading" class="loading-state">
      <LoadingSpinner />
    </div>
    <div v-else class="charts-grid">
      <div class="chart-card">
        <h3>Burndown</h3>
        <BurndownChart :data="analyticsStore.burndown" />
      </div>
      <div class="chart-card">
        <h3>Velocity</h3>
        <VelocityChart :data="analyticsStore.velocity" />
      </div>
      <div class="chart-card">
        <h3>Cumulative Flow</h3>
        <CumulativeFlowChart :data="analyticsStore.cumulativeFlow" />
      </div>
      <div class="chart-card">
        <h3>Cycle Time</h3>
        <CycleTimeChart :data="analyticsStore.cycleTime" />
      </div>
      <div class="chart-card wide">
        <h3>Workload Heatmap</h3>
        <WorkloadHeatmap :data="analyticsStore.workload" />
      </div>
      <div class="chart-card wide">
        <h3>Gantt Chart</h3>
        <GanttChart :project-id="projectId" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useAnalyticsStore } from '@/stores/analytics'
import { useSprintsStore } from '@/stores/sprints'
import BurndownChart from '@/components/charts/BurndownChart.vue'
import VelocityChart from '@/components/charts/VelocityChart.vue'
import CumulativeFlowChart from '@/components/charts/CumulativeFlowChart.vue'
import CycleTimeChart from '@/components/charts/CycleTimeChart.vue'
import WorkloadHeatmap from '@/components/charts/WorkloadHeatmap.vue'
import GanttChart from '@/components/charts/GanttChart.vue'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'

const route = useRoute()
const analyticsStore = useAnalyticsStore()
const sprintsStore = useSprintsStore()

const projectId = computed(() => route.params.projectId as string)
const selectedSprint = ref('')

async function loadData() {
  await analyticsStore.fetchAll(projectId.value, selectedSprint.value || undefined)
}

onMounted(async () => {
  await sprintsStore.fetchSprints(projectId.value)
  if (sprintsStore.activeSprint) {
    selectedSprint.value = sprintsStore.activeSprint.id
  }
  await loadData()
})
</script>

<style scoped>
.analytics-view {
  padding: 24px;
  height: 100%;
  overflow-y: auto;
}

.analytics-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.analytics-header h2 {
  font-size: 20px;
  font-weight: 700;
}

.sprint-select {
  padding: 8px 12px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 14px;
  outline: none;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.chart-card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 20px;
}

.chart-card.wide {
  grid-column: span 2;
}

.chart-card h3 {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text-secondary);
  margin-bottom: 16px;
}

.loading-state {
  display: flex;
  justify-content: center;
  padding: 80px 0;
}
</style>
