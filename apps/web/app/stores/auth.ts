import { defineStore } from 'pinia'
import type { User } from '~/types/platform'

export const useAuthStore = defineStore('auth', () => {
  const token = ref('')
  const user = ref<User | null>(null)
  const initialized = ref(false)

  const isAuthenticated = computed(() => Boolean(token.value && user.value))
  const isOrganizer = computed(() => user.value?.role === 'ORGANIZER' || user.value?.role === 'ADMIN')

  function persistSession() {
    if (import.meta.client)
      localStorage.setItem('iop-session', JSON.stringify({ token: token.value, user: user.value }))
  }

  async function login(email: string, password: string) {
    const config = useRuntimeConfig()
    const response = await $fetch<{ access_token: string, user: User }>('/auth/login', {
      baseURL: config.public.apiBase,
      method: 'POST',
      body: { email, password },
    })
    token.value = response.access_token
    user.value = response.user
    persistSession()
  }

  async function register(payload: {
    callsign: string
    first_name: string
    last_name: string
    email: string
    phone: string
    password: string
    privacy_accepted: true
    marketing_consent: boolean
    first_game: boolean | null
  }) {
    const config = useRuntimeConfig()
    const response = await $fetch<{ access_token: string, user: User }>('/auth/register', {
      baseURL: config.public.apiBase,
      method: 'POST',
      body: payload,
    })
    token.value = response.access_token
    user.value = response.user
    persistSession()
  }

  function setUser(nextUser: User) {
    user.value = nextUser
    persistSession()
  }

  async function restore() {
    if (initialized.value || !import.meta.client)
      return
    initialized.value = true
    const saved = localStorage.getItem('iop-session')
    if (!saved)
      return
    try {
      const parsed = JSON.parse(saved) as { token: string, user: User }
      token.value = parsed.token
      user.value = parsed.user
      const config = useRuntimeConfig()
      user.value = await $fetch<User>('/auth/me', {
        baseURL: config.public.apiBase,
        headers: { Authorization: `Bearer ${token.value}` },
      })
      persistSession()
    }
    catch {
      logout()
    }
  }

  function logout() {
    token.value = ''
    user.value = null
    if (import.meta.client)
      localStorage.removeItem('iop-session')
  }

  return { token, user, initialized, isAuthenticated, isOrganizer, login, register, setUser, restore, logout }
})
