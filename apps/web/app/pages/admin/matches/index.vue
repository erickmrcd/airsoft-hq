<script setup lang="ts">
import type { GameMode, Match } from '~/types/platform'

definePageMeta({ layout: 'dashboard' })
useSeoMeta({ title: 'Gestión de partidas' })
const auth = useAuthStore()
const { apiFetch } = useApi()
const matches = ref<Match[]>([])
const modes = ref<GameMode[]>([])
const loading = ref(true)
const modalOpen = ref(false)
const editingId = ref<number | null>(null)
const busyId = ref<number | null>(null)
const error = ref('')
const form = reactive({ title: 'Partida Terradillos', type: 'STANDARD', date: '2026-09-27', field_open_time: '08:30', chrono_start_time: '09:15', briefing_time: '09:45', start_time: '10:00', expected_end_time: '14:00', capacity: 60, price: 10, description: 'Jornada de airsoft organizada en Terradillos 2.0.', short_description: 'Tres modos, dos bandos y una mañana para disfrutar.', game_mode_ids: [] as number[], status: 'DRAFT', story: '', briefing: '', objectives: '', specific_rules: '', phases: '', documents: '', registration_deadline: '', cancellation_deadline: '', support_limit: 2, dmr_limit: 2, sniper_limit: 1 })

onMounted(async () => {
  if (!auth.isAuthenticated) { await navigateTo('/login?redirect=/admin/matches'); return }
  if (!auth.isOrganizer) { await navigateTo('/account'); return }
  await load()
})

async function load() {
  try { [matches.value, modes.value] = await Promise.all([apiFetch<Match[]>('/admin/matches'), apiFetch<GameMode[]>('/game-modes')]) }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { loading.value = false }
}

function openCreate() {
  const defaults = ['Mata Mata', 'Baja Confirmada', 'Demolición'].map(name => modes.value.find(mode => mode.name === name)?.id).filter((id): id is number => Boolean(id))
  editingId.value = null
  Object.assign(form, { title: 'Partida Terradillos', type: 'STANDARD', date: '2026-09-27', field_open_time: '08:30', chrono_start_time: '09:15', briefing_time: '09:45', start_time: '10:00', expected_end_time: '14:00', capacity: 60, price: 10, description: 'Jornada de airsoft organizada en Terradillos 2.0.', short_description: 'Tres modos, dos bandos y una mañana para disfrutar.', game_mode_ids: defaults, status: 'DRAFT', story: '', briefing: '', objectives: '', specific_rules: '', phases: '', documents: '', registration_deadline: '', cancellation_deadline: '', support_limit: 2, dmr_limit: 2, sniper_limit: 1 })
  modalOpen.value = true; error.value = ''
}

function openEdit(match: Match) {
  const quota = (role: string, fallback: number) => match.role_quotas.find(item => item.role === role)?.limit ?? fallback
  editingId.value = match.id
  Object.assign(form, {
    title: match.title, type: match.type, date: match.date, field_open_time: match.field_open_time,
    chrono_start_time: match.chrono_start_time, briefing_time: match.briefing_time, start_time: match.start_time,
    expected_end_time: match.expected_end_time, capacity: match.capacity, price: match.price,
    description: match.description, short_description: match.short_description,
    game_mode_ids: match.modes.map(mode => mode.id), status: match.status,
    story: match.story || '', briefing: match.briefing || '', objectives: match.objectives || '', phases: match.phases || '', documents: match.documents || '',
    specific_rules: match.specific_rules || '', registration_deadline: match.registration_deadline.slice(0, 16),
    cancellation_deadline: match.cancellation_deadline.slice(0, 16), support_limit: quota('APOYO', 2),
    dmr_limit: quota('DMR', 2), sniper_limit: quota('SNIPER', 1),
  })
  modalOpen.value = true; error.value = ''
}

watch(() => form.type, (type) => { if (!editingId.value) form.price = type === 'SCRIPTED' ? 15 : 10 })

