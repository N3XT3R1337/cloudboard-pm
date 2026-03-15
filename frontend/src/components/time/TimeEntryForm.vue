<template>
  <form class="time-entry-form" @submit.prevent="handleSubmit">
    <div class="field">
      <label>Hours</label>
      <input v-model.number="form.hours" type="number" step="0.25" min="0.25" required />
    </div>
    <div class="field">
      <label>Description</label>
      <input v-model="form.description" type="text" placeholder="What did you work on?" />
    </div>
    <div class="field">
      <label>Date</label>
      <input v-model="form.date" type="date" required />
    </div>
    <button type="submit" class="btn-primary">Log Time</button>
  </form>
</template>

<script setup lang="ts">
import { reactive } from 'vue'
import dayjs from 'dayjs'
import type { TimeEntry } from '@/types'

const emit = defineEmits<{
  submit: [data: Partial<TimeEntry>]
}>()

const form = reactive({
  hours: 1,
  description: '',
  date: dayjs().format('YYYY-MM-DD')
})

function handleSubmit() {
  emit('submit', { ...form })
  form.hours = 1
  form.description = ''
}
</script>

<style scoped>
.time-entry-form {
  display: flex;
  gap: 12px;
  align-items: flex-end;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.field label {
  font-size: 12px;
  color: var(--color-text-secondary);
}

.field input {
  padding: 6px 10px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  outline: none;
}

.field input:focus {
  border-color: var(--color-primary);
}

.field input[type="number"] {
  width: 80px;
}

.btn-primary {
  padding: 6px 14px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
}

.btn-primary:hover {
  background: var(--color-primary-dark);
}
</style>
