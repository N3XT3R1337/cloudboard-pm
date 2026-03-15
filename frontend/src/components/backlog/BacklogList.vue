<template>
  <div ref="listRef" class="backlog-list" :data-id="'backlog'">
    <BacklogItem
      v-for="issue in issues"
      :key="issue.id"
      :issue="issue"
      :project-id="projectId"
      @click="$emit('open-issue', issue)"
    />
    <div v-if="issues.length === 0" class="empty-list">
      No issues in backlog
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { Issue } from '@/types'
import { useDragDrop } from '@/composables/useDragDrop'
import BacklogItem from './BacklogItem.vue'

const props = defineProps<{
  issues: Issue[]
  projectId: string
}>()

const emit = defineEmits<{
  'open-issue': [issue: Issue]
  'move-issue': [issueId: string, sprintId: string | null]
}>()

const listRef = ref<HTMLElement | null>(null)

useDragDrop(listRef, {
  group: 'backlog',
  handle: '.drag-handle',
  onSort: (oldIndex, _newIndex, _fromId, _toId) => {
    const issue = props.issues[oldIndex]
    if (issue) {
      emit('move-issue', issue.id, null)
    }
  }
})
</script>

<style scoped>
.backlog-list {
  min-height: 60px;
}

.empty-list {
  padding: 20px;
  text-align: center;
  font-size: 13px;
  color: var(--color-text-muted);
}
</style>
