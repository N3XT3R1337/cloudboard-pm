<template>
  <div class="board-header">
    <div class="header-left">
      <h2>{{ board?.name || 'Board' }}</h2>
      <span v-if="project" class="project-info">{{ project.key }}</span>
    </div>
    <div class="header-right">
      <button class="btn-create" @click="$emit('create-issue')">
        + Create Issue
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Project, Board } from '@/types'

defineProps<{
  project: Project | null
  board: Board | null
}>()

defineEmits<{ 'create-issue': [] }>()
</script>

<style scoped>
.board-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  border-bottom: 1px solid var(--color-border);
}

.header-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.header-left h2 {
  font-size: 16px;
  font-weight: 600;
}

.project-info {
  font-size: 12px;
  color: var(--color-primary);
  background: rgba(99, 102, 241, 0.15);
  padding: 2px 8px;
  border-radius: var(--radius-sm);
}

.header-right {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn-create {
  padding: 6px 14px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 600;
  transition: background var(--transition);
}

.btn-create:hover {
  background: var(--color-primary-dark);
}
</style>
