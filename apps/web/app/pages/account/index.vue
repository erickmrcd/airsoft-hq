<script setup lang="ts">
import type { DemoNotification, Gallery, Registration, Replica, User, WaitlistEntry } from '~/types/platform'

definePageMeta({ layout: 'dashboard' })
useSeoMeta({ title: 'Mi cuenta' })
const auth = useAuthStore()
const { apiFetch } = useApi()
const profile = ref<User | null>(null)
const registrations = ref<Registration[]>([])
const replicas = ref<Replica[]>([])
const waitlist = ref<WaitlistEntry[]>([])
const notifications = ref<DemoNotification[]>([])
const galleries = ref<Gallery[]>([])
const loading = ref(true)
const error = ref('')
const editOpen = ref(false)
const savingProfile = ref(false)
const profileError = ref('')
const editForm = reactive({ callsign: '', firstName: '', lastName: '', phone: '' })

onMounted(async () => {
  if (!auth.isAuthenticated) {
    await navigateTo('/login?redirect=/account')
    return
  }
  try {
    [profile.value, registrations.value, replicas.value, waitlist.value, notifications.value, galleries.value] = await Promise.all([
      apiFetch<User>('/auth/me'),
      apiFetch<Registration[]>('/registrations/me'),
      apiFetch<Replica[]>('/replicas'),
      apiFetch<WaitlistEntry[]>('/waitlist/me'),
      apiFetch<DemoNotification[]>('/notifications/me'),
      apiFetch<Gallery[]>('/galleries'),
    ])
  }
  catch (reason) {
    error.value = apiErrorMessage(reason)
  }
  finally {
    loading.value = false
  }
})

const activeRegistrations = computed(() => registrations.value.filter(item => ['REGISTERED', 'PRESENT'].includes(item.status) && !['FINISHED', 'CANCELLED'].includes(item.match.status)).sort((a, b) => a.match.date.localeCompare(b.match.date)))
const pastRegistrations = computed(() => registrations.value.filter(item => item.match.status === 'FINISHED' || ['NO_SHOW', 'CANCELLED_ON_TIME', 'LATE_CANCELLATION'].includes(item.status)))
const rentalHistory = computed(() => registrations.value.filter(item => item.rental))
const incidents = computed(() => registrations.value.flatMap(item => item.incidents).filter((item, index, all) => all.findIndex(other => other.id === item.id) === index))

async function logout() {
  auth.logout()
  await navigateTo('/')
}

function openProfileEdit() {
  if (!profile.value)
    return
  editForm.callsign = profile.value.callsign || profile.value.alias
  editForm.firstName = profile.value.first_name
  editForm.lastName = profile.value.last_name
  editForm.phone = profile.value.phone
  profileError.value = ''
  editOpen.value = true
}

async function saveProfile() {
  savingProfile.value = true
  profileError.value = ''
  try {
    const updated = await apiFetch<User>('/users/me', {
      method: 'PATCH',
      body: {
        callsign: editForm.callsign,
        first_name: editForm.firstName,
        last_name: editForm.lastName,
        phone: editForm.phone,
        first_game: profile.value?.first_game ?? null,
      },
    })
    profile.value = updated
    auth.setUser(updated)
    editOpen.value = false
  }
  catch (reason) {
    profileError.value = apiErrorMessage(reason)
  }
  finally {
    savingProfile.value = false
  }
}

async function completeOnboarding() {
  const updated = await apiFetch<User>('/users/me/onboarding', { method: 'POST', body: { completed: true } })
  profile.value = updated
  auth.setUser(updated)
}
</script>

