import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import HomePage from '../../app/pages/index.vue'

describe('home page', () => {
  it('confirms that the development environment is ready', () => {
    const wrapper = mount(HomePage)

    expect(wrapper.text()).toContain('Airsoft HQ')
    expect(wrapper.text()).toContain('Development environment ready.')
  })
})
