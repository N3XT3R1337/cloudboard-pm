<template>
  <div class="team-view">
    <div class="team-header">
      <h2>Teams</h2>
      <button class="btn-primary" @click="showCreate = true">New Team</button>
    </div>
    <div v-if="loading" class="loading-state">
      <LoadingSpinner />
    </div>
    <div v-else class="teams-list">
      <div v-for="team in teams" :key="team.id" class="team-card">
        <div class="team-info">
          <h3>{{ team.name }}</h3>
          <p>{{ team.description }}</p>
        </div>
        <div class="team-members">
          <div v-for="member in team.members" :key="member.id" class="member">
            <Avatar :user="member.user" :size="32" />
            <div class="member-info">
              <span class="member-name">{{ member.user.displayName }}</span>
              <span class="member-role">{{ member.role }}</span>
            </div>
          </div>
        </div>
        <div class="team-actions">
          <button class="btn-small" @click="handleDelete(team.id)">Delete</button>
        </div>
      </div>
      <EmptyState
        v-if="teams.length === 0"
        title="No teams"
        description="Create a team to collaborate"
        action-text="New Team"
        @action="showCreate = true"
      />
    </div>
    <Modal v-if="showCreate" title="New Team" @close="showCreate = false">
      <form class="team-form" @submit.prevent="handleCreate">
        <div class="field">
          <label>Name</label>
          <input v-model="form.name" required />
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
import type { Team } from '@/types'
import * as teamsApi from '@/api/teams'
import Avatar from '@/components/common/Avatar.vue'
import EmptyState from '@/components/common/EmptyState.vue'
import Modal from '@/components/common/Modal.vue'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'

const teams = ref<Team[]>([])
const loading = ref(false)
const showCreate = ref(false)
const form = reactive({ name: '', description: '' })

onMounted(async () => {
  loading.value = true
  try {
    teams.value = await teamsApi.getTeams()
  } finally {
    loading.value = false
  }
})

async function handleCreate() {
  const team = await teamsApi.createTeam(form)
  teams.value.push(team)
  showCreate.value = false
  form.name = ''
  form.description = ''
}

async function handleDelete(teamId: string) {
  await teamsApi.deleteTeam(teamId)
  teams.value = teams.value.filter((t) => t.id !== teamId)
}
</script>

<style scoped>
.team-view {
  padding: 32px;
}

.team-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.team-header h2 {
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

.btn-small {
  padding: 4px 10px;
  background: transparent;
  color: var(--color-text-muted);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  font-size: 12px;
}

.btn-small:hover {
  color: var(--color-danger);
  border-color: var(--color-danger);
}

.teams-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.team-card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 20px;
}

.team-info h3 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 4px;
}

.team-info p {
  font-size: 13px;
  color: var(--color-text-secondary);
  margin-bottom: 16px;
}

.team-members {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-bottom: 16px;
}

.member {
  display: flex;
  align-items: center;
  gap: 8px;
}

.member-info {
  display: flex;
  flex-direction: column;
}

.member-name {
  font-size: 13px;
  font-weight: 500;
}

.member-role {
  font-size: 11px;
  color: var(--color-text-muted);
}

.team-actions {
  display: flex;
  justify-content: flex-end;
}

.loading-state {
  display: flex;
  justify-content: center;
  padding: 80px 0;
}

.team-form {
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

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
}
</style>
