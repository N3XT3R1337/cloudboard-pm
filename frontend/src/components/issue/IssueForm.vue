<template>
  <form class="issue-form" @submit.prevent="handleSubmit">
    <div class="field">
      <label>Title</label>
      <input v-model="form.title" type="text" required placeholder="Issue title" />
    </div>
    <div class="field">
      <label>Description</label>
      <textarea v-model="form.description" rows="4" placeholder="Describe the issue"></textarea>
    </div>
    <div class="field-row">
      <div class="field">
        <label>Type</label>
        <select v-model="form.type">
          <option value="story">Story</option>
          <option value="bug">Bug</option>
          <option value="task">Task</option>
          <option value="subtask">Subtask</option>
        </select>
      </div>
      <div class="field">
        <label>Priority</label>
        <select v-model="form.priority">
          <option value="critical">Critical</option>
          <option value="high">High</option>
          <option value="medium">Medium</option>
          <option value="low">Low</option>
          <option value="none">None</option>
        </select>
      </div>
    </div>
    <div class="field-row">
      <div class="field">
        <label>Status</label>
        <select v-model="form.status">
          <option value="backlog">Backlog</option>
          <option value="todo">To Do</option>
          <option value="in_progress">In Progress</option>
          <option value="in_review">In Review</option>
          <option value="done">Done</option>
        </select>
      </div>
      <div class="field">
        <label>Story Points</label>
        <select v-model="form.storyPoints">
          <option :value="null">None</option>
          <option :value="1">1</option>
          <option :value="2">2</option>
          <option :value="3">3</option>
          <option :value="5">5</option>
          <option :value="8">8</option>
          <option :value="13">13</option>
          <option :value="21">21</option>
        </select>
      </div>
    </div>
    <div class="field">
      <label>Due Date</label>
      <input v-model="form.dueDate" type="date" />
    </div>
    <div class="form-actions">
      <button type="button" class="btn-secondary" @click="$emit('cancel')">Cancel</button>
      <button type="submit" class="btn-primary">Create Issue</button>
    </div>
  </form>
</template>

<script setup lang="ts">
import { reactive } from 'vue'
import { IssueType, IssuePriority, IssueStatus, type Issue } from '@/types'

defineProps<{ projectId: string }>()

const emit = defineEmits<{
  submit: [data: Partial<Issue>]
  cancel: []
}>()

const form = reactive({
  title: '',
  description: '',
  type: IssueType.STORY as string,
  priority: IssuePriority.MEDIUM as string,
  status: IssueStatus.BACKLOG as string,
  storyPoints: null as number | null,
  dueDate: ''
})

function handleSubmit() {
  emit('submit', {
    title: form.title,
    description: form.description,
    type: form.type as IssueType,
    priority: form.priority as IssuePriority,
    status: form.status as IssueStatus,
    storyPoints: form.storyPoints,
    dueDate: form.dueDate || null
  })
}
</script>

<style scoped>
.issue-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
}

.field label {
  font-size: 14px;
  font-weight: 500;
  color: var(--color-text-secondary);
}

.field input,
.field textarea,
.field select {
  padding: 8px 12px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 14px;
  outline: none;
}

.field input:focus,
.field textarea:focus,
.field select:focus {
  border-color: var(--color-primary);
}

.field-row {
  display: flex;
  gap: 12px;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
  margin-top: 8px;
}

.btn-primary {
  padding: 8px 16px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 14px;
  font-weight: 600;
}

.btn-primary:hover {
  background: var(--color-primary-dark);
}

.btn-secondary {
  padding: 8px 16px;
  background: var(--color-surface);
  color: var(--color-text);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  font-size: 14px;
}
</style>
