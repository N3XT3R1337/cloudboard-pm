<template>
  <div class="dashboard">
    <div class="dashboard-header">
      <h1>Dashboard</h1>
      <button class="btn-primary" @click="showCreateProject = true">New Project</button>
    </div>
    <div v-if="projectsStore.loading" class="loading-state">
      <LoadingSpinner />
    </div>
    <div v-else-if="projectsStore.sortedProjects.length === 0" class="empty">
      <EmptyState
        title="No projects yet"
        description="Create your first project to get started"
        action-text="Create Project"
        @action="showCreateProject = true"
      />
    </div>
    <div v-else class="project-grid">
      <div
        v-for="project in projectsStore.sortedProjects"
        :key="project.id"
        class="project-card"
        @click="router.push(`/projects/${project.id}/board`)"
      >
        <div class="project-card-header">
          <span class="project-key">{{ project.key }}</span>
          <span class="project-type">{{ project.boardType }}</span>
        </div>
        <h3>{{ project.name }}</h3>
        <p class="project-desc">{{ project.description || 'No description' }}</p>
        <div class="project-meta">
          <span>Updated {{ formatRelative(project.updatedAt) }}</span>
        </div>
      </div>
    </div>
    <Modal v-if="showCreateProject" title="Create Project" @close="showCreateProject = false">
      <form class="create-form" @submit.prevent="handleCreateProject">
        <div class="field">
          <label>Name</label>
          <input v-model="newProject.name" type="text" required />
        </div>
        <div class="field">
          <label>Key</label>
          <input v-model="newProject.key" type="text" maxlength="5" required />
        </div>
        <div class="field">
          <label>Description</label>
          <textarea v-model="newProject.description" rows="3"></textarea>
        </div>
        <div class="field">
          <label>Board Type</label>
          <select v-model="newProject.boardType">
            <option value="kanban">Kanban</option>
            <option value="scrum">Scrum</option>
          </select>
        </div>
        <div class="form-actions">
          <button type="button" class="btn-secondary" @click="showCreateProject = false">Cancel</button>
          <button type="submit" class="btn-primary">Create</button>
        </div>
      </form>
    </Modal>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useProjectsStore } from '@/stores/projects'
import { formatRelative } from '@/utils/formatters'
import { BoardType } from '@/types'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import EmptyState from '@/components/common/EmptyState.vue'
import Modal from '@/components/common/Modal.vue'

const router = useRouter()
const projectsStore = useProjectsStore()
const showCreateProject = ref(false)

const newProject = reactive({
  name: '',
  key: '',
  description: '',
  boardType: BoardType.KANBAN as BoardType
})

onMounted(() => {
  projectsStore.fetchProjects()
})

async function handleCreateProject() {
  const project = await projectsStore.createProject(newProject)
  showCreateProject.value = false
  router.push(`/projects/${project.id}/board`)
}
</script>

<style scoped>
.dashboard {
  padding: 32px;
}

.dashboard-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 32px;
}

.dashboard-header h1 {
  font-size: 24px;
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
  transition: background var(--transition);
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
  font-weight: 500;
}

.btn-secondary:hover {
  background: var(--color-surface-hover);
}

.project-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 16px;
}

.project-card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 20px;
  cursor: pointer;
  transition: border-color var(--transition), background var(--transition);
}

.project-card:hover {
  border-color: var(--color-primary);
  background: var(--color-surface-elevated);
}

.project-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.project-key {
  font-size: 12px;
  font-weight: 600;
  color: var(--color-primary);
  background: rgba(99, 102, 241, 0.15);
  padding: 2px 8px;
  border-radius: var(--radius-sm);
}

.project-type {
  font-size: 11px;
  color: var(--color-text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.project-card h3 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 8px;
}

.project-desc {
  font-size: 13px;
  color: var(--color-text-secondary);
  margin-bottom: 16px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.project-meta {
  font-size: 12px;
  color: var(--color-text-muted);
}

.loading-state {
  display: flex;
  justify-content: center;
  padding: 80px 0;
}

.empty {
  padding: 80px 0;
}

.create-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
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

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
  margin-top: 8px;
}
</style>
