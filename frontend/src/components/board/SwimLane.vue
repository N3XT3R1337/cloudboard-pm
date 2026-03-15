<template>
  <div class="swim-lane" :class="{ collapsed: isCollapsed }">
    <div class="lane-header" @click="isCollapsed = !isCollapsed">
      <span class="toggle-icon">{{ isCollapsed ? '&#9654;' : '&#9660;' }}</span>
      <span class="lane-label">{{ label }}</span>
      <span class="lane-count">{{ issues.length }}</span>
    </div>
    <div v-if="!isCollapsed" class="lane-content">
      <slot></slot>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { Issue } from '@/types'

defineProps<{
  label: string
  issues: Issue[]
}>()

const isCollapsed = ref(false)
</script>

<style scoped>
.swim-lane {
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  overflow: hidden;
}

.lane-header {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  background: var(--color-surface-elevated);
  cursor: pointer;
  user-select: none;
}

.lane-header:hover {
  background: var(--color-surface-hover);
}

.toggle-icon {
  font-size: 10px;
  color: var(--color-text-muted);
}

.lane-label {
  font-size: 13px;
  font-weight: 600;
}

.lane-count {
  font-size: 12px;
  color: var(--color-text-muted);
  margin-left: auto;
}

.lane-content {
  padding: 8px;
}
</style>
