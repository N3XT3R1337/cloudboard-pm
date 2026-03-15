import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { Issue, IssueFilter, IssueStatus } from '@/types'
import * as issuesApi from '@/api/issues'

export const useIssuesStore = defineStore('issues', () => {
  const issues = ref<Issue[]>([])
  const currentIssue = ref<Issue | null>(null)
  const loading = ref(false)
  const total = ref(0)
  const page = ref(1)
  const pageSize = ref(50)
  const filter = ref<IssueFilter>({})

  const filteredIssues = computed(() => {
    let result = [...issues.value]
    const f = filter.value
    if (f.status?.length) result = result.filter((i) => f.status!.includes(i.status))
    if (f.priority?.length) result = result.filter((i) => f.priority!.includes(i.priority))
    if (f.type?.length) result = result.filter((i) => f.type!.includes(i.type))
    if (f.assigneeId?.length) result = result.filter((i) => i.assigneeId && f.assigneeId!.includes(i.assigneeId))
    if (f.labelId?.length) result = result.filter((i) => i.labels.some((l) => f.labelId!.includes(l.id)))
    if (f.sprintId) result = result.filter((i) => i.sprintId === f.sprintId)
    if (f.epicId) result = result.filter((i) => i.epicId === f.epicId)
    if (f.search) {
      const s = f.search.toLowerCase()
      result = result.filter((i) => i.title.toLowerCase().includes(s) || i.key.toLowerCase().includes(s))
    }
    return result
  })

  const issuesByStatus = computed(() => {
    const map: Record<string, Issue[]> = {}
    for (const issue of filteredIssues.value) {
      if (!map[issue.status]) map[issue.status] = []
      map[issue.status].push(issue)
    }
    return map
  })

  async function fetchIssues(projectId: string) {
    loading.value = true
    try {
      const res = await issuesApi.getIssues(projectId, filter.value, page.value, pageSize.value)
      issues.value = res.items
      total.value = res.total
    } finally {
      loading.value = false
    }
  }

  async function fetchIssue(projectId: string, issueId: string) {
    loading.value = true
    try {
      currentIssue.value = await issuesApi.getIssue(projectId, issueId)
    } finally {
      loading.value = false
    }
  }

  async function createIssue(projectId: string, data: Partial<Issue>) {
    const issue = await issuesApi.createIssue(projectId, data)
    issues.value.push(issue)
    return issue
  }

  async function updateIssue(projectId: string, issueId: string, data: Partial<Issue>) {
    const issue = await issuesApi.updateIssue(projectId, issueId, data)
    const idx = issues.value.findIndex((i) => i.id === issueId)
    if (idx !== -1) issues.value[idx] = issue
    if (currentIssue.value?.id === issueId) currentIssue.value = issue
    return issue
  }

  async function deleteIssue(projectId: string, issueId: string) {
    await issuesApi.deleteIssue(projectId, issueId)
    issues.value = issues.value.filter((i) => i.id !== issueId)
    if (currentIssue.value?.id === issueId) currentIssue.value = null
  }

  async function moveIssue(projectId: string, issueId: string, data: { status?: IssueStatus; sprintId?: string | null; position?: number }) {
    const issue = await issuesApi.moveIssue(projectId, issueId, data)
    const idx = issues.value.findIndex((i) => i.id === issueId)
    if (idx !== -1) issues.value[idx] = issue
    return issue
  }

  function setFilter(newFilter: IssueFilter) {
    filter.value = newFilter
  }

  function clearFilter() {
    filter.value = {}
  }

  return {
    issues, currentIssue, loading, total, page, pageSize, filter,
    filteredIssues, issuesByStatus,
    fetchIssues, fetchIssue, createIssue, updateIssue, deleteIssue, moveIssue,
    setFilter, clearFilter
  }
})
