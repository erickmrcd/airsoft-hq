<script setup lang="ts">
import type { Replica, RoleRule } from '~/types/platform'

definePageMeta({ layout: 'dashboard' })
useSeoMeta({ title: 'Mis réplicas' })
const route = useRoute()
const auth = useAuthStore()
const { apiFetch } = useApi()
const replicas = ref<Replica[]>([])
const roleRules = ref<RoleRule[]>([])
const loading = ref(true)
const modalOpen = ref(false)
const editingId = ref<number | null>(null)
const deleting = ref<Replica | null>(null)
const busy = ref(false)
const error = ref('')
const form = reactive({ nickname: '', manufacturer: '', model: '', platform: '', replica_type: 'AEG', category: 'FUSIL', power_fps: null as number | null, power_joules: null as number | null, primary: false, image_url: '', notes: '' })

onMounted(async () => {
  if (!auth.isAuthenticated) {
    await navigateTo('/login?redirect=/account/replicas')
    return
  }
  await load()
  if (route.query.new === '1')
    openCreate()
})

async function load() {
  try {
    [replicas.value, roleRules.value] = await Promise.all([
      apiFetch<Replica[]>('/replicas'),
      apiFetch<RoleRule[]>('/role-rules'),
    ])
  }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { loading.value = false }
}

function resetForm() {
  Object.assign(form, { nickname: '', manufacturer: '', model: '', platform: '', replica_type: 'AEG', category: 'FUSIL', power_fps: null, power_joules: null, primary: false, image_url: '', notes: '' })
}

function replicaRole(replica: Replica) {
  const category = replica.category.toUpperCase()
  if (category === 'PISTOLA') return 'SECUNDARIA'
  if (category === 'APOYO') return 'APOYO'
  if (category === 'DMR') return 'DMR'
  if (category === 'SNIPER') return 'SNIPER'
  return 'FUSILERO'
}

function compatibility(replica: Replica) {
  const rule = roleRules.value.find(item => item.role === replicaRole(replica))
  if (replica.power_joules == null || !rule)
    return { valid: null, text: 'Añade los julios para comprobar el rol.' }
  return replica.power_joules <= rule.max_joules
    ? { valid: true, text: `Compatible con ${rule.label} · límite ${rule.max_joules.toLocaleString('es-ES')} J` }
    : { valid: false, text: `Revisar: supera ${rule.max_joules.toLocaleString('es-ES')} J para ${rule.label}` }
}

function openCreate() { resetForm(); editingId.value = null; modalOpen.value = true; error.value = '' }
function openEdit(replica: Replica) {
  editingId.value = replica.id
  Object.assign(form, { nickname: replica.nickname || '', manufacturer: replica.manufacturer || '', model: replica.model, platform: replica.platform, replica_type: replica.replica_type, category: replica.category, power_fps: replica.power_fps, power_joules: replica.power_joules, primary: replica.primary, image_url: replica.image_url || '', notes: replica.notes })
  modalOpen.value = true
  error.value = ''
}

async function save() {
  busy.value = true; error.value = ''
  try {
    const path = editingId.value ? `/replicas/${editingId.value}` : '/replicas'
    await apiFetch<Replica>(path, { method: editingId.value ? 'PUT' : 'POST', body: { ...form, nickname: form.nickname || null, manufacturer: form.manufacturer || null, image_url: form.image_url || null } })
    modalOpen.value = false
    await load()
  }
  catch (reason) { error.value = apiErrorMessage(reason) }
  finally { busy.value = false }
}

async function remove() {
  if (!deleting.value) return
  busy.value = true; error.value = ''
  try { await apiFetch(`/replicas/${deleting.value.id}`, { method: 'DELETE' }); deleting.value = null; await load() }
  catch (reason) { error.value = apiErrorMessage(reason); deleting.value = null }
  finally { busy.value = false }
}
</script>

