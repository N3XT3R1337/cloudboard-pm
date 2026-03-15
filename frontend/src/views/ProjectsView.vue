<template>
  <div class="projects-view">
    <div class="projects-header">
      <h1>Projects</h1>
      <button class="btn-primary" @click="showCreate = true">New Project</button>
    </div>
    <div v-if="projectsStore.loading" class="loading-state">
      <LoadingSpinner />
    </div>
    <div v-else class="projects-list">
      <div
        v-for="project in projectsStore.sortedProjects"
        :key="project.id"
        class="project-row"
        @click="router.push(`/projects/${project.id}/board`)"
      >
        <div class="project-info">
          <span class="project-key">{{ project.key }}</span>
          <span class="project-name">{{ project.name }}</span>
        </div>
        <div class="project-details">
          <span class="board-type">{{ project.boardType }}</span>
          <Avatar v-if="project.lead" :user="project.lead" :size="24" />
          <span class="updated">{{ formatRelative(project.updatedAt) }}</span>
        </div>
      </div>
      <EmptyState
        v-if="projectsStore.sortedProjects.length === 0"
        title="No projects"
        description="Create your first project"
        action-text="New Project"
        @action="showCreate = true"
      />
    </div>
    <Modal v-if="showCreate" title="New Project" @close="showCreate = false">
      <form class="create-form" @submit.prevent="handleCreate">
        <div class="field">
          <label>Name</label>
          <input v-model="form.name" required />
        </div>
        <div class="field">
          <label>Key</label>
          <input v-model="form.key" maxlength="5" required />
        </div>
        <div class="field">
          <label>Description</label>
          <textarea v-model="form.description" rows="3"></textarea>
        </div>
        <div class="form-actions">
          <button type="button" class="btn-secondary" @click="showCreate = false">Cancel</button>
          <button type="submit" class="btn-primary">Create</button>
        </div>
      </form>
    </Modal>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useProjectsStore } from '@/stores/projects'
import { formatRelative } from '@/utils/formatters'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import EmptyState from '@/components/common/EmptyState.vue'
import Modal from '@/components/common/Modal.vue'
import Avatar from '@/components/common/Avatar.vue'

const router = useRouter()
const projectsStore = useProjectsStore()
const showCreate = ref(false)
const form = reactive({ name: '', key: '', description: '' })

onMounted(() => {
  projectsStore.fetchProjects()
})

async function handleCreate() {
  const project = await projectsStore.createProject(form)
  showCreate.value = false
  router.push(`/projects/${project.id}/board`)
}
</script>

<style scoped>
.projects-view {
  padding: 32px;
}

.projects-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.projects-header h1 {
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

.projects-list {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.project-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  background: var(--color-surface);
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: background var(--transition);
}

.project-row:hover {
  background: var(--color-surface-hover);
}

.project-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.project-key {
  font-size: 12px;
  font-weight: 600;
  color: var(--color-primary);
  background: rgba(99, 102, 241, 0.15);
  padding: 2px 8px;
  border-radius: var(--radius-sm);
}

.project-name {
  font-weight: 500;
}

.project-details {
  display: flex;
  align-items: center;
  gap: 16px;
}

.board-type {
  font-size: 12px;
  color: var(--color-text-muted);
  text-transform: uppercase;
}

.updated {
  font-size: 12px;
  color: var(--color-text-muted);
}

.loading-state {
  display: flex;
  justify-content: center;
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
.field textarea {
  padding: 8px 12px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 14px;
  outline: none;
}

.field input:focus,
.field textarea:focus {
  border-color: var(--color-primary);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
  margin-top: 8px;
}
</style>
