<script setup lang="ts">
import type { Registration } from '~/types/platform'

definePageMeta({ layout: 'dashboard' })
const route = useRoute()
const auth = useAuthStore()
const { apiFetch } = useApi()
const registration = ref<Registration | null>(null)
const loading = ref(true)
const error = ref('')
const cancelOpen = ref(false)
const cancelling = ref(false)
const justCreated = computed(() => route.query.created === '1')

onMounted(async () => {
  if (!auth.isAuthenticated) {
    await navigateTo(`/login?redirect=${encodeURIComponent(route.fullPath)}`)
    return
  }
  await load()
})

async function load() {
  try {
    registration.value = await apiFetch<Registration>(`/registrations/${String(route.params.id)}`)
  }
  catch (reason) {
    error.value = apiErrorMessage(reason)
  }
  finally {
    loading.value = false
  }
}

async function cancelRegistration() {
  if (!registration.value)
    return
  cancelling.value = true
  try {
    registration.value = await apiFetch<Registration>(`/registrations/${registration.value.id}/cancel`, { method: 'POST' })
    cancelOpen.value = false
  }
  catch (reason) {
    error.value = apiErrorMessage(reason)
  }
  finally {
    cancelling.value = false
  }
}

const cancellationLate = computed(() => registration.value ? new Date() > new Date(registration.value.match.cancellation_deadline) : false)
</script>

<template>
  <main class="registration-page">
    <div v-if="loading" class="feedback">Cargando inscripción…</div>
    <div v-else-if="!registration" class="feedback">{{ error }}</div>
    <template v-else>
      <div v-if="justCreated" class="success-banner"><UIcon name="i-lucide-circle-check" /><div><strong>Tu plaza está confirmada</strong><span>Hemos guardado tu inscripción. Te esperamos en Terradillos 2.0.</span></div></div>
      <NuxtLink to="/account" class="back-link"><UIcon name="i-lucide-arrow-left" />Volver a mi cuenta</NuxtLink>
      <header class="registration-header"><div><span :class="`state state--${registration.status.toLowerCase()}`">{{ statusLabel(registration.status) }}</span><h1>{{ registration.match.title }}</h1><p>{{ formatDate(registration.match.date) }} · Terradillos 2.0</p></div><div class="registration-total"><span>Total en el campo</span><strong>{{ formatMoney(registration.total) }}</strong><small>{{ statusLabel(registration.payment_status) }}</small></div></header>
      <section class="registration-grid">
        <article class="details-card"><header><span>Tu inscripción</span><UIcon name="i-lucide-clipboard-check" /></header><dl><div><dt>Alias</dt><dd>{{ registration.user?.alias || auth.user?.alias }}</dd></div><div><dt>Equipo</dt><dd>{{ registration.team.name }}</dd></div><div><dt>Uniformidad</dt><dd>{{ registration.camouflage.name }}</dd></div><div><dt>Rol</dt><dd>{{ roleLabel(registration.role) }}</dd></div><div><dt>Réplica</dt><dd>{{ registration.replica?.model || 'Sin especificar' }}</dd></div><div><dt>Alquiler</dt><dd>{{ registration.rental ? `${registration.rental.platform.name} · ${statusLabel(registration.rental_status)}` : 'No' }}</dd></div></dl></article>
        <article class="cash-card"><UIcon name="i-lucide-wallet-cards" /><span>Pago en efectivo</span><h2>{{ formatMoney(registration.total) }}</h2><p>El pago se realiza en efectivo al llegar a Terradillos 2.0.</p><dl><div><dt>Partida</dt><dd>{{ formatMoney(registration.match.price) }}</dd></div><div v-if="registration.rental"><dt>Alquiler</dt><dd>20 €</dd></div><div><dt>Estado</dt><dd>{{ statusLabel(registration.payment_status) }}</dd></div></dl></article>
      </section>
      <section v-if="registration.rental" class="rental-card"><UIcon name="i-lucide-package-check" /><div><span>Solicitud de alquiler</span><h2>{{ registration.rental.platform.name }}</h2><p><strong>{{ registration.rental.status === 'PENDING_VALIDATION' ? 'Pendiente de validación' : statusLabel(registration.rental.status) }}</strong>. La organización contactará contigo si necesita verificar documentación. No almacenamos imágenes ni datos de DNI.</p></div><a href="mailto:organizer@iberianops.demo" class="button button--ghost">Contactar con organización</a></section>
      <section class="arrival-card"><div><span>Cuándo y dónde</span><h2>{{ formatDate(registration.match.date) }}</h2><p>Recepción desde las 08:30 · Inicio a las {{ registration.match.start_time }} · {{ registration.match.field_name }}, {{ registration.match.field_locality }}</p><small v-if="registration.match.arrival_instructions">{{ registration.match.arrival_instructions }}</small></div><div class="arrival-actions"><a v-if="registration.match.google_maps_url" :href="registration.match.google_maps_url" target="_blank" rel="noopener" class="button button--primary">Cómo llegar <UIcon name="i-lucide-navigation" /></a><NuxtLink :to="`/eventos/${registration.match.slug}`" class="button button--ghost">Ver información</NuxtLink></div></section>
      <section v-if="['REGISTERED', 'PRESENT'].includes(registration.status)" class="cancel-zone"><div><span>Si finalmente no puedes venir</span><h2>Libera tu plaza para otro jugador</h2><p>El plazo sin incidencia termina el {{ new Date(registration.match.cancellation_deadline).toLocaleString('es-ES', { dateStyle: 'medium', timeStyle: 'short' }) }}.</p></div><button type="button" class="button cancel-button" @click="cancelOpen = true">No podré asistir</button></section>
      <section v-else-if="registration.status === 'LATE_CANCELLATION'" class="late-note"><UIcon name="i-lucide-circle-alert" /><div><strong>Has cancelado fuera del plazo establecido.</strong><p>La incidencia ha quedado registrada para que la organización pueda revisarla.</p></div></section>
      <section v-if="registration.audit.length" class="audit"><span>Historial administrativo</span><div v-for="entry in registration.audit" :key="entry.id"><UIcon name="i-lucide-rotate-ccw-clock" /><p><strong>{{ entry.detail }}</strong><small>Por {{ entry.actor_email }} · {{ new Date(entry.created_at).toLocaleString('es-ES') }}</small></p></div></section>
    </template>
    <div v-if="cancelOpen" class="modal-backdrop" @click.self="cancelOpen = false"><div class="confirm-modal" role="dialog" aria-modal="true" aria-labelledby="cancel-title"><UIcon :name="cancellationLate ? 'i-lucide-circle-alert' : 'i-lucide-calendar-x'" /><h2 id="cancel-title">¿Confirmas que no podrás asistir?</h2><p v-if="cancellationLate">Estás fuera del plazo de cancelación. Se registrará una incidencia de cancelación tardía.</p><p v-else>Tu plaza quedará libre y no se generará ninguna advertencia.</p><div><button type="button" class="button button--ghost" @click="cancelOpen = false">Volver</button><button type="button" class="button cancel-button" :disabled="cancelling" @click="cancelRegistration">{{ cancelling ? 'Cancelando…' : 'Sí, cancelar mi plaza' }}</button></div></div></div>
  </main>
