<template>
  <div class="backlog-toolbar">
    <div class="toolbar-left">
      <h2>Backlog</h2>
    </div>
    <div class="toolbar-right">
      <button class="btn-secondary" @click="$emit('create-sprint')">+ Sprint</button>
      <button class="btn-primary" @click="$emit('create-issue')">+ Issue</button>
    </div>
  </div>
</template>

<script setup lang="ts">
defineEmits<{
  'create-issue': []
  'create-sprint': []
}>()
</script>

<style scoped>
.backlog-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  border-bottom: 1px solid var(--color-border);
}

.toolbar-left h2 {
  font-size: 16px;
  font-weight: 600;
}

.toolbar-right {
  display: flex;
  gap: 8px;
}

.btn-primary {
  padding: 6px 14px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 600;
}

.btn-primary:hover {
  background: var(--color-primary-dark);
}

.btn-secondary {
  padding: 6px 14px;
  background: transparent;
  color: var(--color-text-secondary);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 500;
}

.btn-secondary:hover {
  background: var(--color-surface-hover);
}
</style>
