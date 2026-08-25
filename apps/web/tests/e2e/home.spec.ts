import { expect, test } from '@playwright/test'

test('renders the mobile-first landing and main navigation', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 })
  await page.goto('/')

  await expect(page.getByRole('heading', { name: /Airsoft\. Organización\. Inmersión\. Comunidad\./i })).toBeVisible()
  await expect(page.getByText('Pago en efectivo', { exact: false }).first()).toBeVisible()
  await expect(page.locator('.mobile-tabs')).toBeVisible()
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)
  expect(overflow).toBeLessThanOrEqual(1)
})

test('login exposes all demo roles without hiding the password', async ({ page }) => {
  await page.goto('/login')
  await expect(page.getByRole('heading', { name: 'Iniciar sesión' })).toBeVisible()
  await expect(page.getByRole('button', { name: /Jugador/i })).toBeVisible()
  await expect(page.getByRole('button', { name: /Organizador/i })).toBeVisible()
  await expect(page.getByText('IopDemo2026!')).toBeVisible()
})

test('new player creates an account and resumes the match registration on mobile', async ({ page }) => {
  test.setTimeout(60_000)
  const suffix = `${Date.now()}${Math.floor(Math.random() * 1000)}`
  const callsign = `Viper ${suffix.slice(-6)}`
  await page.setViewportSize({ width: 390, height: 844 })
  await page.goto('/eventos/partida-terradillos-13-septiembre-2026/apuntarme')
  await expect(page).toHaveURL(/\/login\?redirect=/, { timeout: 15_000 })
  await page.locator('.create-account').getByRole('link', { name: 'Crear cuenta' }).click()
  await expect(page).toHaveURL(/\/register\?redirect=/)

  await page.getByLabel('Alias / callsign').fill(callsign)
  await page.getByLabel('Nombre', { exact: true }).fill('Laura')
  await page.getByLabel('Apellidos').fill('Santos Pérez')
  await page.getByLabel('Email').fill(`player.${suffix}@example.test`)
  await page.getByLabel('Teléfono').fill('+34 612 345 678')
  await page.locator('input[name="password"]').fill('NuevoDemo2026!')
  await page.locator('input[name="repeatPassword"]').fill('NuevoDemo2026!')
  await page.locator('input[name="privacy"]').check()
  await page.getByRole('button', { name: 'Crear mi cuenta' }).click()
  await expect(page.getByRole('heading', { name: new RegExp(`Bienvenido, ${callsign}`) })).toBeVisible()
  await page.getByRole('button', { name: /Continuar inscripción/i }).click()

  await expect(page.getByRole('heading', { name: new RegExp(`Vamos a apuntarte, ${callsign}`) })).toBeVisible()
  await page.reload()
  await expect(page.getByRole('heading', { name: new RegExp(`Vamos a apuntarte, ${callsign}`) })).toBeVisible()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await page.getByRole('button', { name: /Woodland/i }).first().click()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await expect(page.getByRole('button', { name: /Fusilero/i })).toBeVisible()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await expect(page.getByRole('button', { name: /Decidiré en el campo/i })).toBeVisible()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await page.getByRole('button', { name: /No necesito alquiler/i }).click()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await page.getByRole('button', { name: /Confirmar mi plaza/i }).click()

  await expect(page).toHaveURL(/\/account\/matches\/\d+\?created=1/)
  const directions = page.getByRole('link', { name: /Cómo llegar/i })
  await expect(directions).toBeVisible()
  await expect(directions).toHaveAttribute('href', /!3d40\.8378518!4d-5\.541386$/)
  await page.getByRole('button', { name: 'No podré asistir' }).click()
  await page.getByRole('button', { name: 'Sí, cancelar mi plaza' }).click()
})

