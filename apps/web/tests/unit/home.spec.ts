import { mountSuspended } from '@nuxt/test-utils/runtime'
import { describe, expect, it } from 'vitest'

import HomePage from '../../app/pages/index.vue'

describe('home page', () => {
  it('confirms that the development environment is ready', async () => {
    const wrapper = await mountSuspended(HomePage)

    expect(wrapper.text()).toContain('Airsoft HQ')
    expect(wrapper.text()).toContain('Development environment ready.')
  })
})
