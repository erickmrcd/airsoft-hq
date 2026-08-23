import { expect, test } from '@playwright/test'

test('renders the bootstrap page', async ({ page }) => {
  await page.goto('/')

  await expect(page.getByRole('heading', { name: 'Airsoft HQ' })).toBeVisible()
  await expect(page.getByText('Development environment ready.')).toBeVisible()
})
