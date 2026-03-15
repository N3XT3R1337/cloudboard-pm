<template>
  <div class="kanban-card" @click="$emit('click')">
    <div class="card-top">
      <IssueTypeBadge :type="issue.type" />
      <IssuePriorityIcon :priority="issue.priority" />
    </div>
    <div class="card-key">{{ issue.key }}</div>
    <div class="card-title">{{ issue.title }}</div>
    <div class="card-bottom">
      <div class="card-labels">
        <Badge v-for="label in issue.labels" :key="label.id" :color="label.color" :text="label.name" />
      </div>
      <div class="card-meta">
        <span v-if="issue.storyPoints !== null" class="story-points">{{ issue.storyPoints }}</span>
        <Avatar v-if="issue.assignee" :user="issue.assignee" :size="22" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Issue } from '@/types'
import IssueTypeBadge from '@/components/issue/IssueTypeBadge.vue'
import IssuePriorityIcon from '@/components/issue/IssuePriorityIcon.vue'
import Badge from '@/components/common/Badge.vue'
import Avatar from '@/components/common/Avatar.vue'

defineProps<{ issue: Issue }>()
defineEmits<{ click: [] }>()
</script>

<style scoped>
.kanban-card {
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: 10px;
  cursor: pointer;
  transition: border-color var(--transition), box-shadow var(--transition);
}

.kanban-card:hover {
  border-color: var(--color-primary);
  box-shadow: var(--shadow-sm);
}

.card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
}

.card-key {
  font-size: 11px;
  color: var(--color-text-muted);
  margin-bottom: 4px;
}

.card-title {
  font-size: 13px;
  font-weight: 500;
  line-height: 1.4;
  margin-bottom: 8px;
}

.card-bottom {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.card-labels {
  display: flex;
  gap: 4px;
  flex-wrap: wrap;
}

.card-meta {
  display: flex;
  align-items: center;
  gap: 6px;
}

.story-points {
  font-size: 11px;
  font-weight: 600;
  color: var(--color-text-muted);
  background: var(--color-surface);
  padding: 1px 6px;
  border-radius: var(--radius-sm);
}
</style>
