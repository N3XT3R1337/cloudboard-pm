import apiClient from './client'
import type { AuthResponse, LoginPayload, RegisterPayload, User } from '@/types'

export function login(payload: LoginPayload): Promise<AuthResponse> {
  return apiClient.post('/auth/login', payload).then((r) => r.data)
}

export function register(payload: RegisterPayload): Promise<AuthResponse> {
  return apiClient.post('/auth/register', payload).then((r) => r.data)
}

export function getMe(): Promise<User> {
  return apiClient.get('/auth/me').then((r) => r.data)
}

export function updateProfile(data: Partial<User>): Promise<User> {
  return apiClient.put('/auth/me', data).then((r) => r.data)
}
