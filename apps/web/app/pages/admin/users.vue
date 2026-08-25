<script setup lang="ts">
import type { User } from '~/types/platform'

interface AdminUser extends User { incidents: number, replicas: number, registrations: number }
definePageMeta({ layout: 'dashboard' })
useSeoMeta({ title: 'Jugadores · Organización' })
const auth = useAuthStore()
const { apiFetch } = useApi()
const users = ref<AdminUser[]>([])
const search = ref('')
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  if (!auth.isAuthenticated) { await navigateTo('/login?redirect=/admin/users'); return }
  if (!auth.isOrganizer) { await navigateTo('/account'); return }
  try { users.value = await apiFetch('/admin/users') }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { loading.value = false }
})

const filtered = computed(() => {
  const term = search.value.trim().toLowerCase()
  return !term ? users.value : users.value.filter(user => [user.alias,user.first_name,user.last_name].some(value => value?.toLowerCase().includes(term)))
})
</script>

<template>
  <main class="users-page"><header><div><span class="eyebrow">Comunidad</span><h1>Jugadores</h1><p>Vista operativa sin información personal innecesaria.</p></div><div class="user-count"><span>Perfiles</span><strong>{{ users.length }}</strong></div></header><label class="user-search"><UIcon name="i-lucide-search" /><input v-model="search" type="search" placeholder="Buscar por alias o nombre…"></label><p v-if="error" class="page-error">{{ error }}</p><div v-if="loading" class="feedback">Cargando jugadores…</div><section v-else class="user-list"><div class="user-row user-head"><span>Jugador</span><span>Partidas</span><span>Réplicas</span><span>Incidencias</span></div><article v-for="user in filtered" :key="user.id" class="user-row"><div><span class="avatar">{{ user.alias.slice(0,2).toUpperCase() }}</span><p><strong>{{ user.alias }}</strong><small>{{ user.first_name }} {{ user.last_name }}</small></p></div><span>{{ user.registrations }}</span><span>{{ user.replicas }}</span><span :class="{ warning: user.incidents }">{{ user.incidents }}</span></article></section></main>
</template>

<style scoped>
.users-page { min-height: calc(100vh - 84px); padding: clamp(28px,4vw,58px); }.users-page > header { display: flex; align-items: end; justify-content: space-between; gap: 30px; }.users-page h1 { margin: 15px 0 7px; font-family: var(--display); font-size: clamp(3.5rem,7vw,6rem); font-weight: 720; line-height: .84; text-transform: uppercase; }.users-page header p { margin: 0; color: #7e8989; }.user-count { display: grid; min-width: 130px; justify-items: end; }.user-count span { color: #717c7c; font-size: .54rem; text-transform: uppercase; }.user-count strong { font-family: var(--display); font-size: 3rem; }.user-search { position: relative; display: flex; align-items: center; max-width: 700px; margin: 30px 0 20px; border: 1px solid var(--line-strong); background: #0e1416; }.user-search svg { position: absolute; left: 15px; color: var(--olive-bright); }.user-search input { width: 100%; min-height: 52px; border: 0; outline: 0; background: transparent; padding: 0 15px 0 48px; color: var(--paper); }.page-error { color: var(--danger); }.feedback { min-height: 50vh; display: grid; place-items: center; color: #849090; }.user-list { border: 1px solid var(--line); background: #101618; }.user-row { display: grid; min-height: 68px; grid-template-columns: 1fr 120px 120px 120px; align-items: center; border-bottom: 1px solid var(--line); padding: 0 20px; }.user-row:last-child { border: 0; }.user-head { min-height: 42px; background: #151d20; color: #6f7a7a; font-size: .53rem; text-transform: uppercase; }.user-row > div { display: flex; align-items: center; gap: 13px; }.avatar { display: grid; width: 40px; height: 40px; place-items: center; border: 1px solid var(--line); color: var(--olive-bright); font-family: var(--display); }.user-row p { display: grid; gap: 4px; margin: 0; }.user-row p strong { font-family: var(--display); font-size: 1.2rem; text-transform: uppercase; }.user-row p small { color: #717c7c; font-size: .56rem; }.user-row > span { color: #a7aeac; font-size: .67rem; }.user-row > span.warning { color: var(--warning); font-weight: 700; }
@media (max-width: 650px) { .users-page { padding: 28px 14px 90px; }.user-count { display: none; }.user-row { grid-template-columns: 1fr 58px 58px 58px; padding: 0 10px; }.user-head span:first-child::after { content: ''; }.user-row p small { display: none; } }
</style>
