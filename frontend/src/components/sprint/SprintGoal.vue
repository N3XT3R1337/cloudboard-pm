<template>
  <div v-if="sprint.goal" class="sprint-goal">
    <span class="goal-label">Goal:</span>
    <span class="goal-text">{{ sprint.goal }}</span>
  </div>
</template>

<script setup lang="ts">
import type { Sprint } from '@/types'

defineProps<{ sprint: Sprint }>()
</script>

<style scoped>
.sprint-goal {
  padding: 8px 12px;
  background: rgba(99, 102, 241, 0.08);
  border-radius: var(--radius-md);
  border-left: 3px solid var(--color-primary);
  margin: 8px 0;
}

.goal-label {
  font-size: 12px;
  font-weight: 600;
  color: var(--color-primary);
  margin-right: 6px;
}

.goal-text {
  font-size: 13px;
  color: var(--color-text-secondary);
}
</style>
