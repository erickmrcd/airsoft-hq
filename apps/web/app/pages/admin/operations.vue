<script setup lang="ts">
import type { CheckinStats, Match } from '~/types/platform'

definePageMeta({ layout: 'dashboard' })
useSeoMeta({ title: 'Operación de partida' })
const auth = useAuthStore()
const { apiFetch } = useApi()
const route = useRoute()
const today = ref<{ match: Match | null, stats: CheckinStats | null } | null>(null)
const operations = ref<{ squads: Array<{ id: number, name: string, side: { name: string, slug: string } }>, objectives: Array<{ id: number, title: string, description: string, status: string }>, briefing: { read: number, registered: number } } | null>(null)

onMounted(async () => {
  if (!auth.isOrganizer) { await navigateTo('/account'); return }
  const requestedMatch = Number(route.query.match)
  today.value = Number.isFinite(requestedMatch) && requestedMatch > 0
    ? await apiFetch<typeof today.value>(`/admin/matches/${requestedMatch}/checkin`)
    : await apiFetch<typeof today.value>('/admin/today')
  if (today.value?.match)
    operations.value = await apiFetch<typeof operations.value>(`/matches/${today.value.match.id}/operations`)
})

async function setObjectiveStatus(id: number, status: string) {
  if (!today.value?.match) return
  await apiFetch(`/admin/objectives/${id}`, { method: 'PATCH', body: { status } })
  operations.value = await apiFetch<typeof operations.value>(`/matches/${today.value.match.id}/operations`)
}
</script>

<template>
  <main class="ops-page"><header><span class="eyebrow">Centro operativo</span><h1>Organización sencilla</h1><p>Accesos directos a lo que importa antes y durante una jornada. Sin convertir la demo en un ERP.</p></header><div v-if="today?.match" class="ops-banner"><div><span>Partida activa</span><h2>{{ today.match.title }}</h2><p>{{ today.match.field.name }} · {{ today.match.field_open_time }} apertura · {{ today.match.start_time }} juego</p></div><NuxtLink :to="`/admin/matches/${today.match.id}/checkin`" class="button button--primary">Abrir control de partida</NuxtLink></div>
    <section id="registrations" class="ops-section"><header><div><span>Inscripciones</span><h2>Estado de jornada</h2></div></header><div class="stat-grid"><article><span>Presentes</span><strong>{{ today?.stats?.present || 0 }}/{{ today?.stats?.total || 0 }}</strong></article><article><span>Pagados</span><strong>{{ today?.stats?.paid || 0 }}</strong></article><article><span>Crono</span><strong>{{ today?.stats?.chrono_completed || 0 }}</strong></article><article><span>Alquileres pendientes</span><strong>{{ today?.stats?.rentals_pending || 0 }}</strong></article></div></section>
    <section v-if="today?.match" id="sides" class="ops-section"><header><div><span>Bandos</span><h2>Uniformidad clara</h2></div><NuxtLink to="/camopedia">Abrir Camopedia</NuxtLink></header><div class="side-grid"><article v-for="team in today.match.teams" :key="team.id" :class="`side--${team.slug}`"><i /><h3>{{ team.name }}</h3><p>{{ team.description }}</p></article></div></section>
    <section id="squads" class="ops-section"><header><div><span>Escuadras y objetivos</span><h2>Estructura de juego</h2></div><strong>{{ operations?.briefing.read || 0 }}/{{ operations?.briefing.registered || 0 }} briefings leídos</strong></header><div class="squad-grid"><article v-for="squad in operations?.squads" :key="squad.id"><span>{{ squad.side.name }}</span><h3>{{ squad.name }}</h3></article><article v-for="objective in operations?.objectives" :key="objective.id" class="objective"><span>{{ objective.status }}</span><h3>{{ objective.title }}</h3><p>{{ objective.description }}</p><div class="objective-actions"><button v-for="status in ['PENDING','ACTIVE','COMPLETED','FAILED']" :key="status" type="button" :class="{ active: objective.status === status }" @click="setObjectiveStatus(objective.id,status)">{{ status }}</button></div></article><p v-if="!operations?.squads.length" class="empty">Esta partida es estándar. Abre la operación de Broken Signal desde Partidas para ver las seis escuadras y sus objetivos.</p></div></section>
    <section id="chrono" class="ops-section shortcut"><div><UIcon name="i-lucide-gauge" /><span>Crono</span><h2>Medición por jornada, sin alterar la ficha de la réplica.</h2></div><NuxtLink v-if="today?.match" :to="`/admin/matches/${today.match.id}/checkin?filter=chrono`" class="button button--ghost">Abrir crono pendiente</NuxtLink></section>
    <section id="rentals" class="ops-section shortcut"><div><UIcon name="i-lucide-package-check" /><span>Alquileres</span><h2>Aprobar, entregar y devolver desde el mismo control de campo.</h2></div><NuxtLink v-if="today?.match" :to="`/admin/matches/${today.match.id}/checkin?filter=rentals`" class="button button--ghost">Ver alquileres</NuxtLink></section>
    <section id="config" class="ops-section shortcut"><div><UIcon name="i-lucide-sliders-horizontal" /><span>Configuración</span><h2>Partidas, cupos, horarios y normativa configurable.</h2></div><div><NuxtLink to="/admin/matches" class="button button--ghost">Gestionar partidas</NuxtLink><NuxtLink to="/rules" class="button button--ghost">Ver normativa</NuxtLink></div></section>
  </main>
