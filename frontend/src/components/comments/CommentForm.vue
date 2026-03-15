<template>
  <form class="comment-form" @submit.prevent="handleSubmit">
    <MentionInput v-model="body" placeholder="Write a comment..." />
    <button type="submit" class="btn-submit" :disabled="!body.trim()">Comment</button>
  </form>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import MentionInput from '@/components/common/MentionInput.vue'

defineProps<{
  projectId: string
  issueId: string
}>()

const emit = defineEmits<{ submit: [body: string] }>()

const body = ref('')

function handleSubmit() {
  if (!body.value.trim()) return
  emit('submit', body.value)
  body.value = ''
}
</script>

<style scoped>
.comment-form {
  display: flex;
  gap: 8px;
  align-items: flex-end;
}

.btn-submit {
  padding: 8px 14px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 600;
  flex-shrink: 0;
}

.btn-submit:hover:not(:disabled) {
  background: var(--color-primary-dark);
}

.btn-submit:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