async function saveMatch() {
  busyId.value = -1; error.value = ''
  try {
    const path = editingId.value ? `/admin/matches/${editingId.value}` : '/admin/matches'
    const body = { ...form, registration_deadline: form.registration_deadline || null, cancellation_deadline: form.cancellation_deadline || null }
    await apiFetch(path, { method: editingId.value ? 'PUT' : 'POST', body })
    modalOpen.value = false; await load()
  }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { busyId.value = null }
}

async function duplicate(match: Match) {
  busyId.value = match.id; error.value = ''
  try { await apiFetch(`/admin/matches/${match.id}/duplicate`, { method: 'POST' }); await load() }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { busyId.value = null }
}

async function setStatus(match: Match, status: string) {
  if (status === 'CANCELLED' && !window.confirm(`¿Cancelar ${match.title}? La partida dejará de admitir inscripciones.`)) return
  busyId.value = match.id; error.value = ''
  try { await apiFetch(`/admin/matches/${match.id}/status`, { method: 'PATCH', body: { status } }); await load() }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { busyId.value = null }
}
</script>

<template>
  <main class="matches-admin">
    <header class="admin-heading"><div><span class="eyebrow">Organización</span><h1>Gestión de partidas</h1><p>Crea, publica y duplica jornadas sin repetir trabajo.</p></div><button type="button" class="button button--primary" @click="openCreate"><UIcon name="i-lucide-plus" />Crear partida</button></header>
    <p v-if="error && !modalOpen" class="page-error">{{ error }}</p>
    <div v-if="loading" class="feedback">Cargando partidas…</div>
    <section v-else class="admin-match-list">
      <article v-for="match in matches" :key="match.id">
        <div class="date-box"><strong>{{ new Date(`${match.date}T12:00:00`).getDate() }}</strong><span>{{ formatDate(match.date,{ month:'short',year:'numeric' }) }}</span></div>
        <div class="match-info"><div><span :class="[`type type--${match.type.toLowerCase()}`]">{{ match.type === 'SCRIPTED' ? 'Guionizada' : 'Estándar' }}</span><span :class="[`status status--${match.status.toLowerCase()}`]">{{ match.status }}</span></div><h2>{{ match.title }}</h2><p>{{ match.field.name }} · {{ match.start_time }} · {{ match.registered }}/{{ match.capacity }} inscritos · {{ formatMoney(match.price) }}</p><div class="mode-line"><span v-for="mode in match.modes" :key="mode.id">{{ mode.order }}. {{ mode.name }}</span></div></div>
        <div class="match-actions"><NuxtLink :to="`/admin/matches/${match.id}/checkin`" class="primary-action"><UIcon name="i-lucide-user-check" />Abrir control</NuxtLink><NuxtLink :to="`/admin/operations?match=${match.id}`"><UIcon name="i-lucide-list-checks" />Operación</NuxtLink><button type="button" :disabled="busyId === match.id" @click="openEdit(match)"><UIcon name="i-lucide-pencil" />Editar</button><button type="button" :disabled="busyId === match.id" @click="duplicate(match)"><UIcon name="i-lucide-copy" />Duplicar</button><button v-if="match.status === 'DRAFT'" type="button" :disabled="busyId === match.id" @click="setStatus(match,'PUBLISHED')">Publicar</button><button v-if="['DRAFT','PUBLISHED'].includes(match.status)" type="button" :disabled="busyId === match.id" @click="setStatus(match,'REGISTRATION_OPEN')">Abrir inscripción</button><button v-if="match.status === 'REGISTRATION_OPEN'" type="button" :disabled="busyId === match.id" @click="setStatus(match,'PUBLISHED')">Cerrar inscripción</button><button v-if="!['CANCELLED','FINISHED'].includes(match.status)" type="button" class="danger-action" :disabled="busyId === match.id" @click="setStatus(match,'CANCELLED')">Cancelar partida</button></div>
      </article>
    </section>

    <div v-if="modalOpen" class="modal-backdrop" @click.self="modalOpen=false">
      <form class="match-modal" @submit.prevent="saveMatch">
        <header><div><span>{{ editingId ? 'Configuración' : 'Nueva jornada' }}</span><h2>{{ editingId ? 'Editar partida' : 'Crear partida' }}</h2></div><button type="button" aria-label="Cerrar" @click="modalOpen=false"><UIcon name="i-lucide-x" /></button></header>
        <div class="form-body">
          <div class="type-picker"><button type="button" :class="{ selected: form.type === 'STANDARD' }" @click="form.type='STANDARD'"><strong>Partida estándar</strong><span>10 € · tres modos</span></button><button type="button" :class="{ selected: form.type === 'SCRIPTED' }" @click="form.type='SCRIPTED'"><strong>Partida guionizada</strong><span>15 € · narrativa y objetivos</span></button></div>
          <div class="form-grid"><label class="span-2">Título<input v-model="form.title" required minlength="3"></label><label>Fecha<input v-model="form.date" type="date" required></label><label>Capacidad<input v-model.number="form.capacity" type="number" min="1" max="500" required></label><label>Apertura del campo<input v-model="form.field_open_time" type="time" required></label><label>Inicio de crono<input v-model="form.chrono_start_time" type="time" required></label><label>Briefing<input v-model="form.briefing_time" type="time" required></label><label>Comienzo de juego<input v-model="form.start_time" type="time" required></label><label>Fin previsto<input v-model="form.expected_end_time" type="time" required></label><label>Campo<input value="Terradillos 2.0" disabled></label><label>Precio<input v-model.number="form.price" type="number" min="0" step="1" required></label><label>Límite de inscripción<input v-model="form.registration_deadline" type="datetime-local"></label><label>Límite de cancelación<input v-model="form.cancellation_deadline" type="datetime-local"></label><label>Estado<select v-model="form.status"><option value="DRAFT">Borrador</option><option value="PUBLISHED">Publicada</option><option value="REGISTRATION_OPEN">Inscripción abierta</option><option value="FULL">Completa</option><option value="FINISHED">Finalizada</option><option value="CANCELLED">Cancelada</option></select></label><label class="span-2">Descripción breve<input v-model="form.short_description" maxlength="300"></label><label class="span-2">Descripción<textarea v-model="form.description" rows="3" /></label></div>
          <fieldset><legend>Modos de la jornada</legend><div class="mode-selectors"><label v-for="index in 3" :key="index"><span>{{ index }}</span><select v-model.number="form.game_mode_ids[index-1]" required :disabled="index === 1"><option v-for="mode in modes" :key="mode.id" :value="mode.id">{{ mode.name }}</option></select></label></div><p>Mata Mata queda fijado por defecto como calentamiento.</p></fieldset>
          <div v-if="form.type === 'SCRIPTED'" class="form-grid scripted-fields"><label class="span-2">Historia<textarea v-model="form.story" rows="3" /></label><label>Briefing<textarea v-model="form.briefing" rows="3" /></label><label>Objetivos<textarea v-model="form.objectives" rows="3" /></label><label>Fases <small>Separadas por |</small><textarea v-model="form.phases" rows="3" /></label><label>Documentos <small>Separados por |</small><textarea v-model="form.documents" rows="3" /></label><label class="span-2">Reglas específicas<textarea v-model="form.specific_rules" rows="3" /></label></div>
          <fieldset><legend>Plazas especiales por bando</legend><div class="quota-fields"><label>Apoyo<input v-model.number="form.support_limit" type="number" min="0" max="50"></label><label>DMR<input v-model.number="form.dmr_limit" type="number" min="0" max="50"></label><label>Sniper<input v-model.number="form.sniper_limit" type="number" min="0" max="50"></label></div><p>Los cupos se aplican por separado al Bando Boscoso y al Bando Árido.</p></fieldset>
        </div>
        <p v-if="error" class="modal-error">{{ error }}</p><footer><button type="button" class="button button--ghost" @click="modalOpen=false">Cerrar</button><button type="submit" class="button button--primary" :disabled="busyId === -1">{{ busyId === -1 ? 'Guardando…' : editingId ? 'Guardar cambios' : 'Crear partida' }}</button></footer>
      </form>
    </div>
  </main>
