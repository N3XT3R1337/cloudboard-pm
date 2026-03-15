<template>
  <div class="sprint-board">
    <div class="board-columns">
      <div v-for="status in statuses" :key="status" class="sprint-column">
        <div class="column-header">
          <IssueStatusBadge :status="status" />
          <span class="count">{{ getStatusIssues(status).length }}</span>
        </div>
        <div class="column-issues">
          <IssueCard
            v-for="issue in getStatusIssues(status)"
            :key="issue.id"
            :issue="issue"
            @click="$emit('open-issue', issue)"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { IssueStatus, type Issue } from '@/types'
import IssueCard from '@/components/issue/IssueCard.vue'
import IssueStatusBadge from '@/components/issue/IssueStatusBadge.vue'

const props = defineProps<{
  issues: Issue[]
  projectId: string
}>()

defineEmits<{
  'open-issue': [issue: Issue]
}>()

const statuses = [IssueStatus.TODO, IssueStatus.IN_PROGRESS, IssueStatus.IN_REVIEW, IssueStatus.DONE]

function getStatusIssues(status: IssueStatus) {
  return props.issues.filter((i) => i.status === status)
}
</script>

<style scoped>
.sprint-board {
  margin-top: 16px;
}

.board-columns {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
}

.sprint-column {
  background: var(--color-bg);
  border-radius: var(--radius-md);
  padding: 8px;
  min-height: 120px;
}

.column-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 4px 8px;
  margin-bottom: 8px;
}

.count {
  font-size: 12px;
  color: var(--color-text-muted);
}

.column-issues {
  display: flex;
  flex-direction: column;
  gap: 4px;
}
</style>
