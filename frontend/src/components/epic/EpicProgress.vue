<template>
  <div class="epic-progress">
    <div class="progress-bar">
      <div class="progress-fill" :style="{ width: epic.progress + '%', background: epic.color }"></div>
    </div>
    <span class="progress-text">{{ epic.progress }}%</span>
  </div>
</template>

<script setup lang="ts">
import type { Epic } from '@/types'

defineProps<{ epic: Epic }>()
</script>

<style scoped>
.epic-progress {
  display: flex;
  align-items: center;
  gap: 8px;
}

.progress-bar {
  flex: 1;
  height: 4px;
  background: var(--color-bg);
  border-radius: 2px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  border-radius: 2px;
  transition: width 0.3s ease;
}

.progress-text {
  font-size: 12px;
  color: var(--color-text-muted);
  min-width: 36px;
}
</style>
