const lucideIcons = `
  activity arrow-down arrow-left arrow-right arrow-up-right backpack badge-check bell
  book-check book-open-check calendar calendar-days calendar-range chart-no-axes-combined
  check circle-check chevron-right circle-alert clipboard-check clipboard-list clock clock-3
  credit-card crosshair download droplets ellipsis file-check-2 file-lock-2 files file-text
  file-up file-warning file-x-2 briefcase-medical flag gauge glasses handshake headphones heart
  heart-handshake rotate-ccw-clock instagram layout-dashboard leaf library map map-pin megaphone menu
  message-circle message-square messages-square moon navigation package package-check plus radar
  radio radio-tower receipt-text rotate-ccw scan-line search send share-2 shield shield-check
  shield-cog shirt shopping-bag sliders-horizontal tent-tree trending-up user-check user-plus
  user-round user-round-plus users volume-2 wallet-cards x
`.trim().split(/\s+/).map(icon => `lucide:${icon}`)

export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  css: ['~/assets/css/main.css'],
  devtools: { enabled: false },
  app: {
    head: {
      htmlAttrs: { lang: 'es' },
      title: 'Iberian Ops Project',
      titleTemplate: '%s · Iberian Ops Project',
      meta: [
        {
          name: 'description',
          content: 'Comunidad y operaciones de airsoft organizadas con criterio, inmersión y seguridad.',
        },
        { name: 'theme-color', content: '#0a0d0e' },
      ],
    },
  },
  modules: ['@nuxt/eslint', '@nuxt/ui', '@pinia/nuxt'],
  icon: {
    provider: 'none',
    clientBundle: {
      icons: lucideIcons,
      scan: true,
    },
  },
  runtimeConfig: {
    public: {
      apiBase: '/api/v1',
    },
  },
  typescript: {
    strict: true,
    typeCheck: true,
  },
})
