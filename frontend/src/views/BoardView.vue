<template>
  <div class="board-view">
    <BoardHeader
      :project="projectsStore.currentProject"
      :board="boardsStore.currentBoard"
      @create-issue="showCreateIssue = true"
    />
    <FilterBar
      :filter="issuesStore.filter"
      :project-id="projectId"
      @update:filter="issuesStore.setFilter($event)"
    />
    <KanbanBoard
      v-if="boardsStore.currentBoard"
      :board="boardsStore.currentBoard"
      :issues="issuesStore.filteredIssues"
      @move-issue="handleMoveIssue"
      @open-issue="openIssue"
    />
    <div v-else class="empty-board">
      <EmptyState title="No board configured" description="Set up a board for this project" />
    </div>
    <Modal v-if="showCreateIssue" title="Create Issue" @close="showCreateIssue = false">
      <IssueForm :project-id="projectId" @submit="handleCreateIssue" @cancel="showCreateIssue = false" />
    </Modal>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useProjectsStore } from '@/stores/projects'
import { useBoardsStore } from '@/stores/boards'
import { useIssuesStore } from '@/stores/issues'
import type { Issue, IssueStatus } from '@/types'
import BoardHeader from '@/components/board/BoardHeader.vue'
import KanbanBoard from '@/components/board/KanbanBoard.vue'
import FilterBar from '@/components/common/FilterBar.vue'
import EmptyState from '@/components/common/EmptyState.vue'
import Modal from '@/components/common/Modal.vue'
import IssueForm from '@/components/issue/IssueForm.vue'

const route = useRoute()
const router = useRouter()
const projectsStore = useProjectsStore()
const boardsStore = useBoardsStore()
const issuesStore = useIssuesStore()

const showCreateIssue = ref(false)
const projectId = computed(() => route.params.projectId as string)

async function loadData() {
  const pid = projectId.value
  if (!pid) return
  await boardsStore.fetchBoards(pid)
  const boardId = (route.params.boardId as string) || boardsStore.boards[0]?.id
  if (boardId) {
    await boardsStore.fetchBoard(pid, boardId)
  }
  await issuesStore.fetchIssues(pid)
}

onMounted(loadData)
watch(projectId, loadData)

async function handleMoveIssue(issueId: string, status: IssueStatus, position: number) {
  await issuesStore.moveIssue(projectId.value, issueId, { status, position })
}

function openIssue(issue: Issue) {
  router.push(`/projects/${projectId.value}/issues/${issue.id}`)
}

async function handleCreateIssue(data: Partial<Issue>) {
  await issuesStore.createIssue(projectId.value, data)
  showCreateIssue.value = false
}
</script>

<style scoped>
.board-view {
  display: flex;
  flex-direction: column;
  height: 100%;
  overflow: hidden;
}

.empty-board {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