<template>
  <main class="account-page">
    <div v-if="loading" class="account-feedback">Cargando tu cuenta…</div>
    <div v-else-if="error" class="account-feedback">{{ error }}</div>
    <template v-else-if="profile">
      <header class="profile-header"><div class="profile-id"><span class="profile-avatar">{{ profile.alias.slice(0, 2).toUpperCase() }}</span><div><span class="eyebrow">Alias operativo</span><h1>{{ profile.alias }}</h1><p>Miembro desde {{ new Date(profile.created_at).getFullYear() }} · {{ profile.first_name }} {{ profile.last_name }}</p></div></div><div class="profile-actions"><NuxtLink v-if="auth.isOrganizer" to="/admin/today" class="button button--primary">Abrir organización</NuxtLink><button type="button" class="button button--ghost" @click="openProfileEdit">Editar perfil</button><button type="button" class="button button--ghost" @click="logout">Cerrar sesión</button></div></header>
      <section class="profile-metrics"><article><span>Partidas jugadas</span><strong>{{ profile.games_played }}</strong></article><article><span>Próximas partidas</span><strong>{{ activeRegistrations.length }}</strong></article><article><span>Réplicas registradas</span><strong>{{ replicas.length }}</strong></article><article :class="{ warning: incidents.length }"><span>Incidencias privadas</span><strong>{{ incidents.length }}</strong></article></section>
      <section v-if="profile.first_game && !profile.onboarding_completed_at" class="new-player"><div><span class="eyebrow">Tu primera partida con IOP</span><h2>Empieza con lo esencial</h2><p>Revisa uniformidad, equipo, horario y llegada a Terradillos antes de confirmar tu plaza.</p></div><div><NuxtLink to="/camopedia">Camopedia</NuxtLink><NuxtLink to="/equipment">Equipamiento</NuxtLink><NuxtLink to="/alquiler">Alquileres</NuxtLink><button type="button" @click="completeOnboarding">Ya estoy listo</button></div></section>
      <section v-if="notifications.length" class="notifications"><article v-for="notice in notifications" :key="notice.id"><UIcon name="i-lucide-bell" /><div><strong>{{ notice.title }}</strong><p>{{ notice.body }}</p></div></article></section>
      <section v-if="waitlist.length" class="account-section"><header><div><span>Plazas que pueden liberarse</span><h2>Lista de espera</h2></div></header><div class="waitlist-list"><NuxtLink v-for="entry in waitlist" :key="entry.id" :to="entry.promoted_registration_id ? `/account/matches/${entry.promoted_registration_id}` : `/eventos/${entry.match_slug}`"><span :class="`waitlist-state waitlist-state--${entry.status.toLowerCase()}`">{{ entry.status === 'WAITING' ? `Posición ${entry.position}` : entry.status === 'PROMOTED' ? 'Plaza confirmada' : 'Finalizada' }}</span><strong>{{ entry.match_title }}</strong><small>{{ entry.match_date ? formatDate(entry.match_date) : '' }}</small><UIcon name="i-lucide-chevron-right" /></NuxtLink></div></section>
      <section v-if="!replicas.length || !profile.usual_camouflage_id" class="profile-progress"><div><span>Completa tu perfil cuando quieras</span><h2>Todo listo para jugar más rápido</h2><p>Añade una réplica y tu uniformidad habitual para agilizar futuras inscripciones. Este paso no bloquea nada.</p></div><div><NuxtLink to="/account/replicas" class="button button--primary">Añadir réplica</NuxtLink><NuxtLink to="/eventos" class="button button--ghost">Ahora no</NuxtLink></div></section>
      <section v-if="incidents.length" class="incident-note"><UIcon name="i-lucide-circle-alert" /><div><strong>Incidencias de asistencia · {{ incidents.length }} aviso</strong><p>Recuerda cancelar tu plaza con antelación si finalmente no puedes asistir. Las plazas son limitadas y otra persona podría utilizarlas.</p></div></section>
      <section class="account-section"><header><div><span>Tu agenda</span><h2>Próximas partidas</h2></div><NuxtLink to="/eventos" class="button button--ghost button--small">Buscar partida</NuxtLink></header><div v-if="activeRegistrations.length" class="registration-list"><NuxtLink v-for="registration in activeRegistrations" :key="registration.id" :to="`/account/matches/${registration.id}`" class="account-registration"><div class="registration-date"><strong>{{ new Date(`${registration.match.date}T12:00:00`).getDate() }}</strong><span>{{ formatDate(registration.match.date, { month: 'short' }) }}</span></div><div><span :class="`state state--${registration.status.toLowerCase()}`">{{ statusLabel(registration.status) }}</span><h3>{{ registration.match.title }}</h3><p>{{ registration.match.field_name }} · {{ registration.team.name }} · {{ roleLabel(registration.role) }}</p></div><div class="registration-payment"><span>{{ statusLabel(registration.payment_status) }}</span><strong>{{ formatMoney(registration.total) }}</strong><UIcon name="i-lucide-chevron-right" /></div></NuxtLink></div><div v-else class="empty-card"><UIcon name="i-lucide-calendar-days" /><h3>Aún no tienes una próxima partida</h3><p>Consulta el calendario y apúntate en unos pocos pasos.</p><NuxtLink to="/eventos" class="button button--primary">Ver partidas</NuxtLink></div></section>
      <section v-if="pastRegistrations.length" class="account-section"><header><div><span>Tu recorrido</span><h2>Partidas anteriores</h2></div></header><div class="registration-list"><NuxtLink v-for="registration in pastRegistrations.slice(0, 4)" :key="registration.id" :to="`/account/matches/${registration.id}`" class="account-registration"><div class="registration-date"><strong>{{ new Date(`${registration.match.date}T12:00:00`).getDate() }}</strong><span>{{ formatDate(registration.match.date, { month: 'short' }) }}</span></div><div><span class="state">{{ statusLabel(registration.status) }}</span><h3>{{ registration.match.title }}</h3><p>{{ registration.match.status === 'FINISHED' && !registration.feedback_submitted ? 'Feedback disponible' : registration.team.name }}</p></div><div class="registration-payment"><span>{{ registration.feedback_submitted ? 'Valoración enviada' : 'Abrir detalle' }}</span><UIcon name="i-lucide-chevron-right" /></div></NuxtLink></div></section>
      <section class="account-columns"><article class="mini-panel"><header><div><span>Equipamiento</span><h2>Mis réplicas</h2></div><strong>{{ replicas.length }}</strong></header><div v-if="replicas.length"><div v-for="replica in replicas.slice(0, 3)" :key="replica.id" class="mini-replica"><UIcon name="i-lucide-package" /><div><strong>{{ replica.model }}</strong><span>{{ replica.replica_type }} · {{ replica.category }}</span></div><i v-if="replica.primary">Principal</i></div></div><NuxtLink to="/account/replicas">Gestionar mis réplicas <UIcon name="i-lucide-arrow-right" /></NuxtLink></article><article class="mini-panel profile-data"><header><div><span>Datos reutilizados al apuntarte</span><h2>Mi información</h2></div><UIcon name="i-lucide-user-round" /></header><dl><div><dt>Email</dt><dd>{{ profile.email }}</dd></div><div><dt>Teléfono</dt><dd>{{ profile.phone }}</dd></div><div><dt>Nombre</dt><dd>{{ profile.first_name }} {{ profile.last_name }}</dd></div></dl></article></section>
      <section class="account-section history"><header><div><span>Pertenencia real</span><h2>Historial, alquileres y galería</h2></div></header><div class="history-grid"><article><UIcon name="i-lucide-rotate-ccw-clock" /><strong>{{ pastRegistrations.length }} jornadas en historial</strong><p>Partidas jugadas y cancelaciones propias, sin rankings ni puntuaciones públicas.</p></article><article><UIcon name="i-lucide-package-check" /><strong>{{ rentalHistory.length }} solicitudes de alquiler</strong><p>Consulta cada estado desde el detalle de su inscripción.</p></article><NuxtLink to="/galeria"><UIcon name="i-lucide-images" /><strong>{{ galleries.length }} galerías publicadas</strong><p>Recuerdos de las últimas jornadas IOP.</p></NuxtLink></div></section>
    </template>
    <div v-if="editOpen" class="profile-modal-backdrop" @click.self="editOpen = false"><form class="profile-modal" aria-labelledby="profile-edit-title" @submit.prevent="saveProfile"><header><span>Datos de jugador</span><h2 id="profile-edit-title">Editar perfil</h2><button type="button" aria-label="Cerrar" @click="editOpen = false"><UIcon name="i-lucide-x" /></button></header><label>Alias / callsign<input v-model="editForm.callsign" autocomplete="nickname" minlength="2" required></label><div class="profile-modal__row"><label>Nombre<input v-model="editForm.firstName" autocomplete="given-name" minlength="2" required></label><label>Apellidos<input v-model="editForm.lastName" autocomplete="family-name" minlength="2" required></label></div><label>Teléfono<input v-model="editForm.phone" type="tel" autocomplete="tel" required></label><p v-if="profileError" class="profile-modal__error">{{ profileError }}</p><footer><button type="button" class="button button--ghost" @click="editOpen = false">Cancelar</button><button type="submit" class="button button--primary" :disabled="savingProfile">{{ savingProfile ? 'Guardando…' : 'Guardar cambios' }}</button></footer></form></div>
  </main>