<template>
  <main class="replicas-page">
    <header class="replicas-header"><div><NuxtLink to="/account"><UIcon name="i-lucide-arrow-left" />Mi cuenta</NuxtLink><span class="eyebrow">Inventario personal</span><h1>Mis réplicas</h1><p>Añade tus plataformas habituales para seleccionarlas rápidamente al apuntarte.</p></div><button type="button" class="button button--primary" @click="openCreate"><UIcon name="i-lucide-plus" />Añadir réplica</button></header>
    <p v-if="error && !modalOpen" class="page-error">{{ error }}</p>
    <div v-if="loading" class="feedback">Cargando tus réplicas…</div>
    <section v-else-if="replicas.length" class="replica-grid"><article v-for="replica in replicas" :key="replica.id"><header><span class="replica-visual"><UIcon name="i-lucide-package" /></span><i v-if="replica.primary">Principal</i></header><span>{{ replica.nickname || 'Réplica' }}</span><h2>{{ replica.model }}</h2><p>{{ replica.manufacturer || 'Fabricante no indicado' }} · {{ replica.platform }}</p><div class="compatibility" :class="{ ok: compatibility(replica).valid === true, warning: compatibility(replica).valid === false }"><UIcon :name="compatibility(replica).valid === true ? 'i-lucide-circle-check' : compatibility(replica).valid === false ? 'i-lucide-circle-alert' : 'i-lucide-info'" />{{ compatibility(replica).text }}</div><dl><div><dt>Tipo</dt><dd>{{ replica.replica_type }}</dd></div><div><dt>Categoría</dt><dd>{{ replica.category }}</dd></div><div v-if="replica.power_joules"><dt>Potencia</dt><dd>{{ replica.power_joules.toLocaleString('es-ES') }} J</dd></div><div v-else-if="replica.power_fps"><dt>Potencia</dt><dd>{{ replica.power_fps }} FPS</dd></div></dl><footer><button type="button" @click="openEdit(replica)"><UIcon name="i-lucide-sliders-horizontal" />Editar</button><button type="button" @click="deleting = replica"><UIcon name="i-lucide-trash-2" />Eliminar</button></footer></article></section>
    <section v-else class="empty-replicas"><UIcon name="i-lucide-package" /><h2>Aún no has añadido ninguna réplica</h2><p>Guarda la primera para poder elegirla durante la inscripción.</p><button type="button" class="button button--primary" @click="openCreate">Añadir mi primera réplica</button></section>

    <div v-if="modalOpen" class="modal-backdrop" @click.self="modalOpen = false"><form class="replica-modal" @submit.prevent="save"><header><div><span>{{ editingId ? 'Editar réplica' : 'Nueva réplica' }}</span><h2>{{ editingId ? form.model || 'Réplica' : 'Añadir a Mis réplicas' }}</h2></div><button type="button" aria-label="Cerrar" @click="modalOpen = false"><UIcon name="i-lucide-x" /></button></header><div class="form-grid"><label class="span-2">Modelo *<input v-model="form.model" required minlength="2" placeholder="Ej. SSR63 A2"></label><label>Fabricante<input v-model="form.manufacturer" placeholder="Ej. Novritsch"></label><label>Plataforma *<input v-model="form.platform" required minlength="2" placeholder="Ej. G36"></label><label>Tipo<select v-model="form.replica_type"><option v-for="item in ['AEG','GBB','CO2','HPA','SPRING','OTHER']" :key="item">{{ item }}</option></select></label><label>Categoría<select v-model="form.category"><option v-for="item in ['FUSIL','SUBFUSIL','PISTOLA','APOYO','DMR','SNIPER','ESCOPETA','OTHER']" :key="item">{{ item }}</option></select></label><label>Apodo<input v-model="form.nickname" placeholder="Ej. Principal"></label><label>Potencia (FPS)<input v-model.number="form.power_fps" type="number" min="0" max="900" placeholder="Opcional"></label><label>Potencia (julios)<input v-model.number="form.power_joules" type="number" min="0" max="10" step="0.01" placeholder="Recomendado"></label><label class="span-2 check-label"><input v-model="form.primary" type="checkbox"><span><strong>Es mi réplica principal</strong><small>Aparecerá la primera al apuntarte.</small></span></label><label class="span-2">Observaciones<textarea v-model="form.notes" rows="3" placeholder="Configuración o accesorios relevantes." /></label></div><p v-if="error" class="modal-error">{{ error }}</p><footer><button type="button" class="button button--ghost" @click="modalOpen = false">Cancelar</button><button type="submit" class="button button--primary" :disabled="busy">{{ busy ? 'Guardando…' : 'Guardar réplica' }}</button></footer></form></div>
    <div v-if="deleting" class="modal-backdrop" @click.self="deleting = null"><div class="delete-modal"><UIcon name="i-lucide-circle-alert" /><h2>¿Eliminar {{ deleting.model }}?</h2><p>Esta acción no se puede deshacer. Si está vinculada a una inscripción, se conservará.</p><div><button type="button" class="button button--ghost" @click="deleting = null">Volver</button><button type="button" class="button delete-button" :disabled="busy" @click="remove">Eliminar</button></div></div></div>
  </main>
