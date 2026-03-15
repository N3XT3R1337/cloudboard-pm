<template>
  <div class="comment-item">
    <Avatar :user="comment.author" :size="28" />
    <div class="comment-content">
      <div class="comment-header">
        <span class="author-name">{{ comment.author.displayName }}</span>
        <span class="comment-time">{{ formatRelative(comment.createdAt) }}</span>
        <div class="comment-actions">
          <button class="action-btn" @click="startEdit">Edit</button>
          <button class="action-btn danger" @click="$emit('delete')">Delete</button>
        </div>
      </div>
      <div v-if="!editing" class="comment-body">{{ comment.body }}</div>
      <div v-else class="edit-form">
        <textarea v-model="editBody" rows="3" @keydown="handleKeydown"></textarea>
        <div class="edit-actions">
          <button class="btn-cancel" @click="editing = false">Cancel</button>
          <button class="btn-save" @click="saveEdit">Save</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { Comment } from '@/types'
import { formatRelative } from '@/utils/formatters'
import Avatar from '@/components/common/Avatar.vue'

const props = defineProps<{ comment: Comment }>()
const emit = defineEmits<{
  update: [body: string]
  delete: []
}>()

const editing = ref(false)
const editBody = ref('')

function startEdit() {
  editBody.value = props.comment.body
  editing.value = true
}

function saveEdit() {
  emit('update', editBody.value)
  editing.value = false
}

function handleKeydown(e: KeyboardEvent) {
  if (e.key === 'Enter' && e.ctrlKey) {
    saveEdit()
  } else if (e.key === 'Escape') {
    editing.value = false
  }
}
</script>

<style scoped>
.comment-item {
  display: flex;
  gap: 10px;
}

.comment-content {
  flex: 1;
  min-width: 0;
}

.comment-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 4px;
}

.author-name {
  font-size: 13px;
  font-weight: 600;
}

.comment-time {
  font-size: 12px;
  color: var(--color-text-muted);
}

.comment-actions {
  margin-left: auto;
  display: flex;
  gap: 4px;
  opacity: 0;
  transition: opacity var(--transition);
}

.comment-item:hover .comment-actions {
  opacity: 1;
}

.action-btn {
  padding: 2px 8px;
  background: transparent;
  border: none;
  color: var(--color-text-muted);
  font-size: 12px;
  cursor: pointer;
  border-radius: var(--radius-sm);
}

.action-btn:hover {
  background: var(--color-surface-hover);
  color: var(--color-text);
}

.action-btn.danger:hover {
  color: var(--color-danger);
}

.comment-body {
  font-size: 13px;
  line-height: 1.6;
  color: var(--color-text-secondary);
  white-space: pre-wrap;
}

.edit-form textarea {
  width: 100%;
  padding: 8px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  resize: vertical;
  outline: none;
}

.edit-form textarea:focus {
  border-color: var(--color-primary);
}

.edit-actions {
  display: flex;
  gap: 8px;
  margin-top: 8px;
}

.btn-cancel {
  padding: 4px 10px;
  background: transparent;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  color: var(--color-text-secondary);
  font-size: 12px;
  cursor: pointer;
}

.btn-save {
  padding: 4px 10px;
  background: var(--color-primary);
  border: none;
  border-radius: var(--radius-sm);
  color: white;
  font-size: 12px;
  cursor: pointer;
}
</style>
