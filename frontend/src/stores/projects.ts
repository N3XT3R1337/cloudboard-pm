import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { Project } from '@/types'
import * as projectsApi from '@/api/projects'

export const useProjectsStore = defineStore('projects', () => {
  const projects = ref<Project[]>([])
  const currentProject = ref<Project | null>(null)
  const loading = ref(false)

  const sortedProjects = computed(() =>
    [...projects.value].sort((a, b) => new Date(b.updatedAt).getTime() - new Date(a.updatedAt).getTime())
  )

  async function fetchProjects() {
    loading.value = true
    try {
      projects.value = await projectsApi.getProjects()
    } finally {
      loading.value = false
    }
  }

  async function fetchProject(id: string) {
    loading.value = true
    try {
      currentProject.value = await projectsApi.getProject(id)
    } finally {
      loading.value = false
    }
  }

  async function createProject(data: Partial<Project>) {
    const project = await projectsApi.createProject(data)
    projects.value.push(project)
    return project
  }

  async function updateProject(id: string, data: Partial<Project>) {
    const project = await projectsApi.updateProject(id, data)
    const idx = projects.value.findIndex((p) => p.id === id)
    if (idx !== -1) projects.value[idx] = project
    if (currentProject.value?.id === id) currentProject.value = project
    return project
  }

  async function deleteProject(id: string) {
    await projectsApi.deleteProject(id)
    projects.value = projects.value.filter((p) => p.id !== id)
    if (currentProject.value?.id === id) currentProject.value = null
  }

  return { projects, currentProject, loading, sortedProjects, fetchProjects, fetchProject, createProject, updateProject, deleteProject }
})
