<template>
  <div class="sprint-view">
    <div class="sprint-header-area">
      <h2>Sprints</h2>
      <button class="btn-primary" @click="handleCreateSprint">New Sprint</button>
    </div>
    <div v-if="sprintsStore.loading" class="loading-state">
      <LoadingSpinner />
    </div>
    <div v-else class="sprints-list">
      <div v-if="sprintsStore.activeSprint" class="sprint-card active">
        <SprintHeader :sprint="sprintsStore.activeSprint" :project-id="projectId" />
        <SprintProgress :sprint="sprintsStore.activeSprint" :issues="getSprintIssues(sprintsStore.activeSprint.id)" />
        <SprintGoal :sprint="sprintsStore.activeSprint" />
        <SprintBoard
          :issues="getSprintIssues(sprintsStore.activeSprint.id)"
          :project-id="projectId"
          @open-issue="openIssue"
        />
      </div>
      <div v-for="sprint in sprintsStore.futureSprints" :key="sprint.id" class="sprint-card">
        <SprintHeader :sprint="sprint" :project-id="projectId" />
        <SprintGoal :sprint="sprint" />
        <IssueList
          :issues="getSprintIssues(sprint.id)"
          @open-issue="openIssue"
        />
      </div>
      <div v-for="sprint in sprintsStore.completedSprints" :key="sprint.id" class="sprint-card completed">
        <SprintHeader :sprint="sprint" :project-id="projectId" />
        <SprintProgress :sprint="sprint" :issues="getSprintIssues(sprint.id)" />
      </div>
      <EmptyState
        v-if="sprintsStore.sprints.length === 0"
        title="No sprints"
        description="Create a sprint to start planning"
        action-text="Create Sprint"
        @action="handleCreateSprint"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useSprintsStore } from '@/stores/sprints'
import { useIssuesStore } from '@/stores/issues'
import type { Issue } from '@/types'
import SprintHeader from '@/components/sprint/SprintHeader.vue'
import SprintProgress from '@/components/sprint/SprintProgress.vue'
import SprintGoal from '@/components/sprint/SprintGoal.vue'
import SprintBoard from '@/components/board/SprintBoard.vue'
import IssueList from '@/components/issue/IssueList.vue'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import EmptyState from '@/components/common/EmptyState.vue'

const route = useRoute()
const router = useRouter()
const sprintsStore = useSprintsStore()
const issuesStore = useIssuesStore()

const projectId = computed(() => route.params.projectId as string)

function getSprintIssues(sprintId: string): Issue[] {
  return issuesStore.issues.filter((i) => i.sprintId === sprintId)
}

onMounted(async () => {
  await Promise.all([
    sprintsStore.fetchSprints(projectId.value),
    issuesStore.fetchIssues(projectId.value)
  ])
})

function openIssue(issue: Issue) {
  router.push(`/projects/${projectId.value}/issues/${issue.id}`)
}

async function handleCreateSprint() {
  await sprintsStore.createSprint(projectId.value, {
    name: `Sprint ${sprintsStore.sprints.length + 1}`
  })
}
</script>

<style scoped>
.sprint-view {
  padding: 24px;
  overflow-y: auto;
  height: 100%;
}

.sprint-header-area {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.sprint-header-area h2 {
  font-size: 20px;
  font-weight: 700;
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

.sprints-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.sprint-card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 20px;
}

.sprint-card.active {
  border-color: var(--color-primary);
}

.sprint-card.completed {
  opacity: 0.7;
}

.loading-state {
  display: flex;
  justify-content: center;
  padding: 80px 0;
}
</style>
