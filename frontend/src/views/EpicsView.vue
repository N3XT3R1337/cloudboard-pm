<template>
  <div class="epics-view">
    <div class="epics-header">
      <h2>Epics</h2>
      <button class="btn-primary" @click="showCreate = true">New Epic</button>
    </div>
    <div class="epics-tabs">
      <button
        :class="['tab', { active: view === 'list' }]"
        @click="view = 'list'"
      >List</button>
      <button
        :class="['tab', { active: view === 'timeline' }]"
        @click="view = 'timeline'"
      >Timeline</button>
    </div>
    <div v-if="epicsStore.loading" class="loading-state">
      <LoadingSpinner />
    </div>
    <EpicList
      v-else-if="view === 'list'"
      :epics="epicsStore.epics"
      @edit="editEpic"
      @delete="handleDelete"
    />
    <EpicTimeline
      v-else
      :epics="epicsStore.epics"
    />
    <Modal v-if="showCreate" title="New Epic" @close="showCreate = false">
      <form class="epic-form" @submit.prevent="handleCreate">
        <div class="field">
          <label>Name</label>
          <input v-model="form.name" required />
        </div>
        <div class="field">
          <label>Description</label>
          <textarea v-model="form.description" rows="3"></textarea>
        </div>
        <div class="field">
          <label>Color</label>
          <input v-model="form.color" type="color" />
        </div>
        <div class="field-row">
          <div class="field">
            <label>Start Date</label>
            <input v-model="form.startDate" type="date" />
          </div>
          <div class="field">
            <label>End Date</label>
            <input v-model="form.endDate" type="date" />
          </div>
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
import { ref, reactive, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useEpicsStore } from '@/stores/epics'
import type { Epic } from '@/types'
import EpicList from '@/components/epic/EpicList.vue'
import EpicTimeline from '@/components/epic/EpicTimeline.vue'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import Modal from '@/components/common/Modal.vue'

const route = useRoute()
const epicsStore = useEpicsStore()
const showCreate = ref(false)
const view = ref<'list' | 'timeline'>('list')

const projectId = computed(() => route.params.projectId as string)

const form = reactive({
  name: '',
  description: '',
  color: '#6366f1',
  startDate: '',
  endDate: ''
})

onMounted(() => {
  epicsStore.fetchEpics(projectId.value)
})

async function handleCreate() {
  await epicsStore.createEpic(projectId.value, {
    ...form,
    startDate: form.startDate || null,
    endDate: form.endDate || null
  })
  showCreate.value = false
  form.name = ''
  form.description = ''
}

function editEpic(_epic: Epic) {
  showCreate.value = true
}

async function handleDelete(epicId: string) {
  await epicsStore.deleteEpic(projectId.value, epicId)
}
</script>

<style scoped>
.epics-view {
  padding: 24px;
  height: 100%;
  overflow-y: auto;
}

.epics-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}

.epics-header h2 {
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

.btn-secondary {
  padding: 8px 16px;
  background: var(--color-surface);
  color: var(--color-text);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  font-size: 14px;
}

.epics-tabs {
  display: flex;
  gap: 4px;
  margin-bottom: 20px;
}

.tab {
  padding: 6px 14px;
  background: transparent;
  color: var(--color-text-secondary);
  border: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 500;
}

.tab.active {
  background: var(--color-surface);
  color: var(--color-text);
}

.tab:hover {
  color: var(--color-text);
}

.loading-state {
  display: flex;
  justify-content: center;
  padding: 80px 0;
}

.epic-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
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

.field input[type="color"] {
  padding: 4px;
  height: 36px;
}

.field-row {
  display: flex;
  gap: 12px;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
  margin-top: 8px;
}
</style>
