<script setup lang="ts">
import type { Camouflage, Match, Registration, RentalPlatform, Replica, RoleRule } from '~/types/platform'

const route = useRoute()
const auth = useAuthStore()
const { apiFetch } = useApi()
const match = ref<Match | null>(null)
const camouflages = ref<Camouflage[]>([])
const replicas = ref<Replica[]>([])
const rentalPlatforms = ref<RentalPlatform[]>([])
const roleRules = ref<RoleRule[]>([])
const step = ref(0)
const busy = ref(false)
const error = ref('')
const selectedCamouflageId = ref<number | null>(null)
const selectedTeamId = ref<number | null>(null)
const selectedRole = ref('FUSILERO')
const selectedReplicaId = ref<number | null>(null)
const rentalNeeded = ref(false)
const selectedRentalPlatformId = ref<number | null>(null)
const rentalBirthDate = ref('')
const rentalNotes = ref('')

const steps = ['Tus datos', 'Uniformidad', 'Bando recomendado', 'Rol', 'Réplica', 'Alquiler', 'Confirmar']
const selectedCamouflage = computed(() => camouflages.value.find(item => item.id === selectedCamouflageId.value))
const selectedTeam = computed(() => match.value?.teams.find(item => item.id === selectedTeamId.value))
const selectedReplica = computed(() => replicas.value.find(item => item.id === selectedReplicaId.value))
const selectedRentalPlatform = computed(() => rentalPlatforms.value.find(item => item.id === selectedRentalPlatformId.value))
const total = computed(() => (match.value?.price || 0) + (rentalNeeded.value ? 20 : 0))
const selectedRule = computed(() => roleRules.value.find(item => item.role === selectedRole.value))
const isFull = computed(() => match.value?.status === 'FULL' || match.value?.available === 0)

onMounted(async () => {
  if (!auth.isAuthenticated) {
    await navigateTo(`/login?redirect=${encodeURIComponent(route.fullPath)}`)
    return
  }
  try {
    const [matchData, camouflageData, replicaData, rentalData, rulesData] = await Promise.all([
      apiFetch<Match>(`/matches/${String(route.params.slug)}`),
      apiFetch<Camouflage[]>('/camouflages'),
      apiFetch<Replica[]>('/replicas'),
      apiFetch<RentalPlatform[]>('/rentals/platforms'),
      apiFetch<RoleRule[]>('/role-rules'),
    ])
    match.value = matchData
    camouflages.value = camouflageData
    replicas.value = replicaData
    rentalPlatforms.value = rentalData
    roleRules.value = rulesData
    selectedReplicaId.value = replicaData.find(item => item.primary)?.id || replicaData[0]?.id || null
  }
  catch (reason) {
    error.value = apiErrorMessage(reason)
  }
})

watch(selectedCamouflage, (camouflage) => {
  if (camouflage)
    selectedTeamId.value = camouflage.recommended_team.id
  selectedRole.value = 'FUSILERO'
})

const quotaFor = (role: string) => match.value?.role_quotas.find(quota => quota.team_id === selectedTeamId.value && quota.role === role)
const roleAvailable = (role: string) => role === 'FUSILERO' || (quotaFor(role)?.available || 0) > 0

function canContinue() {
  if (step.value === 1)
    return Boolean(selectedCamouflageId.value)
  if (step.value === 3)
    return Boolean(selectedRole.value && roleAvailable(selectedRole.value))
  if (step.value === 5)
    return !rentalNeeded.value || Boolean(selectedRentalPlatformId.value)
  return true
}

function replicaCompatibility(replica: Replica) {
  if (replica.power_joules == null || !selectedRule.value)
    return 'Añade los julios para obtener una orientación.'
  return replica.power_joules <= selectedRule.value.max_joules
    ? selectedRole.value === 'FUSILERO' ? 'Compatible con Fusilero según la configuración registrada.' : `Dentro del límite ${roleLabel(selectedRole.value)}.`
    : `Supera el límite orientativo de ${selectedRule.value.max_joules.toLocaleString('es-ES')} J.`
}

