<template>
  <div class="issue-card" @click="$emit('click')">
    <IssueTypeBadge :type="issue.type" />
    <span class="issue-key">{{ issue.key }}</span>
    <span class="issue-title">{{ issue.title }}</span>
    <IssuePriorityIcon :priority="issue.priority" />
    <Avatar v-if="issue.assignee" :user="issue.assignee" :size="20" />
  </div>
</template>

<script setup lang="ts">
import type { Issue } from '@/types'
import IssueTypeBadge from './IssueTypeBadge.vue'
import IssuePriorityIcon from './IssuePriorityIcon.vue'
import Avatar from '@/components/common/Avatar.vue'

defineProps<{ issue: Issue }>()
defineEmits<{ click: [] }>()
</script>

<style scoped>
.issue-card {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 10px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: border-color var(--transition);
}

.issue-card:hover {
  border-color: var(--color-primary);
}

.issue-key {
  font-size: 12px;
  color: var(--color-text-muted);
  font-weight: 500;
}

.issue-title {
  flex: 1;
  font-size: 13px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
</style>