</template>

<style scoped>
.replicas-page { min-height: calc(100vh - 84px); padding: clamp(28px,4vw,58px); }.replicas-header { display: flex; align-items: end; justify-content: space-between; gap: 30px; margin-bottom: 34px; }.replicas-header > div > a { display: flex; width: fit-content; align-items: center; gap: 7px; margin-bottom: 25px; color: #818b8b; font-size: .65rem; }.replicas-header h1 { margin: 14px 0 8px; font-family: var(--display); font-size: clamp(3.7rem,7vw,6rem); font-weight: 720; letter-spacing: -.03em; line-height: .84; text-transform: uppercase; }.replicas-header p { margin: 0; color: #7e8989; }.replicas-header > .button { min-height: 54px; }.page-error { border: 1px solid rgba(198,107,93,.35); background: rgba(198,107,93,.06); padding: 15px; color: #e2a198; }.feedback { min-height: 50vh; display: grid; place-items: center; color: #899292; }.replica-grid { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 15px; }.replica-grid article { min-width: 0; border: 1px solid var(--line); background: #101618; }.replica-grid article > header { display: flex; align-items: start; justify-content: space-between; padding: 22px 22px 12px; }.replica-visual { display: grid; width: 54px; height: 54px; place-items: center; border: 1px solid rgba(167,182,138,.3); background: rgba(135,147,107,.08); color: var(--olive-bright); }.replica-visual svg { width: 26px; height: 26px; }.replica-grid article > header i { border: 1px solid rgba(167,182,138,.3); padding: 5px 7px; color: var(--olive-bright); font-size: .5rem; font-style: normal; text-transform: uppercase; }.replica-grid article > span { display: block; padding: 15px 22px 0; color: #6d7878; font-size: .55rem; text-transform: uppercase; }.replica-grid h2 { overflow: hidden; margin: 7px 22px; font-family: var(--display); font-size: 2rem; text-overflow: ellipsis; text-transform: uppercase; white-space: nowrap; }.replica-grid article > p { overflow: hidden; margin: 0 22px 20px; color: #818b8b; font-size: .68rem; text-overflow: ellipsis; white-space: nowrap; }.replica-grid dl { margin: 0; border-top: 1px solid var(--line); }.replica-grid dl div { display: flex; justify-content: space-between; border-bottom: 1px solid var(--line); padding: 11px 22px; }.replica-grid dt { color: #707b7b; font-size: .58rem; }.replica-grid dd { margin: 0; font-size: .62rem; }.replica-grid article > footer { display: grid; grid-template-columns: 1fr 1fr; }.replica-grid article > footer button { min-height: 48px; display: flex; align-items: center; justify-content: center; gap: 7px; border: 0; border-right: 1px solid var(--line); background: transparent; color: #9aa2a1; font-size: .6rem; }.replica-grid article > footer button:last-child { border: 0; color: #bd7b71; }.empty-replicas { min-height: 380px; display: grid; place-content: center; justify-items: center; border: 1px dashed var(--line-strong); text-align: center; }.empty-replicas > svg { width: 40px; height: 40px; color: var(--olive-bright); }.empty-replicas h2 { margin: 20px 0 7px; font-family: var(--display); font-size: 2rem; text-transform: uppercase; }.empty-replicas p { margin: 0 0 22px; color: #808a8a; }.modal-backdrop { position: fixed; z-index: 100; inset: 0; display: grid; overflow-y: auto; place-items: center; background: rgba(3,5,6,.84); padding: 20px; backdrop-filter: blur(8px); }.replica-modal { width: min(100%,680px); border: 1px solid var(--line-strong); background: #111719; }.replica-modal > header { display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--line); padding: 22px; }.replica-modal header span { color: var(--olive-bright); font-size: .55rem; font-weight: 700; text-transform: uppercase; }.replica-modal h2 { margin: 7px 0 0; font-family: var(--display); font-size: 1.8rem; text-transform: uppercase; }.replica-modal header button { width: 42px; height: 42px; border: 1px solid var(--line); background: transparent; color: var(--paper); }.form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 17px; padding: 22px; }.form-grid label { display: grid; gap: 7px; color: #a8afad; font-size: .65rem; }.span-2 { grid-column: 1 / -1; }.form-grid input,.form-grid select,.form-grid textarea { width: 100%; min-height: 48px; border: 1px solid var(--line-strong); border-radius: 0; outline: 0; background: #0b1012; padding: 0 13px; color: var(--paper); }.form-grid textarea { padding-block: 13px; }.form-grid input:focus,.form-grid select:focus,.form-grid textarea:focus { border-color: var(--olive-bright); }.check-label { grid-template-columns: auto 1fr!important; align-items: center; }.check-label input { width: 22px; min-height: 22px; accent-color: var(--olive-bright); }.check-label span { display: grid; gap: 4px; }.check-label small { color: #707b7b; }.replica-modal > footer { display: flex; justify-content: flex-end; gap: 10px; border-top: 1px solid var(--line); padding: 15px 22px; }.modal-error { margin: 0 22px 15px; color: #e2a198; font-size: .68rem; }.delete-modal { width: min(100%,440px); border: 1px solid var(--line-strong); background: #111719; padding: 28px; text-align: center; }.delete-modal > svg { width: 35px; height: 35px; color: var(--danger); }.delete-modal h2 { margin: 17px 0 7px; font-family: var(--display); font-size: 2rem; text-transform: uppercase; }.delete-modal p { color: #879191; font-size: .72rem; line-height: 1.6; }.delete-modal > div { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; margin-top: 22px; }.delete-button { border: 1px solid rgba(198,107,93,.5); background: rgba(198,107,93,.12); color: #edafa6; }
@media (max-width: 980px) { .replica-grid { grid-template-columns: 1fr 1fr; } }
@media (max-width: 650px) { .replicas-page { padding: 28px 14px 90px; }.replicas-header { align-items: stretch; flex-direction: column; }.replicas-header > .button { width: 100%; }.replica-grid { grid-template-columns: 1fr; }.form-grid { grid-template-columns: 1fr; }.span-2 { grid-column: auto; }.replica-modal { margin: auto 0; }.replica-modal > footer { display: grid; grid-template-columns: 1fr 1fr; }.delete-modal > div { grid-template-columns: 1fr; } }
</style>

<style scoped>
.compatibility { display:flex;align-items:center;gap:7px;margin:0 22px 16px;border:1px solid var(--line);padding:10px;color:#8f9998;font-size:.58rem;line-height:1.4; }
.compatibility svg { width:16px;height:16px;flex:none; }
.compatibility.ok { border-color:rgba(167,182,138,.32);color:var(--olive-bright); }
.compatibility.warning { border-color:rgba(208,167,95,.35);color:var(--warning); }
</style>
