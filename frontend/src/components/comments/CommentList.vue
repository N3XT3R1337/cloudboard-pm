<template>
  <div class="comment-list">
    <h4>Comments</h4>
    <CommentForm :project-id="projectId" :issue-id="issueId" @submit="handleAddComment" />
    <div class="comments">
      <CommentItem
        v-for="comment in comments"
        :key="comment.id"
        :comment="comment"
        @update="(body) => handleUpdateComment(comment.id, body)"
        @delete="handleDeleteComment(comment.id)"
      />
      <div v-if="comments.length === 0" class="no-comments">No comments yet</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import type { Comment } from '@/types'
import * as commentsApi from '@/api/comments'
import CommentItem from './CommentItem.vue'
import CommentForm from './CommentForm.vue'

const props = defineProps<{
  issueId: string
  projectId: string
}>()

const comments = ref<Comment[]>([])

onMounted(async () => {
  try {
    comments.value = await commentsApi.getComments(props.projectId, props.issueId)
  } catch {
    comments.value = []
  }
})

async function handleAddComment(body: string) {
  const comment = await commentsApi.createComment(props.projectId, props.issueId, { body })
  comments.value.unshift(comment)
}

async function handleUpdateComment(commentId: string, body: string) {
  const updated = await commentsApi.updateComment(props.projectId, props.issueId, commentId, { body })
  const idx = comments.value.findIndex((c) => c.id === commentId)
  if (idx !== -1) comments.value[idx] = updated
}

async function handleDeleteComment(commentId: string) {
  await commentsApi.deleteComment(props.projectId, props.issueId, commentId)
  comments.value = comments.value.filter((c) => c.id !== commentId)
}
</script>

<style scoped>
.comment-list h4 {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text-secondary);
  margin-bottom: 12px;
}

.comments {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: 16px;
}

.no-comments {
  font-size: 13px;
  color: var(--color-text-muted);
}
</style>
