<template>
  <div class="filter-bar">
    <div class="filters-left">
      <input
        v-model="searchText"
        class="search-input"
        type="text"
        placeholder="Search issues..."
        @input="handleSearch"
      />
      <select v-model="selectedStatus" class="filter-select" @change="applyFilters">
        <option value="">All Status</option>
        <option value="backlog">Backlog</option>
        <option value="todo">To Do</option>
        <option value="in_progress">In Progress</option>
        <option value="in_review">In Review</option>
        <option value="done">Done</option>
      </select>
      <select v-model="selectedPriority" class="filter-select" @change="applyFilters">
        <option value="">All Priority</option>
        <option value="critical">Critical</option>
        <option value="high">High</option>
        <option value="medium">Medium</option>
        <option value="low">Low</option>
      </select>
      <select v-model="selectedType" class="filter-select" @change="applyFilters">
        <option value="">All Types</option>
        <option value="story">Story</option>
        <option value="bug">Bug</option>
        <option value="task">Task</option>
      </select>
    </div>
    <div class="filters-right">
      <button v-if="hasActiveFilters" class="btn-clear" @click="clearFilters">Clear</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import type { IssueFilter, IssueStatus, IssuePriority, IssueType } from '@/types'
import { useDebounceFn } from '@/composables/useDebounce'

const props = defineProps<{
  filter: IssueFilter
  projectId: string
}>()

const emit = defineEmits<{
  'update:filter': [filter: IssueFilter]
}>()

const searchText = ref(props.filter.search || '')
const selectedStatus = ref('')
const selectedPriority = ref('')
const selectedType = ref('')

const { debounced: debouncedSearch } = useDebounceFn(() => {
  applyFilters()
}, 300)

function handleSearch() {
  debouncedSearch()
}

const hasActiveFilters = computed(() =>
  searchText.value || selectedStatus.value || selectedPriority.value || selectedType.value
)

function applyFilters() {
  const filter: IssueFilter = {}
  if (searchText.value) filter.search = searchText.value
  if (selectedStatus.value) filter.status = [selectedStatus.value as IssueStatus]
  if (selectedPriority.value) filter.priority = [selectedPriority.value as IssuePriority]
  if (selectedType.value) filter.type = [selectedType.value as IssueType]
  emit('update:filter', filter)
}

function clearFilters() {
  searchText.value = ''
  selectedStatus.value = ''
  selectedPriority.value = ''
  selectedType.value = ''
  emit('update:filter', {})
}

watch(() => props.filter, (f) => {
  searchText.value = f.search || ''
}, { deep: true })
</script>

<style scoped>
.filter-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 16px;
  border-bottom: 1px solid var(--color-border);
  gap: 8px;
}

.filters-left {
  display: flex;
  align-items: center;
  gap: 8px;
  flex: 1;
}

.search-input {
  padding: 6px 10px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  outline: none;
  width: 200px;
}

.search-input:focus {
  border-color: var(--color-primary);
}

.filter-select {
  padding: 6px 10px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  outline: none;
}

.btn-clear {
  padding: 4px 10px;
  background: transparent;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  color: var(--color-text-muted);
  font-size: 12px;
  cursor: pointer;
}

.btn-clear:hover {
  color: var(--color-text);
  border-color: var(--color-text-muted);
}
</style>
