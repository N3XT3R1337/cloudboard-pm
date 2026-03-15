<template>
  <div class="backlog-view">
    <BacklogToolbar
      @create-issue="showCreateIssue = true"
      @create-sprint="handleCreateSprint"
    />
    <FilterBar
      :filter="issuesStore.filter"
      :project-id="projectId"
      @update:filter="issuesStore.setFilter($event)"
    />
    <div class="backlog-content">
      <SprintSection
        v-if="sprintsStore.activeSprint"
        :sprint="sprintsStore.activeSprint"
        :issues="getSprintIssues(sprintsStore.activeSprint.id)"
        :project-id="projectId"
        label="Active Sprint"
        @open-issue="openIssue"
        @move-issue="handleMoveToSprint"
      />
      <SprintSection
        v-for="sprint in sprintsStore.futureSprints"
        :key="sprint.id"
        :sprint="sprint"
        :issues="getSprintIssues(sprint.id)"
        :project-id="projectId"
        label="Future Sprint"
        @open-issue="openIssue"
        @move-issue="handleMoveToSprint"
      />
      <div class="backlog-section">
        <div class="section-header">
          <h3>Backlog</h3>
          <span class="count">{{ backlogIssues.length }} issues</span>
        </div>
        <BacklogList
          :issues="backlogIssues"
          :project-id="projectId"
          @open-issue="openIssue"
          @move-issue="handleMoveToSprint"
        />
      </div>
    </div>
    <Modal v-if="showCreateIssue" title="Create Issue" @close="showCreateIssue = false">
      <IssueForm :project-id="projectId" @submit="handleCreateIssue" @cancel="showCreateIssue = false" />
    </Modal>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useIssuesStore } from '@/stores/issues'
import { useSprintsStore } from '@/stores/sprints'
import type { Issue } from '@/types'
import BacklogToolbar from '@/components/backlog/BacklogToolbar.vue'
import BacklogList from '@/components/backlog/BacklogList.vue'
import SprintSection from '@/components/backlog/SprintSection.vue'
import FilterBar from '@/components/common/FilterBar.vue'
import Modal from '@/components/common/Modal.vue'
import IssueForm from '@/components/issue/IssueForm.vue'

const route = useRoute()
const router = useRouter()
const issuesStore = useIssuesStore()
const sprintsStore = useSprintsStore()
const showCreateIssue = ref(false)

const projectId = computed(() => route.params.projectId as string)

const backlogIssues = computed(() =>
  issuesStore.filteredIssues.filter((i) => !i.sprintId)
)

function getSprintIssues(sprintId: string) {
  return issuesStore.filteredIssues.filter((i) => i.sprintId === sprintId)
}

onMounted(async () => {
  await Promise.all([
    issuesStore.fetchIssues(projectId.value),
    sprintsStore.fetchSprints(projectId.value)
  ])
})

function openIssue(issue: Issue) {
  router.push(`/projects/${projectId.value}/issues/${issue.id}`)
}

async function handleMoveToSprint(issueId: string, sprintId: string | null) {
  await issuesStore.moveIssue(projectId.value, issueId, { sprintId })
}

async function handleCreateSprint() {
  await sprintsStore.createSprint(projectId.value, {
    name: `Sprint ${sprintsStore.sprints.length + 1}`
  })
}

async function handleCreateIssue(data: Partial<Issue>) {
  await issuesStore.createIssue(projectId.value, data)
  showCreateIssue.value = false
}
</script>

<style scoped>
.backlog-view {
  display: flex;
  flex-direction: column;
  height: 100%;
  overflow: hidden;
}

.backlog-content {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.backlog-section {
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  border-bottom: 1px solid var(--color-border);
}

.section-header h3 {
  font-size: 14px;
  font-weight: 600;
}

.count {
  font-size: 12px;
  color: var(--color-text-muted);
}
</style>
