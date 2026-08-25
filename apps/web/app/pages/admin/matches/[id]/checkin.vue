<script setup lang="ts">
import type { CheckinStats, ChronoCheck, Match, Registration, RentalStatus } from '~/types/platform'

definePageMeta({ layout: 'dashboard' })
useSeoMeta({ title: 'Control de partida' })
const route = useRoute()
const auth = useAuthStore()
const { apiFetch } = useApi()
const match = ref<Match | null>(null)
const stats = ref<CheckinStats | null>(null)
const registrations = ref<Registration[]>([])
const loading = ref(true)
const error = ref('')
const search = ref('')
const filter = ref(typeof route.query.filter === 'string' ? route.query.filter : 'all')
const busyId = ref<number | null>(null)
const expandedId = ref<number | null>(null)
const chronoRegistration = ref<Registration | null>(null)
const chronoJoules = ref('')
const chronoFps = ref('')
const chronoWeight = ref('0.28')

const filters = [
  { value: 'all', label: 'Todos' }, { value: 'arrival', label: 'Pendientes de llegada' }, { value: 'present', label: 'Presentes' },
  { value: 'payment', label: 'Pendientes de pago' }, { value: 'paid', label: 'Pagados' }, { value: 'wood', label: 'Boscoso' },
  { value: 'arid', label: 'Árido' }, { value: 'rentals', label: 'Alquileres' }, { value: 'no_show', label: 'No presentados' }, { value: 'chrono', label: 'Crono pendiente' },
]

onMounted(async () => {
  if (!auth.isAuthenticated) { await navigateTo(`/login?redirect=${encodeURIComponent(route.fullPath)}`); return }
  if (!auth.isOrganizer) { await navigateTo('/account'); return }
  await load()
})

async function load() {
  try {
    const response = await apiFetch<{ match: Match, stats: CheckinStats, registrations: Registration[] }>(`/admin/matches/${String(route.params.id)}/checkin`)
    match.value = response.match; stats.value = response.stats; registrations.value = response.registrations
  }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { loading.value = false }
}

const filtered = computed(() => {
  const term = search.value.trim().toLowerCase()
  return registrations.value.filter((registration) => {
    const user = registration.user
    const matchesSearch = !term || [user?.alias, user?.first_name, user?.last_name, user?.phone].some(value => value?.toLowerCase().includes(term))
    const matchesFilter = filter.value === 'all'
      || (filter.value === 'arrival' && registration.status === 'REGISTERED')
      || (filter.value === 'present' && registration.status === 'PRESENT')
      || (filter.value === 'payment' && registration.payment_status === 'PENDING' && ['REGISTERED', 'PRESENT'].includes(registration.status))
      || (filter.value === 'paid' && registration.payment_status === 'PAID_CASH')
      || (filter.value === 'wood' && registration.team.slug === 'boscoso')
      || (filter.value === 'arid' && registration.team.slug === 'arido')
      || (filter.value === 'rentals' && registration.rental_status !== 'NO')
      || (filter.value === 'no_show' && registration.status === 'NO_SHOW')
      || (filter.value === 'chrono' && !registration.chrono)
    return matchesSearch && matchesFilter
  })
})

async function update(registration: Registration, body: Record<string, string>) {
  busyId.value = registration.id; error.value = ''
  try {
    const response = await apiFetch<{ registration: Registration, stats: CheckinStats }>(`/admin/checkin/${registration.id}`, { method: 'PATCH', body })
    const index = registrations.value.findIndex(item => item.id === registration.id)
    if (index >= 0) registrations.value[index] = response.registration
    stats.value = response.stats
  }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { busyId.value = null }
}

const rentalAction = (status: RentalStatus): RentalStatus => status === 'PENDING' ? 'APPROVED' : ['APPROVED', 'VALIDATED'].includes(status) ? 'DELIVERED' : status === 'DELIVERED' ? 'RETURNED' : 'PENDING'

function openChrono(registration: Registration) {
  chronoRegistration.value = registration
  chronoJoules.value = registration.chrono?.measured_joules?.toString() || ''
  chronoFps.value = registration.chrono?.measured_fps?.toString() || ''
}

async function saveChrono() {
  if (!chronoRegistration.value || !match.value)
    return
  busyId.value = chronoRegistration.value.id
  try {
    await apiFetch<ChronoCheck>(`/admin/matches/${match.value.id}/chrono/${chronoRegistration.value.id}`, { method: 'POST', body: { measured_joules: Number(chronoJoules.value), measured_fps: chronoFps.value ? Number(chronoFps.value) : null, bb_weight: Number(chronoWeight.value) } })
    chronoRegistration.value = null
    await load()
  }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { busyId.value = null }
}
</script>

