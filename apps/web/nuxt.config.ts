export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  css: ['~/assets/css/main.css'],
  devtools: { enabled: true },
  modules: ['@nuxt/eslint', '@nuxt/ui', '@pinia/nuxt'],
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
