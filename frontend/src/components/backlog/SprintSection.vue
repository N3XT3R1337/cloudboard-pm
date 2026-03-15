<template>
  <div class="sprint-section">
    <div class="section-header">
      <div class="header-left">
        <button class="toggle" @click="collapsed = !collapsed">
          {{ collapsed ? '&#9654;' : '&#9660;' }}
        </button>
        <h3>{{ sprint.name }}</h3>
        <span class="label-tag">{{ label }}</span>
        <span class="count">{{ issues.length }} issues</span>
      </div>
      <div class="header-right">
        <SprintProgress v-if="sprint.status === 'active'" :sprint="sprint" :issues="issues" />
      </div>
    </div>
    <div v-if="!collapsed" ref="listRef" class="section-list" :data-id="sprint.id">
      <BacklogItem
        v-for="issue in issues"
        :key="issue.id"
        :issue="issue"
        :project-id="projectId"
        @click="$emit('open-issue', issue)"
      />
      <div v-if="issues.length === 0" class="empty-sprint">
        Drag issues here to plan your sprint
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { Sprint, Issue } from '@/types'
import { useDragDrop } from '@/composables/useDragDrop'
import BacklogItem from './BacklogItem.vue'
import SprintProgress from '@/components/sprint/SprintProgress.vue'

const props = defineProps<{
  sprint: Sprint
  issues: Issue[]
  projectId: string
  label: string
}>()

const emit = defineEmits<{
  'open-issue': [issue: Issue]
  'move-issue': [issueId: string, sprintId: string | null]
}>()

const collapsed = ref(false)
const listRef = ref<HTMLElement | null>(null)

useDragDrop(listRef, {
  group: 'backlog',
  handle: '.drag-handle',
  onSort: (oldIndex, _newIndex, _fromId, _toId) => {
    const issue = props.issues[oldIndex]
    if (issue) {
      emit('move-issue', issue.id, props.sprint.id)
    }
  }
})
</script>

<style scoped>
.sprint-section {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 16px;
  border-bottom: 1px solid var(--color-border);
}

.header-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.toggle {
  background: none;
  border: none;
  color: var(--color-text-muted);
  font-size: 10px;
  padding: 4px;
  cursor: pointer;
}

.section-header h3 {
  font-size: 14px;
  font-weight: 600;
}

.label-tag {
  font-size: 11px;
  color: var(--color-primary);
  background: rgba(99, 102, 241, 0.15);
  padding: 1px 6px;
  border-radius: var(--radius-sm);
}

.count {
  font-size: 12px;
  color: var(--color-text-muted);
}

.section-list {
  min-height: 40px;
}

.empty-sprint {
  padding: 20px;
  text-align: center;
  font-size: 13px;
  color: var(--color-text-muted);
}
</style>
