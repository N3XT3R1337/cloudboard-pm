<template>
  <div class="sprint-header">
    <div class="header-left">
      <h3>{{ sprint.name }}</h3>
      <IssueStatusBadge :status="sprint.status as any" />
      <span v-if="sprint.startDate" class="dates">
        {{ formatDate(sprint.startDate) }} - {{ formatDate(sprint.endDate) }}
      </span>
    </div>
    <div class="header-right">
      <button
        v-if="sprint.status === 'planning'"
        class="btn-action"
        @click="handleStart"
      >Start Sprint</button>
      <button
        v-if="sprint.status === 'active'"
        class="btn-action complete"
        @click="handleComplete"
      >Complete Sprint</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Sprint } from '@/types'
import { formatDate } from '@/utils/formatters'
import { useSprintsStore } from '@/stores/sprints'
import IssueStatusBadge from '@/components/issue/IssueStatusBadge.vue'
import dayjs from 'dayjs'

const props = defineProps<{
  sprint: Sprint
  projectId: string
}>()

const sprintsStore = useSprintsStore()

async function handleStart() {
  await sprintsStore.startSprint(props.projectId, props.sprint.id, {
    startDate: dayjs().format('YYYY-MM-DD'),
    endDate: dayjs().add(14, 'day').format('YYYY-MM-DD')
  })
}

async function handleComplete() {
  await sprintsStore.completeSprint(props.projectId, props.sprint.id)
}
</script>

<style scoped>
.sprint-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.header-left h3 {
  font-size: 16px;
  font-weight: 600;
}

.dates {
  font-size: 12px;
  color: var(--color-text-muted);
}

.header-right {
  display: flex;
  gap: 8px;
}

.btn-action {
  padding: 6px 14px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 600;
}

.btn-action:hover {
  background: var(--color-primary-dark);
}

.btn-action.complete {
  background: var(--color-success);
}

.btn-action.complete:hover {
  opacity: 0.9;
}
</style>