</template>

<style scoped>
.account-page { min-height: calc(100vh - 84px); padding: clamp(28px,4vw,58px); }.account-feedback { min-height: 60vh; display: grid; place-items: center; color: #8e9797; }.profile-header { display: flex; align-items: center; justify-content: space-between; gap: 30px; margin-bottom: 32px; }.profile-id { display: flex; align-items: center; gap: 22px; }.profile-avatar { display: grid; width: 88px; height: 88px; place-items: center; border: 1px solid rgba(167,182,138,.45); background: rgba(135,147,107,.1); color: var(--olive-bright); font-family: var(--display); font-size: 2.1rem; font-weight: 700; }.profile-id h1 { margin: 10px 0 3px; font-family: var(--display); font-size: clamp(3.2rem,6vw,5.3rem); line-height: .82; text-transform: uppercase; }.profile-id p { margin: 0; color: #818b8b; }.profile-actions { display: flex; gap: 10px; }.profile-metrics { display: grid; grid-template-columns: repeat(4,1fr); border: 1px solid var(--line); background: #101618; }.profile-metrics article { display: grid; gap: 13px; border-right: 1px solid var(--line); padding: 23px; }.profile-metrics article:last-child { border-right: 0; }.profile-metrics span { color: #727d7d; font-size: .58rem; text-transform: uppercase; }.profile-metrics strong { font-family: var(--display); font-size: 2.4rem; }.profile-metrics .warning strong { color: var(--warning); }.incident-note { display: grid; grid-template-columns: auto 1fr; gap: 14px; margin-top: 18px; border: 1px solid rgba(208,167,95,.3); background: rgba(208,167,95,.06); padding: 18px; }.incident-note svg { color: var(--warning); }.incident-note strong { color: #dfc48e; font-size: .7rem; }.incident-note p { margin: 7px 0 0; color: #969e9d; font-size: .7rem; line-height: 1.55; }.account-section { margin-top: 46px; }.account-section > header { display: flex; align-items: end; justify-content: space-between; gap: 24px; margin-bottom: 18px; }.account-section > header span,.mini-panel header span { color: #667172; font-size: .54rem; font-weight: 700; letter-spacing: .11em; text-transform: uppercase; }.account-section h2,.mini-panel h2 { margin: 7px 0 0; font-family: var(--display); font-size: 2rem; text-transform: uppercase; }.registration-list { display: grid; gap: 9px; }.account-registration { display: grid; min-height: 105px; grid-template-columns: 74px 1fr auto; align-items: center; gap: 20px; border: 1px solid var(--line); background: #101618; padding: 15px 20px; }.account-registration:hover { border-color: rgba(167,182,138,.45); }.registration-date { display: grid; place-content: center; justify-items: center; border-right: 1px solid var(--line); padding-right: 20px; }.registration-date strong { font-family: var(--display); font-size: 2.2rem; line-height: 1; }.registration-date span { color: var(--olive-bright); font-size: .6rem; font-weight: 700; text-transform: uppercase; }.state { color: var(--olive-bright); font-size: .53rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }.account-registration h3 { margin: 7px 0 5px; font-family: var(--display); font-size: 1.45rem; text-transform: uppercase; }.account-registration p { margin: 0; color: #768080; font-size: .65rem; }.registration-payment { display: grid; grid-template-columns: 1fr auto; gap: 4px 15px; text-align: right; }.registration-payment span { color: var(--warning); font-size: .54rem; }.registration-payment strong { font-family: var(--display); font-size: 1.4rem; }.registration-payment svg { grid-row: 1 / 3; grid-column: 2; align-self: center; color: var(--olive-bright); }.empty-card { min-height: 280px; display: grid; place-content: center; justify-items: center; border: 1px dashed var(--line-strong); color: #8b9494; text-align: center; }.empty-card svg { width: 34px; height: 34px; color: var(--olive-bright); }.empty-card h3 { margin: 18px 0 6px; font-family: var(--display); font-size: 1.7rem; text-transform: uppercase; }.empty-card p { margin: 0 0 20px; }.account-columns { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 46px; }.mini-panel { border: 1px solid var(--line); background: #101618; }.mini-panel header { display: flex; min-height: 84px; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--line); padding: 0 22px; }.mini-panel header > strong { color: var(--olive-bright); font-family: var(--display); font-size: 1.8rem; }.mini-panel header > svg { color: var(--olive-bright); }.mini-replica { display: grid; min-height: 72px; grid-template-columns: auto 1fr auto; align-items: center; gap: 13px; border-bottom: 1px solid var(--line); padding: 0 22px; }.mini-replica > svg { color: var(--olive-bright); }.mini-replica div { display: grid; gap: 4px; }.mini-replica div strong { font-size: .72rem; }.mini-replica div span { color: #737e7e; font-size: .57rem; }.mini-replica > i { color: var(--olive-bright); font-size: .5rem; font-style: normal; text-transform: uppercase; }.mini-panel > a { display: flex; min-height: 52px; align-items: center; justify-content: space-between; padding: 0 22px; color: var(--olive-bright); font-size: .6rem; font-weight: 700; text-transform: uppercase; }.profile-data dl { margin: 0; }.profile-data dl div { display: flex; justify-content: space-between; gap: 20px; border-bottom: 1px solid var(--line); padding: 14px 22px; }.profile-data dt { color: #727d7d; font-size: .6rem; }.profile-data dd { margin: 0; font-size: .65rem; text-align: right; }
.profile-progress { display: flex; align-items: center; justify-content: space-between; gap: 28px; margin-top: 18px; border: 1px solid rgba(167,182,138,.28); background: rgba(135,147,107,.07); padding: 22px; }.profile-progress span { color: var(--olive-bright); font-size: .56rem; text-transform: uppercase; }.profile-progress h2 { margin: 7px 0; font-family: var(--display); font-size: 1.6rem; text-transform: uppercase; }.profile-progress p { max-width: 680px; margin: 0; color: #899292; font-size: .68rem; line-height: 1.55; }.profile-progress > div:last-child { display: flex; flex: none; gap: 9px; }.profile-modal-backdrop { position: fixed; z-index: 120; inset: 0; display: grid; place-items: center; background: rgba(3,5,6,.84); padding: 18px; backdrop-filter: blur(8px); }.profile-modal { width: min(100%,560px); display: grid; gap: 16px; border: 1px solid var(--line-strong); background: #111719; padding: 28px; }.profile-modal header { position: relative; }.profile-modal header span { color: var(--olive-bright); font-size: .56rem; text-transform: uppercase; }.profile-modal h2 { margin: 8px 0 0; font-family: var(--display); font-size: 2.4rem; text-transform: uppercase; }.profile-modal header button { position: absolute; top: 0; right: 0; width: 42px; height: 42px; border: 1px solid var(--line); background: transparent; color: var(--paper); }.profile-modal label { display: grid; gap: 7px; color: #aeb5b3; font-size: .65rem; }.profile-modal input { min-height: 50px; border: 1px solid var(--line-strong); background: #0a0f11; padding: 0 13px; color: var(--paper); }.profile-modal input:focus { border-color: var(--olive-bright); outline: 0; }.profile-modal__row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }.profile-modal footer { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 5px; }.profile-modal__error { margin: 0; color: #e7a49b; font-size: .65rem; }
.new-player{display:flex;align-items:center;justify-content:space-between;gap:24px;margin-top:18px;border:1px solid rgba(213,189,141,.35);background:rgba(213,189,141,.07);padding:22px}.new-player h2{margin:7px 0;font-family:var(--display);font-size:1.8rem;text-transform:uppercase}.new-player p{margin:0;color:#929b9a}.new-player>div:last-child{display:flex;flex-wrap:wrap;gap:7px}.new-player a,.new-player button{min-height:44px;display:inline-flex;align-items:center;border:1px solid var(--line);background:#111719;padding:0 12px;color:var(--khaki);font-size:.58rem}.notifications{display:grid;gap:8px;margin-top:18px}.notifications article{display:grid;grid-template-columns:auto 1fr;gap:12px;border:1px solid rgba(167,182,138,.3);background:rgba(135,147,107,.07);padding:16px}.notifications svg{color:var(--olive-bright)}.notifications p{margin:5px 0 0;color:#8f9898;font-size:.65rem}.waitlist-list{display:grid;gap:8px}.waitlist-list a{display:grid;min-height:82px;grid-template-columns:auto 1fr auto auto;align-items:center;gap:15px;border:1px solid var(--line);background:#101618;padding:15px}.waitlist-state{border:1px solid var(--line);padding:6px 8px;color:var(--warning);font-size:.54rem;text-transform:uppercase}.waitlist-state--promoted{color:var(--success)}.waitlist-list small{color:#7d8787}.waitlist-list svg{color:var(--olive-bright)}.history-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.history-grid article,.history-grid>a{min-height:190px;display:grid;align-content:space-between;border:1px solid var(--line);background:#101618;padding:22px}.history-grid svg{width:28px;height:28px;color:var(--olive-bright)}.history-grid strong{margin-top:40px;font-family:var(--display);font-size:1.4rem;text-transform:uppercase}.history-grid p{margin:8px 0 0;color:#818b8b;font-size:.65rem;line-height:1.55}
@media (max-width: 900px) { .profile-metrics { grid-template-columns: 1fr 1fr; }.profile-metrics article:nth-child(2) { border-right: 0; }.profile-metrics article:nth-child(-n+2) { border-bottom: 1px solid var(--line); }.account-columns { grid-template-columns: 1fr; }.profile-progress,.new-player { align-items: stretch; flex-direction: column; }.profile-progress > div:last-child { display: grid; grid-template-columns: 1fr 1fr; }.history-grid{grid-template-columns:1fr 1fr}.history-grid>a{grid-column:1/-1} }
@media (max-width: 650px) { .account-page { padding: 28px 14px 90px; }.profile-header { align-items: stretch; flex-direction: column; }.profile-id { align-items: flex-start; }.profile-avatar { width: 66px; height: 66px; }.profile-actions { display: grid; grid-template-columns: 1fr 1fr; }.profile-actions .button { min-width: 0; padding-inline: 10px; }.profile-metrics article { padding: 16px; }.profile-metrics strong { font-size: 2rem; }.account-registration { grid-template-columns: 54px 1fr; gap: 13px; padding: 13px; }.registration-date { padding-right: 13px; }.registration-payment { grid-column: 1 / -1; display: flex; align-items: center; justify-content: space-between; border-top: 1px solid var(--line); padding-top: 12px; text-align: left; }.registration-payment svg { margin-left: auto; }.waitlist-list a{grid-template-columns:1fr auto}.waitlist-state,.waitlist-list strong{grid-column:1}.waitlist-list small{display:none}.history-grid{grid-template-columns:1fr}.history-grid>a{grid-column:auto}.account-section > header { align-items: stretch; flex-direction: column; }.account-section > header .button { width: 100%; }.profile-modal__row,.profile-modal footer { grid-template-columns: 1fr; } }
</style>
