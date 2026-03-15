<template>
  <div class="issue-list">
    <IssueCard
      v-for="issue in issues"
      :key="issue.id"
      :issue="issue"
      @click="$emit('open-issue', issue)"
    />
    <div v-if="issues.length === 0" class="empty">No issues</div>
  </div>
</template>

<script setup lang="ts">
import type { Issue } from '@/types'
import IssueCard from './IssueCard.vue'

defineProps<{ issues: Issue[] }>()
defineEmits<{ 'open-issue': [issue: Issue] }>()
</script>

<style scoped>
.issue-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.empty {
  padding: 16px;
  text-align: center;
  font-size: 13px;
  color: var(--color-text-muted);
}
</style>
