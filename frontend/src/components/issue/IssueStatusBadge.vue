<template>
  <span class="status-badge" :style="{ background: bgColor, color: textColor }">
    {{ label }}
  </span>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { IssueStatus } from '@/types'
import { statusColor } from '@/utils/formatters'

const props = defineProps<{ status: IssueStatus }>()

const textColor = computed(() => statusColor(props.status))
const bgColor = computed(() => statusColor(props.status) + '22')

const label = computed(() => {
  const labels: Record<string, string> = {
    backlog: 'Backlog',
    todo: 'To Do',
    in_progress: 'In Progress',
    in_review: 'In Review',
    done: 'Done',
    cancelled: 'Cancelled'
  }
  return labels[props.status] || props.status
})
</script>

<style scoped>
.status-badge {
  font-size: 11px;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 10px;
  white-space: nowrap;
}
</style>
