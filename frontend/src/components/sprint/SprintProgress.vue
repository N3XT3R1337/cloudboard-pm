<template>
  <div class="sprint-progress">
    <div class="progress-bar">
      <div class="progress-fill" :style="{ width: progressPercent + '%' }"></div>
    </div>
    <div class="progress-stats">
      <span>{{ doneCount }} of {{ total }} issues done ({{ progressPercent }}%)</span>
      <span>{{ totalPoints }} points</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { Sprint, Issue } from '@/types'

const props = defineProps<{
  sprint: Sprint
  issues: Issue[]
}>()

const total = computed(() => props.issues.length)
const doneCount = computed(() => props.issues.filter((i) => i.status === 'done').length)
const progressPercent = computed(() => {
  if (total.value === 0) return 0
  return Math.round((doneCount.value / total.value) * 100)
})
const totalPoints = computed(() =>
  props.issues.reduce((sum, i) => sum + (i.storyPoints || 0), 0)
)
</script>

<style scoped>
.sprint-progress {
  margin: 8px 0;
}

.progress-bar {
  height: 6px;
  background: var(--color-bg);
  border-radius: 3px;
  overflow: hidden;
  margin-bottom: 6px;
}

.progress-fill {
  height: 100%;
  background: var(--color-primary);
  border-radius: 3px;
  transition: width 0.3s ease;
}

.progress-stats {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  color: var(--color-text-muted);
}
</style>