</template>

<style scoped>
.ops-page{min-height:calc(100vh - 84px);padding:clamp(26px,4vw,58px)}.ops-page>header h1{margin:12px 0;font-family:var(--display);font-size:clamp(3.4rem,7vw,6rem);line-height:.85;text-transform:uppercase}.ops-page>header p{max-width:720px;color:#899292;line-height:1.65}.ops-banner{display:flex;align-items:center;justify-content:space-between;gap:25px;margin:30px 0 46px;border:1px solid rgba(167,182,138,.35);background:rgba(135,147,107,.08);padding:23px}.ops-banner span,.ops-section>header span,.shortcut span{color:var(--olive-bright);font-size:.54rem;text-transform:uppercase}.ops-banner h2{margin:7px 0;font-family:var(--display);font-size:2rem;text-transform:uppercase}.ops-banner p{margin:0;color:#858f8f}.ops-section{margin-top:40px}.ops-section>header{display:flex;align-items:end;justify-content:space-between;gap:20px;margin-bottom:15px}.ops-section>header h2{margin:7px 0 0;font-family:var(--display);font-size:2rem;text-transform:uppercase}.ops-section>header>a,.ops-section>header>strong{color:var(--olive-bright);font-size:.6rem}.stat-grid{display:grid;grid-template-columns:repeat(4,1fr)}.stat-grid article{min-height:120px;display:grid;align-content:space-between;border:1px solid var(--line);border-right:0;background:#101618;padding:18px}.stat-grid article:last-child{border-right:1px solid var(--line)}.stat-grid span{color:#747e7e;font-size:.55rem;text-transform:uppercase}.stat-grid strong{font-family:var(--display);font-size:2.5rem}.side-grid,.squad-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}.side-grid article,.squad-grid article{border:1px solid var(--line);background:#101618;padding:22px}.side-grid i{display:block;width:10px;height:10px;border-radius:50%;background:var(--olive-bright)}.side-grid .side--arido i{background:var(--khaki)}.side-grid h3,.squad-grid h3{margin:35px 0 9px;font-family:var(--display);font-size:1.8rem;text-transform:uppercase}.side-grid p,.squad-grid p{margin:0;color:#818b8b;font-size:.68rem;line-height:1.55}.squad-grid span{color:var(--olive-bright);font-size:.52rem;text-transform:uppercase}.squad-grid .objective{border-color:rgba(213,189,141,.25)}.empty{grid-column:1/-1;border:1px dashed var(--line);padding:30px;color:#818b8b}.shortcut{display:flex;align-items:center;justify-content:space-between;gap:25px;border:1px solid var(--line);background:#101618;padding:24px}.shortcut svg{width:30px;height:30px;margin-bottom:20px;color:var(--olive-bright)}.shortcut h2{max-width:700px;margin:7px 0;font-family:var(--display);font-size:1.7rem;text-transform:uppercase}.shortcut>div:last-child{display:flex;gap:8px}
@media(max-width:760px){.ops-banner,.shortcut{align-items:stretch;flex-direction:column}.stat-grid{grid-template-columns:1fr 1fr}.stat-grid article:nth-child(even){border-right:1px solid var(--line)}.side-grid,.squad-grid{grid-template-columns:1fr}.shortcut .button{width:100%}.shortcut>div:last-child{display:grid}.ops-section>header{align-items:start;flex-direction:column}}
</style>

<style scoped>
.objective-actions{display:flex;flex-wrap:wrap;gap:5px;margin-top:14px}.objective-actions button{min-height:30px;border:1px solid var(--line);background:#161e20;padding:0 8px;color:#8f9998;font-size:.45rem}.objective-actions button.active{border-color:var(--olive-bright);color:var(--olive-bright)}
</style>
