<template>
  <div class="issue-detail">
    <div class="detail-header">
      <button class="back-btn" @click="$emit('back')">&#8592; Back</button>
      <div class="header-actions">
        <IssueTypeBadge :type="issue.type" />
        <span class="issue-key">{{ issue.key }}</span>
      </div>
    </div>
    <div class="detail-body">
      <div class="detail-main">
        <InlineEdit
          :value="issue.title"
          mode="text"
          class="issue-title-edit"
          @save="(val) => $emit('update', { title: val })"
        />
        <div class="description-section">
          <h4>Description</h4>
          <InlineEdit
            :value="issue.description || ''"
            mode="textarea"
            placeholder="Add a description..."
            @save="(val) => $emit('update', { description: val })"
          />
        </div>
        <SubtaskList :subtasks="issue.subtasks" :project-id="projectId" />
        <IssueLinks :links="issue.links" />
        <ActivityFeed :issue-id="issue.id" :project-id="projectId" />
        <CommentList :issue-id="issue.id" :project-id="projectId" />
      </div>
      <div class="detail-sidebar">
        <div class="sidebar-field">
          <label>Status</label>
          <StatusSelect :value="issue.status" @update="(val) => $emit('update', { status: val })" />
        </div>
        <div class="sidebar-field">
          <label>Priority</label>
          <PrioritySelect :value="issue.priority" @update="(val) => $emit('update', { priority: val })" />
        </div>
        <div class="sidebar-field">
          <label>Assignee</label>
          <UserSelect :value="issue.assigneeId" @update="(val) => $emit('update', { assigneeId: val })" />
        </div>
        <div class="sidebar-field">
          <label>Story Points</label>
          <StoryPointSelect :value="issue.storyPoints" @update="(val) => $emit('update', { storyPoints: val })" />
        </div>
        <div class="sidebar-field">
          <label>Labels</label>
          <LabelPicker :selected="issue.labels" :project-id="projectId" />
        </div>
        <div class="sidebar-field">
          <label>Due Date</label>
          <DatePicker :value="issue.dueDate" @update="(val) => $emit('update', { dueDate: val })" />
        </div>
        <div class="sidebar-field">
          <label>Reporter</label>
          <div class="reporter-info">
            <Avatar v-if="issue.reporter" :user="issue.reporter" :size="22" />
            <span>{{ issue.reporter?.displayName }}</span>
          </div>
        </div>
        <div class="sidebar-field">
          <label>Created</label>
          <span class="meta-text">{{ formatDateTime(issue.createdAt) }}</span>
        </div>
        <div class="sidebar-field">
          <label>Updated</label>
          <span class="meta-text">{{ formatRelative(issue.updatedAt) }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Issue } from '@/types'
import { formatDateTime, formatRelative } from '@/utils/formatters'
import InlineEdit from '@/components/common/InlineEdit.vue'
import IssueTypeBadge from './IssueTypeBadge.vue'
import SubtaskList from './SubtaskList.vue'
import IssueLinks from './IssueLinks.vue'
import ActivityFeed from './ActivityFeed.vue'
import CommentList from '@/components/comments/CommentList.vue'
import StatusSelect from '@/components/common/StatusSelect.vue'
import PrioritySelect from '@/components/common/PrioritySelect.vue'
import UserSelect from '@/components/common/UserSelect.vue'
import StoryPointSelect from '@/components/common/StoryPointSelect.vue'
import LabelPicker from '@/components/common/LabelPicker.vue'
import DatePicker from '@/components/common/DatePicker.vue'
import Avatar from '@/components/common/Avatar.vue'

defineProps<{
  issue: Issue
  projectId: string
}>()

defineEmits<{
  update: [data: Partial<Issue>]
  back: []
}>()
</script>

<style scoped>
.issue-detail {
  padding: 24px;
  max-width: 1200px;
}

.detail-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.back-btn {
  padding: 4px 10px;
  background: transparent;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text-secondary);
  font-size: 13px;
  cursor: pointer;
}

.back-btn:hover {
  background: var(--color-surface-hover);
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

.issue-key {
  font-size: 14px;
  color: var(--color-text-muted);
  font-weight: 500;
}

.detail-body {
  display: flex;
  gap: 32px;
}

.detail-main {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.issue-title-edit {
  font-size: 22px;
  font-weight: 700;
}

.description-section h4 {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text-secondary);
  margin-bottom: 8px;
}

.detail-sidebar {
  width: 280px;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.sidebar-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.sidebar-field label {
  font-size: 12px;
  font-weight: 600;
  color: var(--color-text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.reporter-info {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
}

.meta-text {
  font-size: 13px;
  color: var(--color-text-secondary);
}
</style>
