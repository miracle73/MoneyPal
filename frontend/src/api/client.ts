import axios from 'axios'

const baseURL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export const api = axios.create({ baseURL, timeout: 60000 })

export type ChatResponse = {
  agent: string
  reply: string
  profile?: Record<string, unknown> | null
  metrics?: Record<string, number> | null
  advice?: string | null
  plan?: { weeks: { week: number; focus: string; tasks: string[] }[] } | null
}

export function getUserId(): string {
  let id = localStorage.getItem('moneypal_user_id')
  if (!id) {
    id = 'u_' + Math.random().toString(36).slice(2, 10)
    localStorage.setItem('moneypal_user_id', id)
  }
  return id
}

export async function sendChat(message: string): Promise<ChatResponse> {
  const { data } = await api.post<ChatResponse>('/chat', {
    user_id: getUserId(),
    message,
  })
  return data
}

export async function fetchProfile() {
  const { data } = await api.get(`/profile/${getUserId()}`)
  return data
}

export async function fetchPlan() {
  const { data } = await api.get(`/action-plan/${getUserId()}`)
  return data
}
