<template>
  <div class="date-picker">
    <input
      type="date"
      :value="value || ''"
      class="date-input"
      @change="handleChange"
    />
    <button v-if="value" class="clear-btn" @click="$emit('update', null)">&#10005;</button>
  </div>
</template>

<script setup lang="ts">
defineProps<{ value: string | null }>()
const emit = defineEmits<{ update: [value: string | null] }>()

function handleChange(e: Event) {
  const target = e.target as HTMLInputElement
  emit('update', target.value || null)
}
</script>

<style scoped>
.date-picker {
  display: flex;
  align-items: center;
  gap: 4px;
}

.date-input {
  padding: 6px 8px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  outline: none;
  flex: 1;
}

.date-input:focus {
  border-color: var(--color-primary);
}

.clear-btn {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  color: var(--color-text-muted);
  font-size: 11px;
  cursor: pointer;
  border-radius: var(--radius-sm);
}

.clear-btn:hover {
  color: var(--color-text);
  background: var(--color-surface-hover);
}
</style>
