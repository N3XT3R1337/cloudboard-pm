import apiClient from './client'
import type { Team, TeamMember, User } from '@/types'

export function getTeams(): Promise<Team[]> {
  return apiClient.get('/teams').then((r) => r.data)
}

export function getTeam(teamId: string): Promise<Team> {
  return apiClient.get(`/teams/${teamId}`).then((r) => r.data)
}

export function createTeam(data: Partial<Team>): Promise<Team> {
  return apiClient.post('/teams', data).then((r) => r.data)
}

export function updateTeam(teamId: string, data: Partial<Team>): Promise<Team> {
  return apiClient.put(`/teams/${teamId}`, data).then((r) => r.data)
}

export function deleteTeam(teamId: string): Promise<void> {
  return apiClient.delete(`/teams/${teamId}`).then(() => undefined)
}

export function addTeamMember(teamId: string, userId: string, role: string): Promise<TeamMember> {
  return apiClient.post(`/teams/${teamId}/members`, { userId, role }).then((r) => r.data)
}

export function removeTeamMember(teamId: string, memberId: string): Promise<void> {
  return apiClient.delete(`/teams/${teamId}/members/${memberId}`).then(() => undefined)
}

export function getUsers(): Promise<User[]> {
  return apiClient.get('/users').then((r) => r.data)
}