test('player completes and cancels a standard registration from mobile', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 })
  await page.goto('/login')
  await page.waitForLoadState('networkidle')
  await page.getByRole('button', { name: /Jugador/i }).click()
  await page.getByRole('button', { name: 'Entrar', exact: true }).click()
  await expect(page).toHaveURL(/\/account$/)

  await page.goto('/eventos/partida-terradillos-13-septiembre-2026/apuntarme')
  await expect(page.getByRole('heading', { name: /Vamos a apuntarte, Ghost/i })).toBeVisible()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await page.getByRole('button', { name: /Woodland/i }).first().click()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await expect(page.getByText(/Te corresponde Bando Boscoso/i)).toBeVisible()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await expect(page.getByRole('button', { name: /Fusilero/i })).toBeVisible()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await page.getByRole('button', { name: /SSR63 A2/i }).click()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await page.getByRole('button', { name: /No necesito alquiler/i }).click()
  await page.getByRole('button', { name: 'Continuar', exact: true }).click()
  await expect(page.getByText('Pago en el campo')).toBeVisible()
  await expect(page.getByText(/El pago se realiza en efectivo/i)).toBeVisible()
  await page.getByRole('button', { name: /Confirmar mi plaza/i }).click()

  await expect(page).toHaveURL(/\/account\/matches\/\d+\?created=1/)
  await expect(page.getByText('Tu plaza está confirmada')).toBeVisible()
  await expect(page.getByText('Pago en efectivo', { exact: true })).toBeVisible()
  await page.getByRole('button', { name: 'No podré asistir' }).click()
  await expect(page.getByRole('dialog')).toBeVisible()
  await page.getByRole('button', { name: 'Sí, cancelar mi plaza' }).click()
  await expect(page.getByText('Cancelada a tiempo')).toBeVisible()
})

test('organizer can open the field control on mobile and tablet', async ({ page }, testInfo) => {
  await page.goto('/login')
  await page.waitForLoadState('networkidle')
  await page.getByRole('button', { name: /Organizador/i }).click()
  await expect(page.getByRole('textbox', { name: 'Email' })).toHaveValue('organizer@iberianops.demo')
  await page.getByRole('button', { name: 'Entrar', exact: true }).click()
  await expect(page).toHaveURL(/\/admin\/today$/)
  await expect(page.getByRole('heading', { name: 'Control de partida' })).toBeVisible()
  await page.getByRole('link', { name: /Abrir control/i }).click()
  await expect(page).toHaveURL(/\/admin\/matches\/\d+\/checkin/)
  await expect(page.getByRole('button', { name: 'Ha llegado' }).first()).toBeVisible()
  await expect(page.getByRole('button', { name: 'Marcar pagado' }).first()).toBeVisible()

  const arrival = page.getByRole('button', { name: 'Ha llegado' }).first()
  await arrival.click()
  await expect(page.getByRole('button', { name: 'Deshacer llegada' }).first()).toBeVisible()
  await page.getByRole('button', { name: 'Deshacer llegada' }).first().click()
  await expect(page.getByRole('button', { name: 'Ha llegado' }).first()).toBeVisible()

  const payment = page.getByRole('button', { name: 'Marcar pagado' }).first()
  await payment.click()
  await expect(page.getByRole('button', { name: 'Deshacer pago' }).first()).toBeVisible()
  await page.getByRole('button', { name: 'Deshacer pago' }).first().click()
  await expect(page.getByRole('button', { name: 'Marcar pagado' }).first()).toBeVisible()

  for (const viewport of [
    { width: 390, height: 844 },
    { width: 768, height: 1024 },
    { width: 1024, height: 768 },
  ]) {
    await page.setViewportSize(viewport)
    await page.waitForTimeout(250)
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)
    expect(overflow, `field control at ${viewport.width}px`).toBeLessThanOrEqual(1)
    await page.screenshot({ path: testInfo.outputPath(`field-control-${viewport.width}.png`) })
  }
})

for (const viewport of [
  { width: 375, height: 812 },
  { width: 390, height: 844 },
  { width: 430, height: 932 },
  { width: 768, height: 1024 },
  { width: 1024, height: 768 },
  { width: 1440, height: 900 },
]) {
  test(`keeps public routes free of horizontal overflow at ${viewport.width}px`, async ({ page }) => {
    await page.setViewportSize(viewport)
    for (const route of ['/', '/eventos', '/camopedia', '/rules', '/equipment', '/galeria', '/alquiler', '/register']) {
      await page.goto(route)
      await expect(page.locator('main')).toBeVisible()
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)
      expect(overflow, `${route} at ${viewport.width}px`).toBeLessThanOrEqual(1)
    }
  })
}
