import { mountSuspended, mockNuxtImport } from '@nuxt/test-utils/runtime'
import { describe, expect, it, vi } from 'vitest'

import HomePage from '../../app/pages/index.vue'
import type { Match } from '../../app/types/platform'

const match = {
  id: 2,
  title: 'Partida Terradillos — 30 agosto',
  slug: 'partida-terradillos-30-agosto-2026',
  type: 'STANDARD',
  date: '2026-08-30',
  start_time: '09:00',
  expected_end_time: '14:00',
  price: 10,
  registered: 47,
  capacity: 60,
  field: { name: 'Terradillos 2.0' },
  modes: [
    { id: 1, order: 1, name: 'Mata Mata', description: 'Calentamiento', rules: 'Calentar y equilibrar equipos.' },
    { id: 2, order: 2, name: 'Baja Confirmada', description: 'Modo principal', rules: 'Recupera identificadores.' },
    { id: 3, order: 3, name: 'Demolición', description: 'Modo principal', rules: 'Protege el objetivo.' },
  ],
} as Match

mockNuxtImport('useApi', () => () => ({ apiFetch: vi.fn().mockResolvedValue([match]) }))

describe('home page', () => {
  it('presents the next match, modes and cash payment clearly', async () => {
    const wrapper = await mountSuspended(HomePage)
    await vi.waitFor(() => expect(wrapper.text()).toContain('Partida Terradillos'))

    expect(wrapper.text()).toContain('Airsoft. Organización. Inmersión. Comunidad.')
    expect(wrapper.text()).toContain('Terradillos 2.0')
    expect(wrapper.text()).toContain('Mata Mata')
    expect(wrapper.text()).toContain('Pago en efectivo')
  })
})
