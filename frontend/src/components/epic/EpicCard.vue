<template>
  <div class="epic-card">
    <div class="epic-color" :style="{ background: epic.color }"></div>
    <div class="epic-content">
      <div class="epic-header">
        <h4>{{ epic.name }}</h4>
        <div class="epic-actions">
          <button class="btn-icon" @click="$emit('edit')">&#9998;</button>
          <button class="btn-icon danger" @click="$emit('delete')">&#10005;</button>
        </div>
      </div>
      <p v-if="epic.description" class="epic-desc">{{ epic.description }}</p>
      <EpicProgress :epic="epic" />
      <div class="epic-meta">
        <span v-if="epic.startDate">{{ formatDate(epic.startDate) }} - {{ formatDate(epic.endDate) }}</span>
        <span>{{ epic.issues?.length || 0 }} issues</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Epic } from '@/types'
import { formatDate } from '@/utils/formatters'
import EpicProgress from './EpicProgress.vue'

defineProps<{ epic: Epic }>()
defineEmits<{ edit: []; delete: [] }>()
</script>

<style scoped>
.epic-card {
  display: flex;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  overflow: hidden;
}

.epic-color {
  width: 4px;
  flex-shrink: 0;
}

.epic-content {
  flex: 1;
  padding: 16px;
}

.epic-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}

.epic-header h4 {
  font-size: 15px;
  font-weight: 600;
}

.epic-actions {
  display: flex;
  gap: 4px;
}

.btn-icon {
  width: 28px;
  height: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  border-radius: var(--radius-sm);
  color: var(--color-text-muted);
  font-size: 14px;
}

.btn-icon:hover {
  background: var(--color-surface-hover);
  color: var(--color-text);
}

.btn-icon.danger:hover {
  color: var(--color-danger);
}

.epic-desc {
  font-size: 13px;
  color: var(--color-text-secondary);
  margin-bottom: 12px;
}

.epic-meta {
  display: flex;
  gap: 16px;
  font-size: 12px;
  color: var(--color-text-muted);
  margin-top: 8px;
}
</style>