function next() {
  error.value = ''
  if (!canContinue()) {
    error.value = step.value === 1 ? 'Selecciona la uniformidad que vas a utilizar.' : 'Completa esta elección para continuar.'
    return
  }
  step.value = Math.min(step.value + 1, steps.length - 1)
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

async function submit() {
  if (!match.value || !selectedCamouflageId.value || !selectedTeamId.value)
    return
  busy.value = true
  error.value = ''
  try {
    const endpoint = isFull.value ? `/matches/${match.value.id}/waitlist` : `/matches/${match.value.id}/registrations`
    const registration = await apiFetch<Registration | { id: number }>(endpoint, {
      method: 'POST',
      body: {
        camouflage_id: selectedCamouflageId.value,
        team_id: selectedTeamId.value,
        role: selectedRole.value,
        replica_id: selectedReplicaId.value,
        rental_needed: rentalNeeded.value,
        rental_platform_id: rentalNeeded.value ? selectedRentalPlatformId.value : null,
        rental_birth_date: rentalBirthDate.value || null,
        rental_notes: rentalNotes.value,
      },
    })
    await navigateTo(isFull.value ? '/account?waitlist=1' : `/account/matches/${registration.id}?created=1`)
  }
  catch (reason) {
    error.value = apiErrorMessage(reason)
  }
  finally {
    busy.value = false
  }
}
</script>

<template>
  <main class="wizard-page">
    <div class="wizard-top">
      <div class="container"><NuxtLink v-if="match" :to="`/eventos/${match.slug}`"><UIcon name="i-lucide-arrow-left" />Volver a la partida</NuxtLink><span>Paso {{ step + 1 }} de {{ steps.length }}</span></div>
      <i><b :style="{ width: `${(step + 1) / steps.length * 100}%` }" /></i>
    </div>
    <div v-if="match" class="container wizard-shell">
      <header class="wizard-heading"><span>{{ steps[step] }}</span><h1 v-if="step === 0">Vamos a apuntarte, {{ auth.user?.alias }}.</h1><h1 v-else-if="step === 1">¿Qué uniformidad vas a utilizar?</h1><h1 v-else-if="step === 2">Este es tu bando recomendado</h1><h1 v-else-if="step === 3">¿Qué rol vas a jugar?</h1><h1 v-else-if="step === 4">¿Qué réplica llevarás?</h1><h1 v-else-if="step === 5">¿Necesitas alquilar equipo?</h1><h1 v-else>Revisa tu inscripción</h1><p v-if="step === 1">Selecciona el patrón principal. La Camopedia te asignará el bando habitual.</p><p v-else-if="step === 2">La organización podrá corregir manualmente esta asignación si fuese necesario.</p><p v-else-if="step === 3">Fusilero siempre está disponible. Las plazas especiales se controlan por bando.</p><p v-else-if="step === 5">El alquiler añade 20 € al precio y debe validarlo la organización.</p></header>

      <section v-if="step === 0" class="basic-card"><span class="alias-avatar">{{ auth.user?.alias.slice(0, 2).toUpperCase() }}</span><div><small>Alias operativo</small><h2>{{ auth.user?.alias }}</h2><p>{{ auth.user?.first_name }} {{ auth.user?.last_name }}</p><p>{{ auth.user?.email }} · {{ auth.user?.phone }}</p></div><NuxtLink to="/account">Editar en mi perfil</NuxtLink></section>

      <section v-else-if="step === 1" class="selection-grid camo-grid">
        <button v-for="camouflage in camouflages" :key="camouflage.id" type="button" :class="['choice-card', `family--${camouflage.family.toLowerCase()}`, { selected: selectedCamouflageId === camouflage.id }]" @click="selectedCamouflageId = camouflage.id"><i /><span><strong>{{ camouflage.name }}</strong><small>{{ camouflage.family }}</small></span><UIcon :name="selectedCamouflageId === camouflage.id ? 'i-lucide-circle-check' : 'i-lucide-chevron-right'" /></button>
      </section>

      <section v-else-if="step === 2" class="side-confirmation"><UIcon name="i-lucide-shield-check" /><span>Has elegido {{ selectedCamouflage?.name }}</span><h2>Te corresponde {{ selectedTeam?.name }}</h2><p>{{ selectedCamouflage?.description }}</p><div><i :class="`side-dot side-dot--${selectedTeam?.slug}`" /><strong>Uniformidad validada</strong><small>La correspondencia queda guardada en tu inscripción.</small></div></section>

      <section v-else-if="step === 3" class="role-grid">
        <button v-for="role in ['FUSILERO', 'APOYO', 'DMR', 'SNIPER']" :key="role" type="button" :disabled="!roleAvailable(role)" :class="['role-card', { selected: selectedRole === role }]" @click="selectedRole = role"><span><strong>{{ roleLabel(role) }}</strong><small>{{ role === 'FUSILERO' ? 'Rol estándar · sin límite' : roleAvailable(role) ? `${quotaFor(role)?.available} ${quotaFor(role)?.available === 1 ? 'plaza disponible' : 'plazas disponibles'}` : `${roleLabel(role)} completo` }}</small></span><UIcon :name="selectedRole === role ? 'i-lucide-circle-check' : 'i-lucide-chevron-right'" /></button>
      </section>

      <section v-else-if="step === 4" class="replica-step">
        <button type="button" :class="['replica-choice', { selected: selectedReplicaId === null }]" @click="selectedReplicaId = null"><span><strong>Decidiré en el campo</strong><small>Puedes continuar sin vincular una réplica.</small></span><UIcon :name="selectedReplicaId === null ? 'i-lucide-circle-check' : 'i-lucide-chevron-right'" /></button>
        <button v-for="replica in replicas" :key="replica.id" type="button" :class="['replica-choice', { selected: selectedReplicaId === replica.id }]" @click="selectedReplicaId = replica.id"><span class="replica-icon"><UIcon name="i-lucide-package" /></span><span><strong>{{ replica.model }}</strong><small>{{ replica.replica_type }} · {{ replica.category }}<b v-if="replica.primary">Principal</b></small><em>{{ replicaCompatibility(replica) }}</em></span><UIcon :name="selectedReplicaId === replica.id ? 'i-lucide-circle-check' : 'i-lucide-chevron-right'" /></button>
        <p class="chrono-warning">La medición oficial del cronógrafo de organización en el campo es la única válida.<template v-if="selectedRule?.secondary_required"> Secundaria obligatoria · distancia mínima {{ selectedRule.minimum_distance_m }} m.</template></p>
        <NuxtLink to="/account/replicas?new=1" class="add-replica"><UIcon name="i-lucide-plus" />Añadir una réplica</NuxtLink>
      </section>

      <section v-else-if="step === 5" class="rental-step">
        <div class="yes-no"><button type="button" :class="{ selected: !rentalNeeded }" @click="rentalNeeded = false"><UIcon name="i-lucide-x" /><strong>No necesito alquiler</strong><small>Solo pagarás el precio de la partida.</small></button><button type="button" :class="{ selected: rentalNeeded }" @click="rentalNeeded = true"><UIcon name="i-lucide-check" /><strong>Sí, necesito equipo</strong><small>Se añadirán 20 € al total.</small></button></div>
        <div v-if="rentalNeeded" class="rental-form"><div class="privacy-note"><UIcon name="i-lucide-shield-check" /><p><strong>La solicitud queda pendiente de validación.</strong> Para completar el alquiler será necesario verificar documentación identificativa con la organización. Esta demo no almacena fotos de DNI ni datos documentales.</p></div><h2>Elige una plataforma</h2><div class="platform-grid"><button v-for="platform in rentalPlatforms" :key="platform.id" type="button" :disabled="platform.status !== 'AVAILABLE' || !platform.configuration_complete" :class="{ selected: selectedRentalPlatformId === platform.id }" @click="selectedRentalPlatformId = platform.id"><img :src="platform.image_url || '/images/rental-kit.png'" alt="Kit de alquiler"><span><strong>{{ platform.name }}</strong><small>{{ platform.configuration_complete ? `${platform.units_available} unidad disponible` : 'Configuración pendiente' }}</small></span><UIcon :name="selectedRentalPlatformId === platform.id ? 'i-lucide-circle-check' : 'i-lucide-chevron-right'" /></button></div><label>Fecha de nacimiento <span>(solo si la organización la necesita)</span><input v-model="rentalBirthDate" type="date"></label><label>Observaciones <textarea v-model="rentalNotes" rows="3" placeholder="Talla, experiencia previa o cualquier duda." /></label></div>
      </section>

      <section v-else class="summary-step">
        <div class="summary-card"><header><div><span>Tu plaza</span><h2>{{ match.title }}</h2><p>{{ formatDate(match.date) }} · {{ match.start_time }} · {{ match.field.name }}</p></div><UIcon name="i-lucide-calendar-days" /></header><dl><div><dt>Jugador</dt><dd>{{ auth.user?.alias }}</dd></div><div><dt>Uniformidad</dt><dd>{{ selectedCamouflage?.name }}</dd></div><div><dt>Bando recomendado</dt><dd>{{ selectedTeam?.name }}</dd></div><div><dt>Rol</dt><dd>{{ roleLabel(selectedRole) }}</dd></div><div><dt>Réplica</dt><dd>{{ selectedReplica?.model || 'Sin especificar' }}</dd></div><div><dt>Alquiler</dt><dd>{{ rentalNeeded ? selectedRentalPlatform?.name : 'No' }}</dd></div></dl></div>
        <div class="payment-summary"><span>Pago en el campo</span><dl><div><dt>Partida</dt><dd>{{ formatMoney(match.price) }}</dd></div><div v-if="rentalNeeded"><dt>Alquiler</dt><dd>+20 €</dd></div><div><dt>Total a pagar</dt><dd>{{ formatMoney(total) }}</dd></div></dl><p><UIcon name="i-lucide-wallet-cards" /><strong>El pago se realiza en efectivo</strong> al llegar a Terradillos 2.0.</p></div>
      </section>

      <p v-if="error" class="form-error"><UIcon name="i-lucide-circle-alert" />{{ error }}</p>
      <footer class="wizard-actions"><button v-if="step > 0" type="button" class="button button--ghost" @click="step--"><UIcon name="i-lucide-arrow-left" />Anterior</button><button v-if="step < steps.length - 1" type="button" class="button button--primary" @click="next">Continuar <UIcon name="i-lucide-arrow-right" /></button><button v-else type="button" class="button button--primary" :disabled="busy" @click="submit">{{ busy ? 'Confirmando…' : isFull ? 'Unirme a la lista de espera' : 'Confirmar mi plaza' }} <UIcon name="i-lucide-check" /></button></footer>
    </div>
    <div v-else class="wizard-loading">{{ error || 'Preparando inscripción…' }}</div>
  </main>
</template>

<style scoped>
.wizard-page { min-height: 100vh; background: radial-gradient(circle at 85% 0, rgba(135,147,107,.12), transparent 30rem), #0b0f10; padding-bottom: 80px; }.wizard-top { position: sticky; z-index: 60; top: 0; border-bottom: 1px solid var(--line); background: rgba(10,14,15,.96); backdrop-filter: blur(18px); }.wizard-top .container { min-height: 64px; display: flex; align-items: center; justify-content: space-between; gap: 20px; }.wizard-top a { display: flex; align-items: center; gap: 8px; color: #9da5a4; font-size: .68rem; }.wizard-top span { color: var(--olive-bright); font-size: .64rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }.wizard-top > i { display: block; height: 3px; background: #263033; }.wizard-top > i b { display: block; height: 100%; background: var(--olive-bright); transition: width 200ms ease; }.wizard-shell { max-width: 860px; padding-top: 64px; }.wizard-heading { margin-bottom: 34px; }.wizard-heading > span { color: var(--olive-bright); font-size: .62rem; font-weight: 750; letter-spacing: .13em; text-transform: uppercase; }.wizard-heading h1 { margin: 15px 0 13px; font-family: var(--display); font-size: clamp(3.1rem, 7vw, 5.5rem); font-weight: 700; letter-spacing: -.03em; line-height: .88; text-transform: uppercase; }.wizard-heading p { max-width: 680px; margin: 0; color: #8e9898; line-height: 1.65; }.basic-card { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 22px; border: 1px solid var(--line); background: #111719; padding: 28px; }.alias-avatar { display: grid; width: 76px; height: 76px; place-items: center; border: 1px solid rgba(167,182,138,.4); background: rgba(135,147,107,.1); color: var(--olive-bright); font-family: var(--display); font-size: 1.7rem; font-weight: 700; }.basic-card small { color: #727d7d; font-size: .55rem; letter-spacing: .09em; text-transform: uppercase; }.basic-card h2 { margin: 5px 0; font-family: var(--display); font-size: 2rem; text-transform: uppercase; }.basic-card p { margin: 3px 0; color: #919a99; font-size: .76rem; }.basic-card a { color: var(--olive-bright); font-size: .64rem; font-weight: 700; text-transform: uppercase; }.selection-grid,.role-grid,.replica-step { display: grid; gap: 10px; }.camo-grid { grid-template-columns: 1fr 1fr; }.choice-card,.role-card,.replica-choice { display: grid; min-height: 82px; grid-template-columns: auto 1fr auto; align-items: center; gap: 15px; border: 1px solid var(--line); background: #111719; padding: 14px 18px; color: var(--paper); text-align: left; }.choice-card:hover,.role-card:hover,.replica-choice:hover { border-color: rgba(167,182,138,.45); }.choice-card.selected,.role-card.selected,.replica-choice.selected { border-color: var(--olive-bright); background: rgba(135,147,107,.1); }.choice-card > i { width: 36px; height: 36px; border-radius: 50%; background: linear-gradient(135deg,#4d5639 0 25%,#28301e 25% 50%,#7f6b4b 50% 75%,#151a16 75%); }.family--arid > i,.family--multicam > i { background: linear-gradient(135deg,#d1bc8b 0 25%,#8a7c55 25% 50%,#b19a6d 50% 75%,#5b6449 75%); }.family--solid > i { background: #766d55; }.choice-card span,.role-card span,.replica-choice span:not(.replica-icon) { display: grid; gap: 5px; }.choice-card small,.role-card small,.replica-choice small { color: #737e7e; font-size: .62rem; }.choice-card > svg,.role-card > svg,.replica-choice > svg { color: var(--olive-bright); }.role-card { min-height: 90px; grid-template-columns: 1fr auto; }.role-card:disabled { cursor: not-allowed; opacity: .48; }.role-card strong { font-family: var(--display); font-size: 1.35rem; text-transform: uppercase; }.replica-choice { grid-template-columns: auto 1fr auto; }.replica-icon { display: grid; width: 42px; height: 42px; place-items: center; border: 1px solid var(--line); background: #161e20; color: var(--olive-bright); }.replica-choice small { display: flex; align-items: center; gap: 8px; }.replica-choice small b { border: 1px solid rgba(167,182,138,.3); padding: 3px 5px; color: var(--olive-bright); font-size: .48rem; text-transform: uppercase; }.add-replica { display: flex; min-height: 52px; align-items: center; justify-content: center; gap: 8px; border: 1px dashed var(--line-strong); color: var(--olive-bright); font-size: .68rem; font-weight: 700; text-transform: uppercase; }.yes-no { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }.yes-no button { min-height: 170px; display: grid; justify-items: start; align-content: center; gap: 12px; border: 1px solid var(--line); background: #111719; padding: 24px; color: var(--paper); text-align: left; }.yes-no button.selected { border-color: var(--olive-bright); background: rgba(135,147,107,.1); }.yes-no svg { width: 28px; height: 28px; color: var(--olive-bright); }.yes-no strong { font-family: var(--display); font-size: 1.5rem; text-transform: uppercase; }.yes-no small { color: #7b8585; line-height: 1.5; }.rental-form { display: grid; gap: 20px; margin-top: 26px; }.privacy-note { display: grid; grid-template-columns: auto 1fr; gap: 14px; border: 1px solid rgba(208,167,95,.35); background: rgba(208,167,95,.07); padding: 18px; }.privacy-note svg { color: var(--warning); }.privacy-note p { margin: 0; color: #9ca3a1; font-size: .72rem; line-height: 1.6; }.privacy-note strong { color: #d8d9d4; }.rental-form h2 { margin: 8px 0 0; font-family: var(--display); font-size: 2rem; text-transform: uppercase; }.platform-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }.platform-grid button { display: grid; grid-template-columns: 70px 1fr auto; align-items: center; gap: 13px; overflow: hidden; border: 1px solid var(--line); background: #111719; padding: 8px; color: var(--paper); text-align: left; }.platform-grid button.selected { border-color: var(--olive-bright); }.platform-grid img { width: 70px; height: 66px; object-fit: cover; }.platform-grid span { display: grid; gap: 5px; }.platform-grid small { color: #748080; font-size: .55rem; }.platform-grid svg { color: var(--olive-bright); }.rental-form label { display: grid; gap: 8px; color: #aab1af; font-size: .7rem; font-weight: 650; }.rental-form label span { color: #6f7979; font-weight: 400; }.rental-form input,.rental-form textarea { width: 100%; border: 1px solid var(--line-strong); border-radius: 0; outline: 0; background: #0d1315; padding: 14px; color: var(--paper); }.rental-form input:focus,.rental-form textarea:focus { border-color: var(--olive-bright); }.summary-step { display: grid; grid-template-columns: 1.15fr .85fr; gap: 16px; }.summary-card,.payment-summary { border: 1px solid var(--line); background: #111719; }.summary-card header { display: flex; justify-content: space-between; gap: 20px; border-bottom: 1px solid var(--line); padding: 22px; }.summary-card header span,.payment-summary > span { color: var(--olive-bright); font-size: .55rem; font-weight: 750; letter-spacing: .11em; text-transform: uppercase; }.summary-card h2 { margin: 8px 0 5px; font-family: var(--display); font-size: 1.7rem; text-transform: uppercase; }.summary-card header p { margin: 0; color: #778181; font-size: .64rem; }.summary-card header svg { color: var(--olive-bright); }.summary-card dl,.payment-summary dl { margin: 0; }.summary-card dl div,.payment-summary dl div { display: flex; justify-content: space-between; gap: 20px; border-bottom: 1px solid var(--line); padding: 13px 22px; }.summary-card dt,.payment-summary dt { color: #727d7d; font-size: .62rem; }.summary-card dd,.payment-summary dd { margin: 0; font-size: .68rem; text-align: right; }.payment-summary { padding-top: 22px; }.payment-summary > span { margin: 0 22px; }.payment-summary dl { margin-top: 14px; border-top: 1px solid var(--line); }.payment-summary dl div:last-child { padding-block: 20px; }.payment-summary dl div:last-child dt { color: var(--paper); font-weight: 700; }.payment-summary dl div:last-child dd { color: var(--olive-bright); font-family: var(--display); font-size: 1.7rem; font-weight: 700; }.payment-summary > p { display: grid; grid-template-columns: auto 1fr; gap: 5px 9px; margin: 20px 22px; color: #879191; font-size: .68rem; line-height: 1.5; }.payment-summary > p svg { grid-row: 1 / 3; color: var(--olive-bright); }.payment-summary > p strong { color: var(--paper); }.form-error { display: flex; align-items: center; gap: 9px; border: 1px solid rgba(198,107,93,.35); background: rgba(198,107,93,.08); padding: 15px; color: #e3a79e; font-size: .72rem; }.wizard-actions { display: flex; justify-content: space-between; gap: 12px; margin-top: 32px; }.wizard-actions .button { min-width: 150px; min-height: 54px; }.wizard-actions .button--primary { margin-left: auto; }.wizard-loading { min-height: 80vh; display: grid; place-items: center; color: #8d9696; }
.side-confirmation{display:grid;justify-items:center;border:1px solid rgba(167,182,138,.35);background:radial-gradient(circle at 50% 0,rgba(135,147,107,.18),transparent 22rem),#111719;padding:clamp(30px,7vw,70px);text-align:center}.side-confirmation>svg{width:48px;height:48px;color:var(--olive-bright)}.side-confirmation>span{margin-top:24px;color:#818b8b;font-size:.62rem;text-transform:uppercase}.side-confirmation h2{margin:10px 0;font-family:var(--display);font-size:clamp(3rem,8vw,5.5rem);line-height:.9;text-transform:uppercase}.side-confirmation>p{max-width:600px;color:#919a99;line-height:1.6}.side-confirmation>div{display:grid;grid-template-columns:auto 1fr;gap:3px 10px;margin-top:20px;border:1px solid var(--line);padding:14px 18px;text-align:left}.side-confirmation>div i{grid-row:1/3;align-self:center;width:10px;height:10px;border-radius:50%;background:var(--olive-bright)}.side-confirmation>div i.side-dot--arido{background:var(--khaki)}.side-confirmation>div small{color:#707a7a}.replica-choice em{color:var(--olive-bright);font-size:.56rem;font-style:normal}.chrono-warning{margin:8px 0 0;border-left:2px solid var(--warning);padding:12px 15px;color:#a7aeac;font-size:.62rem;line-height:1.55}
@media (max-width: 680px) { .wizard-shell { padding-top: 40px; }.wizard-heading h1 { font-size: clamp(3rem, 15vw, 4.6rem); }.basic-card { grid-template-columns: auto 1fr; }.basic-card a { grid-column: 1 / -1; min-height: 44px; display: grid; place-items: center; border: 1px solid var(--line); }.camo-grid,.yes-no,.platform-grid,.summary-step { grid-template-columns: 1fr; }.wizard-actions { position: sticky; bottom: 0; z-index: 20; margin-right: -14px; margin-left: -14px; border-top: 1px solid var(--line); background: rgba(10,14,15,.97); padding: 10px 14px; }.wizard-actions .button { min-width: 0; flex: 1; }.platform-grid button { grid-template-columns: 62px 1fr auto; }.platform-grid img { width: 62px; height: 58px; } }
</style>