</template>

<style scoped>
.registration-page { min-height: calc(100vh - 84px); padding: clamp(28px,4vw,58px); }.feedback { min-height: 65vh; display: grid; place-items: center; color: #8d9696; }.success-banner { display: grid; grid-template-columns: auto 1fr; gap: 14px; margin-bottom: 25px; border: 1px solid rgba(144,167,121,.35); background: rgba(144,167,121,.08); padding: 18px; }.success-banner svg { width: 27px; height: 27px; color: var(--success); }.success-banner div { display: grid; gap: 5px; }.success-banner strong { color: #bed0ad; }.success-banner span { color: #899292; font-size: .72rem; }.back-link { display: inline-flex; align-items: center; gap: 8px; margin-bottom: 30px; color: #8d9696; font-size: .67rem; }.registration-header { display: flex; align-items: end; justify-content: space-between; gap: 30px; margin-bottom: 32px; }.state { color: var(--olive-bright); font-size: .58rem; font-weight: 750; letter-spacing: .11em; text-transform: uppercase; }.state--late_cancellation,.state--no_show { color: var(--warning); }.state--cancelled_on_time { color: #829092; }.registration-header h1 { max-width: 850px; margin: 12px 0 8px; font-family: var(--display); font-size: clamp(3.2rem,6.4vw,5.7rem); font-weight: 720; letter-spacing: -.03em; line-height: .85; text-transform: uppercase; }.registration-header p { margin: 0; color: #7f8989; }.registration-total { display: grid; flex: none; justify-items: end; }.registration-total span { color: #6f7a7a; font-size: .56rem; text-transform: uppercase; }.registration-total strong { font-family: var(--display); font-size: 3rem; }.registration-total small { color: var(--warning); }.registration-grid { display: grid; grid-template-columns: 1.15fr .85fr; gap: 16px; }.details-card,.cash-card,.rental-card,.arrival-card { border: 1px solid var(--line); background: #101618; }.details-card header { display: flex; min-height: 80px; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--line); padding: 0 23px; }.details-card header span,.arrival-card span,.rental-card span { color: #6e7979; font-size: .56rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }.details-card header svg { color: var(--olive-bright); }.details-card dl { margin: 0; }.details-card dl div { display: flex; justify-content: space-between; gap: 25px; border-bottom: 1px solid var(--line); padding: 14px 23px; }.details-card dl div:last-child { border: 0; }.details-card dt { color: #737e7e; font-size: .65rem; }.details-card dd { margin: 0; font-size: .68rem; text-align: right; }.cash-card { display: grid; align-content: start; padding: 27px; }.cash-card > svg { width: 32px; height: 32px; color: var(--olive-bright); }.cash-card > span { margin-top: 25px; color: var(--olive-bright); font-size: .59rem; font-weight: 750; letter-spacing: .1em; text-transform: uppercase; }.cash-card h2 { margin: 8px 0; font-family: var(--display); font-size: 4rem; }.cash-card > p { margin: 0; color: #8c9595; font-size: .72rem; line-height: 1.6; }.cash-card dl { margin: 25px 0 0; border-top: 1px solid var(--line); }.cash-card dl div { display: flex; justify-content: space-between; border-bottom: 1px solid var(--line); padding: 11px 0; }.cash-card dt { color: #737e7e; font-size: .62rem; }.cash-card dd { margin: 0; font-size: .65rem; }.rental-card,.arrival-card { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 20px; margin-top: 16px; padding: 23px; }.rental-card > svg { width: 31px; height: 31px; color: var(--olive-bright); }.rental-card h2,.arrival-card h2 { margin: 7px 0; font-family: var(--display); font-size: 1.7rem; text-transform: uppercase; }.rental-card p,.arrival-card p { margin: 0; color: #858f8f; font-size: .69rem; line-height: 1.5; }.rental-card p strong { color: var(--warning); }.arrival-card { grid-template-columns: 1fr auto; }.cancel-zone { display: flex; align-items: center; justify-content: space-between; gap: 30px; margin-top: 42px; border: 1px solid rgba(198,107,93,.25); background: rgba(198,107,93,.05); padding: 25px; }.cancel-zone span { color: #b87e74; font-size: .56rem; text-transform: uppercase; }.cancel-zone h2 { margin: 7px 0; font-family: var(--display); font-size: 1.8rem; text-transform: uppercase; }.cancel-zone p { margin: 0; color: #838d8d; font-size: .68rem; }.cancel-button { border: 1px solid rgba(198,107,93,.55); background: rgba(198,107,93,.12); color: #efb0a7; }.late-note { display: grid; grid-template-columns: auto 1fr; gap: 15px; margin-top: 24px; border: 1px solid rgba(208,167,95,.3); background: rgba(208,167,95,.06); padding: 20px; }.late-note svg { color: var(--warning); }.late-note strong { color: #dfc48e; }.late-note p { margin: 6px 0 0; color: #8a9494; font-size: .7rem; }.audit { margin-top: 42px; border: 1px solid var(--line); background: #101618; }.audit > span { display: block; border-bottom: 1px solid var(--line); padding: 15px 20px; color: #6f7a7a; font-size: .55rem; text-transform: uppercase; }.audit > div { display: grid; grid-template-columns: auto 1fr; gap: 12px; border-bottom: 1px solid var(--line); padding: 14px 20px; }.audit svg { color: var(--olive-bright); }.audit p { display: grid; gap: 4px; margin: 0; }.audit strong { font-size: .66rem; }.audit small { color: #707a7a; font-size: .55rem; }.modal-backdrop { position: fixed; z-index: 100; inset: 0; display: grid; place-items: center; background: rgba(3,5,6,.82); padding: 18px; backdrop-filter: blur(8px); }.confirm-modal { width: min(100%,500px); border: 1px solid var(--line-strong); background: #111719; padding: 30px; text-align: center; }.confirm-modal > svg { width: 38px; height: 38px; color: var(--warning); }.confirm-modal h2 { margin: 18px 0 10px; font-family: var(--display); font-size: 2.2rem; text-transform: uppercase; }.confirm-modal p { color: #8a9494; line-height: 1.6; }.confirm-modal > div { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 24px; }
.arrival-card small { display: block; max-width: 760px; margin-top: 9px; color: #a8b0ae; line-height: 1.5; }.arrival-actions { display: flex; gap: 9px; }
@media (max-width: 820px) { .registration-grid { grid-template-columns: 1fr; }.registration-header { align-items: flex-start; flex-direction: column; }.registration-total { justify-items: start; }.rental-card { grid-template-columns: auto 1fr; }.rental-card .button { grid-column: 1 / -1; width: 100%; } }
@media (max-width: 600px) { .registration-page { padding: 28px 14px 90px; }.arrival-card,.cancel-zone { align-items: stretch; flex-direction: column; display: flex; }.arrival-actions { display: grid; }.arrival-card .button,.cancel-zone .button { width: 100%; }.confirm-modal > div { grid-template-columns: 1fr; } }
</style>
