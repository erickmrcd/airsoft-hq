import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import HomePage from '../../app/pages/index.vue'

describe('home page', () => {
  it('presents the next operations and main platform areas', () => {
    const wrapper = mount(HomePage)

    expect(wrapper.text()).toContain('Más que una partida.')
    expect(wrapper.text()).toContain('Próxima operación')
    expect(wrapper.text()).toContain('Todo IOP, en un solo lugar')
    expect(wrapper.findAll('article').length).toBeGreaterThan(6)
  })
})