<template>
  <main class="checkin-page">
    <div v-if="loading" class="feedback">Abriendo control de partida…</div>
    <div v-else-if="!match || !stats" class="feedback">{{ error }}</div>
    <template v-else>
      <header class="checkin-header"><div><NuxtLink to="/admin/today"><UIcon name="i-lucide-arrow-left" />Partida de hoy</NuxtLink><span class="live"><i /> Control en campo</span><h1>Control de partida</h1><p>{{ match.title }} · {{ match.field.name }}</p></div><div class="sync-state"><UIcon name="i-lucide-check" /><span>Cambios guardados</span><strong>En tiempo real</strong></div></header>
      <section class="field-stats"><article><span>Presentes</span><strong>{{ stats.present }} <small>/ {{ stats.total }}</small></strong></article><article><span>Pagados</span><strong>{{ stats.paid }} <small>/ {{ stats.total }}</small></strong></article><article :class="{ warning: stats.pending_payment }"><span>Pendientes de pago</span><strong>{{ stats.pending_payment }}</strong></article><article><span>Crono completado</span><strong>{{ stats.chrono_completed }} <small>/ {{ stats.total }}</small></strong></article><article :class="{ warning: stats.rentals_pending }"><span>Alquileres pendientes</span><strong>{{ stats.rentals_pending }}</strong></article></section>
      <section class="control-tools"><label><UIcon name="i-lucide-search" /><input v-model="search" type="search" placeholder="Buscar alias, nombre o teléfono…" autocomplete="off"><button v-if="search" type="button" aria-label="Limpiar búsqueda" @click="search = ''"><UIcon name="i-lucide-x" /></button></label><div class="filter-chips"><button v-for="item in filters" :key="item.value" type="button" :class="{ active: filter === item.value }" @click="filter = item.value">{{ item.label }}</button></div><p><strong>{{ filtered.length }}</strong> participantes visibles</p></section>
      <p v-if="error" class="page-error"><UIcon name="i-lucide-circle-alert" />{{ error }}</p>
      <section class="participant-list">
        <article v-for="registration in filtered" :key="registration.id" :class="['participant-card', `attendance--${registration.status.toLowerCase()}`]">
          <header><span class="participant-avatar">{{ registration.user?.alias.slice(0, 2).toUpperCase() }}</span><div><h2>{{ registration.user?.alias }}</h2><p>{{ registration.user?.first_name }} {{ registration.user?.last_name }} · {{ registration.user?.phone }}</p></div><div class="participant-tags"><span :class="`team-tag team--${registration.team.slug}`"><i />{{ registration.team.name }}</span><span>{{ roleLabel(registration.role) }}</span></div></header>
          <div class="participant-states"><span :class="{ ok: registration.status === 'PRESENT', danger: registration.status === 'NO_SHOW' }"><UIcon :name="registration.status === 'PRESENT' ? 'i-lucide-user-check' : registration.status === 'NO_SHOW' ? 'i-lucide-user-x' : 'i-lucide-clock'" />{{ statusLabel(registration.status) }}</span><span :class="{ ok: registration.payment_status === 'PAID_CASH' }"><UIcon name="i-lucide-wallet-cards" />{{ statusLabel(registration.payment_status) }}</span><span :class="{ ok: registration.chrono?.status === 'PASS', danger: registration.chrono?.status === 'FAIL', warning: registration.chrono?.status === 'REVIEW' }"><UIcon name="i-lucide-gauge" />Crono: {{ registration.chrono ? registration.chrono.status === 'PASS' ? 'apto' : registration.chrono.status === 'FAIL' ? 'no apto' : 'revisión' : 'pendiente' }}</span><span v-if="registration.rental_status !== 'NO'" :class="{ ok: registration.rental_status === 'RETURNED', warning: ['PENDING','APPROVED','VALIDATED'].includes(registration.rental_status) }"><UIcon name="i-lucide-package" />Alquiler: {{ statusLabel(registration.rental_status) }}</span></div>
          <div class="quick-actions"><button type="button" :disabled="busyId === registration.id" :class="['arrival-button', { undo: registration.status === 'PRESENT' }]" @click="update(registration, { attendance_status: registration.status === 'PRESENT' ? 'REGISTERED' : 'PRESENT' })"><UIcon :name="registration.status === 'PRESENT' ? 'i-lucide-rotate-ccw' : 'i-lucide-user-check'" />{{ registration.status === 'PRESENT' ? 'Deshacer llegada' : 'Ha llegado' }}</button><button type="button" :disabled="busyId === registration.id" :class="['paid-button', { undo: registration.payment_status === 'PAID_CASH' }]" @click="update(registration, { payment_status: registration.payment_status === 'PAID_CASH' ? 'PENDING' : 'PAID_CASH' })"><UIcon :name="registration.payment_status === 'PAID_CASH' ? 'i-lucide-rotate-ccw' : 'i-lucide-wallet-cards'" />{{ registration.payment_status === 'PAID_CASH' ? 'Deshacer pago' : 'Marcar pagado' }}</button><button type="button" class="chrono-button" @click="openChrono(registration)"><UIcon name="i-lucide-gauge" />Crono</button><button type="button" class="more-button" :aria-expanded="expandedId === registration.id" @click="expandedId = expandedId === registration.id ? null : registration.id"><UIcon name="i-lucide-ellipsis" />Más</button></div>
          <div v-if="expandedId === registration.id" class="secondary-actions"><div><span>Asistencia</span><button type="button" @click="update(registration,{ attendance_status:'REGISTERED' })">Pendiente</button><button type="button" @click="update(registration,{ attendance_status:'NO_SHOW' })">No presentado</button><button type="button" @click="update(registration,{ attendance_status:'CANCELLED_ON_TIME' })">Cancelado</button><button type="button" @click="update(registration,{ attendance_status:'LATE_CANCELLATION' })">Cancelación tardía</button></div><div v-if="registration.rental_status !== 'NO'"><span>Alquiler</span><button type="button" @click="update(registration,{ rental_status:rentalAction(registration.rental_status) })">Marcar {{ statusLabel(rentalAction(registration.rental_status)).toLowerCase() }}</button><button v-if="registration.rental?.status === 'PENDING_VALIDATION'" type="button" @click="apiFetch(`/admin/rentals/${registration.rental.id}`,{ method:'PATCH',body:{ status:'APPROVED' } }).then(() => update(registration,{ rental_status:'APPROVED' }))">Aprobar solicitud</button></div><div v-if="registration.audit.length" class="audit-mini"><span>Último cambio</span><p>{{ registration.audit[0]?.detail }}<small>{{ registration.audit[0]?.actor_email }} · {{ new Date(registration.audit[0]?.created_at || '').toLocaleTimeString('es-ES',{ hour:'2-digit',minute:'2-digit' }) }}</small></p></div></div>
        </article>
        <div v-if="!filtered.length" class="no-results"><UIcon name="i-lucide-search" /><h2>No hay participantes con este filtro</h2><button type="button" @click="search='';filter='all'">Ver todos</button></div>
      </section>
    </template>
    <div v-if="chronoRegistration" class="chrono-modal-backdrop" @click.self="chronoRegistration = null"><form class="chrono-modal" @submit.prevent="saveChrono"><header><div><span>Pase de cronógrafo</span><h2>{{ chronoRegistration.user?.alias }}</h2><p>{{ roleLabel(chronoRegistration.role) }} · {{ chronoRegistration.replica?.model || 'Réplica no registrada' }}</p></div><button type="button" aria-label="Cerrar crono" @click="chronoRegistration = null"><UIcon name="i-lucide-x" /></button></header><label>Julios medidos<input v-model="chronoJoules" type="number" min="0" max="10" step="0.01" inputmode="decimal" required placeholder="1,09"></label><div><label>FPS <small>Opcional</small><input v-model="chronoFps" type="number" min="0" max="900" inputmode="numeric"></label><label>Peso BB (g)<input v-model="chronoWeight" type="number" min="0.1" max="1" step="0.01" inputmode="decimal"></label></div><p>El resultado se compara con el límite configurable de {{ roleLabel(chronoRegistration.role) }}. No modifica la potencia declarada de la réplica.</p><button class="button button--primary" :disabled="busyId === chronoRegistration.id">{{ busyId === chronoRegistration.id ? 'Guardando…' : 'Guardar medición' }}</button></form></div>
  </main>
