interface ApiOptions {
  method?: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE'
  body?: unknown
  headers?: HeadersInit
  query?: Record<string, string | number | boolean | undefined>
}

type ApiFetcher = <T>(path: string, options: Record<string, unknown>) => Promise<T>

export function useApi() {
  const config = useRuntimeConfig()
  const auth = useAuthStore()

  async function apiFetch<T = unknown>(path: string, options: ApiOptions = {}): Promise<T> {
    const headers = new Headers(options.headers)
    if (auth.token)
      headers.set('Authorization', `Bearer ${auth.token}`)
    const fetcher = $fetch as unknown as ApiFetcher
    return await fetcher<T>(path, {
      baseURL: config.public.apiBase,
      ...options,
      headers,
    })
  }

  return { apiFetch }
}

export function apiErrorMessage(error: unknown): string {
  const candidate = error as { data?: { detail?: string }, message?: string }
  return candidate?.data?.detail || candidate?.message || 'No hemos podido completar la acción.'
}
