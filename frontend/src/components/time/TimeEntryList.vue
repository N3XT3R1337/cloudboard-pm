<template>
  <div class="time-entry-list">
    <div v-if="entries.length === 0" class="empty">No time entries</div>
    <div v-for="entry in entries" :key="entry.id" class="entry-row">
      <Avatar v-if="entry.user" :user="entry.user" :size="24" />
      <span class="entry-hours">{{ formatHours(entry.hours) }}</span>
      <span class="entry-desc">{{ entry.description || 'No description' }}</span>
      <span class="entry-date">{{ formatDate(entry.date) }}</span>
      <button class="btn-delete" @click="$emit('delete', entry)">&#10005;</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { TimeEntry } from '@/types'
import { formatHours, formatDate } from '@/utils/formatters'
import Avatar from '@/components/common/Avatar.vue'

defineProps<{
  entries: TimeEntry[]
  projectId: string
}>()

defineEmits<{ delete: [entry: TimeEntry] }>()
</script>

<style scoped>
.time-entry-list {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
}

.empty {
  padding: 20px;
  text-align: center;
  font-size: 13px;
  color: var(--color-text-muted);
}

.entry-row {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 16px;
  border-bottom: 1px solid var(--color-border);
}

.entry-row:last-child {
  border-bottom: none;
}

.entry-hours {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-primary);
  min-width: 50px;
}

.entry-desc {
  flex: 1;
  font-size: 13px;
  color: var(--color-text-secondary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.entry-date {
  font-size: 12px;
  color: var(--color-text-muted);
}

.btn-delete {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  border-radius: var(--radius-sm);
  color: var(--color-text-muted);
  font-size: 12px;
  cursor: pointer;
}

.btn-delete:hover {
  color: var(--color-danger);
  background: rgba(239, 68, 68, 0.1);
}
</style>
