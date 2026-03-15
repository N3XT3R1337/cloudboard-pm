<template>
  <div v-if="subtasks.length > 0" class="subtask-list">
    <h4>Subtasks</h4>
    <div class="subtasks">
      <div v-for="subtask in subtasks" :key="subtask.id" class="subtask-item">
        <IssueStatusBadge :status="subtask.status" />
        <span class="subtask-key">{{ subtask.key }}</span>
        <span class="subtask-title">{{ subtask.title }}</span>
        <Avatar v-if="subtask.assignee" :user="subtask.assignee" :size="18" />
      </div>
    </div>
    <div class="progress-bar">
      <div class="progress-fill" :style="{ width: progressPercent + '%' }"></div>
    </div>
    <span class="progress-text">{{ doneCount }}/{{ subtasks.length }} done</span>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { Issue } from '@/types'
import IssueStatusBadge from './IssueStatusBadge.vue'
import Avatar from '@/components/common/Avatar.vue'

const props = defineProps<{
  subtasks: Issue[]
  projectId: string
}>()

const doneCount = computed(() => props.subtasks.filter((s) => s.status === 'done').length)
const progressPercent = computed(() => {
  if (props.subtasks.length === 0) return 0
  return Math.round((doneCount.value / props.subtasks.length) * 100)
})
</script>

<style scoped>
.subtask-list h4 {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text-secondary);
  margin-bottom: 8px;
}

.subtasks {
  display: flex;
  flex-direction: column;
  gap: 4px;
  margin-bottom: 8px;
}

.subtask-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 8px;
  background: var(--color-surface);
  border-radius: var(--radius-sm);
}

.subtask-key {
  font-size: 12px;
  color: var(--color-text-muted);
}

.subtask-title {
  flex: 1;
  font-size: 13px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.progress-bar {
  height: 4px;
  background: var(--color-surface);
  border-radius: 2px;
  overflow: hidden;
  margin-bottom: 4px;
}

.progress-fill {
  height: 100%;
  background: var(--color-success);
  border-radius: 2px;
  transition: width 0.3s ease;
}

.progress-text {
  font-size: 12px;
  color: var(--color-text-muted);
}
</style>
