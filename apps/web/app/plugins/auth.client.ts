export default defineNuxtPlugin(async () => {
  await useAuthStore().restore()
})
