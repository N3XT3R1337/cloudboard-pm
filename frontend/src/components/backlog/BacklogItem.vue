<template>
  <div class="backlog-item" @click="$emit('click')">
    <DragHandle />
    <IssueTypeBadge :type="issue.type" />
    <span class="issue-key">{{ issue.key }}</span>
    <span class="issue-title">{{ issue.title }}</span>
    <div class="item-right">
      <IssuePriorityIcon :priority="issue.priority" />
      <IssueStatusBadge :status="issue.status" />
      <span v-if="issue.storyPoints !== null" class="story-points">{{ issue.storyPoints }}</span>
      <Avatar v-if="issue.assignee" :user="issue.assignee" :size="22" />
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Issue } from '@/types'
import DragHandle from './DragHandle.vue'
import IssueTypeBadge from '@/components/issue/IssueTypeBadge.vue'
import IssuePriorityIcon from '@/components/issue/IssuePriorityIcon.vue'
import IssueStatusBadge from '@/components/issue/IssueStatusBadge.vue'
import Avatar from '@/components/common/Avatar.vue'

defineProps<{
  issue: Issue
  projectId: string
}>()

defineEmits<{ click: [] }>()
</script>

<style scoped>
.backlog-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  border-bottom: 1px solid var(--color-border);
  cursor: pointer;
  transition: background var(--transition);
}

.backlog-item:hover {
  background: var(--color-surface-hover);
}

.backlog-item:last-child {
  border-bottom: none;
}

.issue-key {
  font-size: 12px;
  color: var(--color-text-muted);
  font-weight: 500;
  min-width: 60px;
}

.issue-title {
  flex: 1;
  font-size: 13px;
  font-weight: 500;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.item-right {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.story-points {
  font-size: 11px;
  font-weight: 600;
  color: var(--color-text-muted);
  background: var(--color-bg);
  padding: 1px 6px;
  border-radius: var(--radius-sm);
}
</style>
