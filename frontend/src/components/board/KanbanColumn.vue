<template>
  <div class="kanban-column">
    <div class="column-header">
      <div class="column-title">
        <span class="column-dot" :style="{ background: column.color }"></span>
        <span class="column-name">{{ column.name }}</span>
        <span class="column-count">{{ issues.length }}</span>
      </div>
      <WipLimit v-if="column.wipLimit" :current="issues.length" :limit="column.wipLimit" />
    </div>
    <div
      ref="listRef"
      class="column-list"
      :data-column-id="column.id"
      :data-status="column.status"
    >
      <KanbanCard
        v-for="issue in issues"
        :key="issue.id"
        :issue="issue"
        @click="$emit('open-issue', issue)"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { BoardColumn, Issue } from '@/types'
import { useDragDrop } from '@/composables/useDragDrop'
import KanbanCard from './KanbanCard.vue'
import WipLimit from './WipLimit.vue'

const props = defineProps<{
  column: BoardColumn
  issues: Issue[]
}>()

const emit = defineEmits<{
  'move-issue': [issueId: string, position: number]
  'open-issue': [issue: Issue]
}>()

const listRef = ref<HTMLElement | null>(null)

useDragDrop(listRef, {
  group: 'kanban',
  animation: 150,
  onSort: (oldIndex, newIndex, _fromId, _toId) => {
    const issue = props.issues[oldIndex]
    if (issue) {
      emit('move-issue', issue.id, newIndex)
    }
  }
})
</script>

<style scoped>
.kanban-column {
  min-width: 280px;
  max-width: 320px;
  flex: 1;
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
  display: flex;
  flex-direction: column;
  max-height: 100%;
}

.column-header {
  padding: 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid var(--color-border);
}

.column-title {
  display: flex;
  align-items: center;
  gap: 8px;
}

.column-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
}

.column-name {
  font-size: 13px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.column-count {
  font-size: 12px;
  color: var(--color-text-muted);
  background: var(--color-bg);
  padding: 0 6px;
  border-radius: 10px;
}

.column-list {
  padding: 8px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  overflow-y: auto;
  flex: 1;
  min-height: 100px;
}
</style>
