import { expect, test } from '@playwright/test'

test('renders the public landing and opens the event calendar', async ({ page }) => {
  await page.goto('/')

  await expect(page.getByRole('heading', { name: /Más que una partida/i })).toBeVisible()
  await expect(page.getByText('Próxima operación', { exact: true })).toBeVisible()

  await page.getByRole('link', { name: /Ver operaciones/i }).first().click()
  await expect(page).toHaveURL(/\/eventos$/)
  await expect(page.getByRole('heading', { name: 'Próximos despliegues' })).toBeVisible()
  await expect(page.getByText('Operación Black Ridge').first()).toBeVisible()
})

test('opens an operation briefing and both platform dashboards', async ({ page }) => {
  await page.goto('/eventos/operacion-black-ridge')

  await expect(page.getByRole('heading', { name: 'Operación Black Ridge' })).toBeVisible()
  await expect(page.getByText('Briefing de misión')).toBeVisible()
  await expect(page.getByRole('link', { name: /Inscribirme/i })).toBeVisible()

  await page.goto('/panel')
  await expect(page.getByRole('heading', { name: 'Buenos días, Erick.' })).toBeVisible()
  await expect(page.getByText('Preparación de Black Ridge')).toBeVisible()

  await page.goto('/organizacion')
  await expect(page.getByRole('heading', { name: 'Centro de mando.' })).toBeVisible()
  await expect(page.getByText('Control de operaciones')).toBeVisible()
})

test('serves every mockup view', async ({ page }) => {
  const routes = [
    '/',
    '/eventos',
    '/eventos/operacion-black-ridge',
    '/comunidad',
    '/normativa',
    '/alquiler',
    '/tienda',
    '/panel',
    '/organizacion',
  ]

  for (const route of routes) {
    const response = await page.goto(route)
    expect(response?.ok(), `${route} should return a successful response`).toBe(true)
    await expect(page.locator('main')).toBeVisible()
  }
})