</template>

<style scoped>
.matches-admin { min-height: calc(100vh - 84px); padding: clamp(28px,4vw,58px); }.admin-heading { display: flex; align-items: end; justify-content: space-between; gap: 30px; margin-bottom: 35px; }.admin-heading h1 { margin: 15px 0 7px; font-family: var(--display); font-size: clamp(3.5rem,7vw,6rem); font-weight: 720; letter-spacing: -.03em; line-height: .85; text-transform: uppercase; }.admin-heading p { margin: 0; color: #7e8989; }.admin-heading .button { min-height: 54px; }.feedback { min-height: 60vh; display: grid; place-items: center; color: #8b9494; }.page-error { border: 1px solid rgba(198,107,93,.3); background: rgba(198,107,93,.06); padding: 14px; color: #e1a198; }.admin-match-list { display: grid; gap: 10px; }.admin-match-list > article { display: grid; grid-template-columns: 90px 1fr 210px; gap: 22px; border: 1px solid var(--line); background: #101618; padding: 20px; }.date-box { display: grid; place-content: center; justify-items: center; border-right: 1px solid var(--line); padding-right: 20px; }.date-box strong { font-family: var(--display); font-size: 3rem; line-height: 1; }.date-box span { color: var(--olive-bright); font-size: .54rem; font-weight: 700; text-transform: uppercase; }.match-info > div:first-child { display: flex; gap: 7px; }.type,.status { border: 1px solid var(--line); padding: 4px 6px; color: #929b9b; font-size: .48rem; font-weight: 700; text-transform: uppercase; }.type--scripted { color: var(--khaki); }.status--registration_open { color: var(--olive-bright); }.status--draft { color: #768080; }.match-info h2 { margin: 9px 0 5px; font-family: var(--display); font-size: 1.8rem; text-transform: uppercase; }.match-info > p { margin: 0; color: #737e7e; font-size: .62rem; }.mode-line { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 14px; }.mode-line span { border: 1px solid var(--line); padding: 5px 7px; color: #919999; font-size: .54rem; }.match-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; align-content: center; }.match-actions a,.match-actions button { min-height: 42px; display: flex; align-items: center; justify-content: center; gap: 7px; border: 1px solid var(--line); background: #151d20; color: #aab1af; font-size: .56rem; }.match-actions .primary-action { grid-column: 1 / -1; border-color: rgba(167,182,138,.4); background: rgba(135,147,107,.11); color: var(--olive-bright); }.modal-backdrop { position: fixed; z-index: 100; inset: 0; display: grid; overflow-y: auto; place-items: center; background: rgba(3,5,6,.85); padding: 20px; backdrop-filter: blur(8px); }.match-modal { width: min(100%,800px); margin: auto; border: 1px solid var(--line-strong); background: #111719; }.match-modal > header { display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--line); padding: 20px 24px; }.match-modal header span { color: var(--olive-bright); font-size: .54rem; font-weight: 700; text-transform: uppercase; }.match-modal h2 { margin: 6px 0 0; font-family: var(--display); font-size: 2rem; text-transform: uppercase; }.match-modal header button { width: 42px; height: 42px; border: 1px solid var(--line); background: transparent; color: var(--paper); }.form-body { display: grid; gap: 22px; max-height: 70vh; overflow-y: auto; padding: 22px 24px; }.type-picker { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; }.type-picker button { min-height: 85px; display: grid; justify-items: start; align-content: center; gap: 5px; border: 1px solid var(--line); background: #0d1315; padding: 15px; color: var(--paper); }.type-picker button.selected { border-color: var(--olive-bright); background: rgba(135,147,107,.09); }.type-picker strong { font-family: var(--display); font-size: 1.25rem; text-transform: uppercase; }.type-picker span { color: #747f7f; font-size: .6rem; }.form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; }.form-grid label { display: grid; gap: 7px; color: #a5acab; font-size: .63rem; }.span-2 { grid-column: 1 / -1; }.form-grid input,.form-grid textarea,.mode-selectors select { width: 100%; min-height: 47px; border: 1px solid var(--line-strong); border-radius: 0; outline: 0; background: #0b1012; padding: 0 12px; color: var(--paper); }.form-grid textarea { padding-block: 11px; }.form-grid input:focus,.form-grid textarea:focus,.mode-selectors select:focus { border-color: var(--olive-bright); }.form-grid input:disabled { color: #768080; }.match-modal fieldset { border: 1px solid var(--line); padding: 15px; }.match-modal legend { padding: 0 8px; color: var(--olive-bright); font-size: .6rem; font-weight: 700; text-transform: uppercase; }.mode-selectors { display: grid; gap: 8px; }.mode-selectors label { display: grid; grid-template-columns: 36px 1fr; align-items: center; }.mode-selectors label > span { display: grid; width: 36px; height: 47px; place-items: center; border: 1px solid var(--line); color: var(--olive-bright); }.match-modal fieldset > p { margin: 10px 0 0 36px; color: #707a7a; font-size: .57rem; }.role-defaults { border: 1px solid var(--line); background: #0d1315; padding: 15px; }.role-defaults span { color: #747f7f; font-size: .57rem; text-transform: uppercase; }.role-defaults strong { display: block; margin-top: 7px; }.role-defaults p { margin: 6px 0 0; color: #737e7e; font-size: .6rem; }.publish-check { display: grid; grid-template-columns: auto 1fr; align-items: center; gap: 12px; }.publish-check input { width: 23px; height: 23px; accent-color: var(--olive-bright); }.publish-check span { display: grid; gap: 4px; }.publish-check strong { font-size: .68rem; }.publish-check small { color: #707a7a; font-size: .56rem; }.match-modal > footer { display: flex; justify-content: flex-end; gap: 9px; border-top: 1px solid var(--line); padding: 14px 24px; }.modal-error { margin: 0 24px 12px; color: #e1a198; font-size: .65rem; }
@media (max-width: 900px) { .admin-match-list > article { grid-template-columns: 70px 1fr; }.match-actions { grid-column: 1 / -1; grid-template-columns: repeat(4,1fr); }.match-actions .primary-action { grid-column: auto; } }
@media (max-width: 650px) { .matches-admin { padding: 28px 14px 90px; }.admin-heading { align-items: stretch; flex-direction: column; }.admin-heading .button { width: 100%; }.admin-match-list > article { grid-template-columns: 55px 1fr; gap: 12px; padding: 14px; }.date-box { padding-right: 12px; }.date-box strong { font-size: 2.3rem; }.match-actions { grid-template-columns: 1fr 1fr; }.match-actions .primary-action { grid-column: 1 / -1; min-height: 50px; }.form-grid,.type-picker { grid-template-columns: 1fr; }.span-2 { grid-column: auto; }.match-modal > footer { display: grid; grid-template-columns: 1fr 1fr; } }
.match-actions .danger-action { border-color: rgba(198,107,93,.28); color: #d99991; }
.form-grid select { width: 100%; min-height: 47px; border: 1px solid var(--line-strong); border-radius: 0; outline: 0; background: #0b1012; padding: 0 12px; color: var(--paper); }
.form-grid select:focus { border-color: var(--olive-bright); }
.quota-fields { display: grid; grid-template-columns: repeat(3,1fr); gap: 10px; }
.quota-fields label { display: grid; gap: 7px; color: #a5acab; font-size: .6rem; }
.quota-fields input { width: 100%; min-height: 47px; border: 1px solid var(--line-strong); background: #0b1012; padding: 0 12px; color: var(--paper); }
@media (max-width: 650px) { .quota-fields { grid-template-columns: 1fr; } }
</style>
