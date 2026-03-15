<template>
  <div class="empty-state">
    <div class="empty-icon">&#9744;</div>
    <h3>{{ title }}</h3>
    <p>{{ description }}</p>
    <button v-if="actionText" class="btn-action" @click="$emit('action')">{{ actionText }}</button>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  title: string
  description: string
  actionText?: string
}>()

defineEmits<{ action: [] }>()
</script>

<style scoped>
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  padding: 40px;
  text-align: center;
}

.empty-icon {
  font-size: 36px;
  opacity: 0.3;
}

.empty-state h3 {
  font-size: 16px;
  font-weight: 600;
}

.empty-state p {
  font-size: 14px;
  color: var(--color-text-secondary);
  max-width: 300px;
}

.btn-action {
  margin-top: 8px;
  padding: 8px 16px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
}

.btn-action:hover {
  background: var(--color-primary-dark);
}
</style>