</template>

<style scoped>
.checkin-page { min-height: calc(100vh - 84px); padding: clamp(22px,3vw,42px); }.feedback { min-height: 70vh; display: grid; place-items: center; color: #899292; }.checkin-header { display: flex; align-items: end; justify-content: space-between; gap: 30px; }.checkin-header a { display: flex; width: fit-content; align-items: center; gap: 7px; margin-bottom: 18px; color: #7f8989; font-size: .64rem; }.live { display: inline-flex; align-items: center; gap: 9px; color: var(--olive-bright); font-size: .56rem; font-weight: 750; text-transform: uppercase; }.live i { width: 7px; height: 7px; border-radius: 50%; background: currentColor; }.checkin-header h1 { margin: 10px 0 5px; font-family: var(--display); font-size: clamp(3.3rem,7vw,6rem); font-weight: 730; line-height: .84; text-transform: uppercase; }.checkin-header p { margin: 0; color: #7f8989; }.sync-state { display: grid; min-width: 190px; grid-template-columns: auto 1fr; gap: 4px 10px; border: 1px solid rgba(144,167,121,.3); background: rgba(144,167,121,.06); padding: 14px; }.sync-state svg { grid-row: 1 / 3; align-self: center; color: var(--success); }.sync-state span { color: #778282; font-size: .51rem; text-transform: uppercase; }.sync-state strong { color: #aebba3; font-size: .65rem; }.field-stats { display: grid; grid-template-columns: repeat(5,1fr); margin-top: 28px; }.field-stats article { min-height: 120px; display: grid; align-content: space-between; border: 1px solid var(--line); border-right: 0; background: #101618; padding: 18px; }.field-stats article:last-child { border-right: 1px solid var(--line); }.field-stats span { color: #747f7f; font-size: .55rem; text-transform: uppercase; }.field-stats strong { font-family: var(--display); font-size: 2.6rem; }.field-stats small { color: #657070; font-size: 1.1rem; }.field-stats .warning strong { color: var(--warning); }.control-tools { position: sticky; z-index: 20; top: 84px; margin: 25px -4px 18px; border: 1px solid var(--line); background: rgba(10,14,15,.96); padding: 12px; backdrop-filter: blur(18px); }.control-tools > label { position: relative; display: flex; align-items: center; border: 1px solid var(--line-strong); background: #0d1315; }.control-tools label > svg { position: absolute; left: 15px; color: var(--olive-bright); }.control-tools input { width: 100%; min-height: 54px; border: 0; outline: 0; background: transparent; padding: 0 50px; color: var(--paper); font-size: .9rem; }.control-tools label button { position: absolute; right: 6px; display: grid; width: 42px; height: 42px; place-items: center; border: 0; background: transparent; color: #879191; }.filter-chips { display: flex; gap: 7px; overflow-x: auto; padding-top: 10px; scrollbar-width: none; }.filter-chips button { min-height: 42px; flex: none; border: 1px solid var(--line); background: #111719; padding: 0 14px; color: #8c9595; font-size: .62rem; font-weight: 650; }.filter-chips button.active { border-color: var(--olive-bright); background: var(--olive-bright); color: #11150f; }.control-tools > p { margin: 10px 2px 0; color: #6f7979; font-size: .59rem; }.control-tools > p strong { color: var(--paper); }.page-error { display: flex; align-items: center; gap: 9px; border: 1px solid rgba(198,107,93,.3); background: rgba(198,107,93,.07); padding: 13px; color: #e1a198; font-size: .68rem; }.participant-list { display: grid; gap: 10px; }.participant-card { border: 1px solid var(--line); border-left: 4px solid #596365; background: #101618; }.participant-card.attendance--present { border-left-color: var(--success); }.participant-card.attendance--no_show,.participant-card.attendance--late_cancellation { border-left-color: var(--danger); }.participant-card > header { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 14px; padding: 17px; }.participant-avatar { display: grid; width: 52px; height: 52px; place-items: center; border: 1px solid var(--line-strong); background: #161e20; color: var(--olive-bright); font-family: var(--display); font-size: 1.25rem; font-weight: 700; }.participant-card h2 { margin: 0; font-family: var(--display); font-size: 1.7rem; text-transform: uppercase; }.participant-card header p { margin: 4px 0 0; color: #737e7e; font-size: .61rem; }.participant-tags { display: flex; align-items: center; gap: 7px; }.participant-tags > span { display: flex; min-height: 28px; align-items: center; gap: 6px; border: 1px solid var(--line); padding: 0 9px; color: #a5acab; font-size: .55rem; }.team-tag i { width: 7px; height: 7px; border-radius: 50%; }.team--boscoso i { background: var(--olive-bright); }.team--arido i { background: var(--khaki); }.participant-states { display: flex; flex-wrap: wrap; gap: 8px; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); padding: 10px 17px; }.participant-states span { display: flex; align-items: center; gap: 6px; color: #899292; font-size: .58rem; }.participant-states span.ok { color: var(--success); }.participant-states span.danger { color: var(--danger); }.participant-states span.warning { color: var(--warning); }.quick-actions { display: grid; grid-template-columns: 1fr 1fr .65fr 72px; gap: 8px; padding: 12px; }.quick-actions button { min-height: 54px; display: flex; align-items: center; justify-content: center; gap: 8px; border: 1px solid var(--line-strong); background: #151d20; color: #d8dcda; font-size: .68rem; font-weight: 750; letter-spacing: .04em; text-transform: uppercase; }.quick-actions .arrival-button { border-color: rgba(144,167,121,.45); background: rgba(144,167,121,.12); color: #c4d2b6; }.quick-actions .paid-button { border-color: rgba(167,182,138,.45); background: var(--olive-bright); color: #11150f; }.quick-actions .chrono-button{border-color:rgba(208,167,95,.4);color:var(--khaki)}.quick-actions button.undo { border-color: var(--line); background: #151d20; color: #929b9b; }.quick-actions button:disabled { opacity: .55; }.secondary-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; border-top: 1px solid var(--line); background: #0d1315; padding: 15px; }.secondary-actions > div { display: flex; flex-wrap: wrap; gap: 7px; }.secondary-actions > div > span { width: 100%; color: #687373; font-size: .52rem; font-weight: 700; text-transform: uppercase; }.secondary-actions button { min-height: 42px; border: 1px solid var(--line); background: #151d20; padding: 0 12px; color: #a9b0af; font-size: .58rem; }.audit-mini { grid-column: 1 / -1; }.audit-mini p { display: grid; gap: 4px; margin: 0; color: #a5acab; font-size: .6rem; }.audit-mini small { color: #6f7979; }.no-results { min-height: 260px; display: grid; place-content: center; justify-items: center; border: 1px dashed var(--line); color: #7f8989; text-align: center; }.no-results svg { color: var(--olive-bright); }.no-results h2 { font-family: var(--display); text-transform: uppercase; }.no-results button { border: 0; background: transparent; color: var(--olive-bright); }
.chrono-modal-backdrop{position:fixed;z-index:140;inset:0;display:grid;place-items:center;background:rgba(3,5,6,.86);padding:16px;backdrop-filter:blur(8px)}.chrono-modal{width:min(100%,520px);display:grid;gap:17px;border:1px solid var(--line-strong);background:#111719;padding:26px}.chrono-modal header{position:relative}.chrono-modal header span{color:var(--khaki);font-size:.56rem;text-transform:uppercase}.chrono-modal h2{margin:7px 0;font-family:var(--display);font-size:2.7rem;text-transform:uppercase}.chrono-modal header p,.chrono-modal>p{margin:0;color:#899292;font-size:.66rem;line-height:1.55}.chrono-modal header>button{position:absolute;top:0;right:0;width:44px;height:44px;border:1px solid var(--line);background:transparent;color:var(--paper)}.chrono-modal>label,.chrono-modal>div label{display:grid;gap:7px;color:#aeb5b3;font-size:.65rem}.chrono-modal>div{display:grid;grid-template-columns:1fr 1fr;gap:10px}.chrono-modal input{min-height:54px;border:1px solid var(--line-strong);background:#0b1012;padding:0 14px;color:var(--paper);font-size:1rem}.chrono-modal input:focus{border-color:var(--khaki);outline:0}.chrono-modal small{color:#707a7a}
@media (max-width: 800px) { .field-stats { grid-template-columns: 1fr 1fr; }.field-stats article:nth-child(even) { border-right: 1px solid var(--line); }.control-tools { top: 84px; }.participant-tags { align-items: flex-end; flex-direction: column; }.quick-actions { grid-template-columns: 1fr 1fr; } }
@media (max-width: 600px) { .checkin-page { padding: 22px 10px 90px; }.checkin-header { align-items: stretch; flex-direction: column; }.sync-state { display: none; }.field-stats article { min-height: 105px; padding: 13px; }.field-stats strong { font-size: 2.1rem; }.control-tools { top: 83px; margin-inline: -10px; border-right: 0; border-left: 0; }.participant-card > header { grid-template-columns: auto 1fr; }.participant-card h2 { font-size: 1.55rem; }.participant-tags { grid-column: 1 / -1; flex-direction: row; }.participant-states { display: grid; grid-template-columns: 1fr 1fr; }.quick-actions { grid-template-columns: 1fr 1fr; }.quick-actions button { min-height: 62px; font-size: .64rem; }.quick-actions .more-button { grid-column: 1 / -1; min-height: 44px; }.secondary-actions { grid-template-columns: 1fr; }.chrono-modal>div{grid-template-columns:1fr} }
</style>
