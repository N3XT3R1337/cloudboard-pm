<template>
  <div class="kanban-board">
    <KanbanColumn
      v-for="column in sortedColumns"
      :key="column.id"
      :column="column"
      :issues="getColumnIssues(column)"
      @move-issue="(issueId, position) => $emit('move-issue', issueId, column.status, position)"
      @open-issue="(issue) => $emit('open-issue', issue)"
    />
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { Board, Issue, IssueStatus } from '@/types'
import KanbanColumn from './KanbanColumn.vue'

const props = defineProps<{
  board: Board
  issues: Issue[]
}>()

defineEmits<{
  'move-issue': [issueId: string, status: IssueStatus, position: number]
  'open-issue': [issue: Issue]
}>()

const sortedColumns = computed(() =>
  [...props.board.columns].sort((a, b) => a.position - b.position)
)

function getColumnIssues(column: { status: IssueStatus }) {
  return props.issues
    .filter((i) => i.status === column.status)
    .sort((a, b) => a.position - b.position)
}
</script>

<style scoped>
.kanban-board {
  display: flex;
  gap: 12px;
  padding: 16px;
  overflow-x: auto;
  flex: 1;
  align-items: flex-start;
}
</style>
