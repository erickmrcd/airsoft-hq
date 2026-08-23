<script setup lang="ts">
import { events } from '~/data/events'

useSeoMeta({
  title: 'Eventos',
  description: 'Calendario de partidas y operaciones de Iberian Ops Project.',
})

const typeFilter = ref('Todos')
const levelFilter = ref('Todos')
const statusFilter = ref('Todos')

const typeOptions = ['Todos', 'Milsim', 'Operación', 'Nocturna', 'Táctica', 'Partida']
const levelOptions = ['Todos', 'Iniciación', 'Intermedio', 'Avanzado']
const statusOptions = ['Todos', 'Abierta', 'Últimas plazas', 'Completa', 'Próximamente']

const visibleEvents = computed(() => events.filter((event) => {
  const typeMatches = typeFilter.value === 'Todos' || event.mode.includes(typeFilter.value) || event.tags.includes(typeFilter.value)
  const levelMatches = levelFilter.value === 'Todos' || event.level === levelFilter.value
  const statusMatches = statusFilter.value === 'Todos' || event.statusLabel === statusFilter.value || (statusFilter.value === 'Abierta' && event.status === 'open')
  return typeMatches && levelMatches && statusMatches
}))

const resetFilters = () => {
  typeFilter.value = 'Todos'
  levelFilter.value = 'Todos'
  statusFilter.value = 'Todos'
}
</script>

<template>
  <main>
    <PageHero eyebrow="Calendario operativo" title="Próximos despliegues" copy="Operaciones diseñadas con propósito, reglas claras y un equipo de organización presente desde el primer briefing." image="/images/event-op-beach.png" index="IOP / 02">
      <div class="hero-stats">
        <span><strong>06</strong> convocatorias</span>
        <span><strong>03</strong> campos activos</span>
        <span><strong>26/27</strong> temporada</span>
      </div>
    </PageHero>

    <section class="filter-bar">
      <div class="container filters">
        <label><span>Tipo de evento</span><select v-model="typeFilter"><option v-for="option in typeOptions" :key="option">{{ option }}</option></select></label>
        <label><span>Nivel</span><select v-model="levelFilter"><option v-for="option in levelOptions" :key="option">{{ option }}</option></select></label>
        <label><span>Estado</span><select v-model="statusFilter"><option v-for="option in statusOptions" :key="option">{{ option }}</option></select></label>
        <label><span>Zona / facción</span><select><option>Toda Salamanca</option><option>Salamanca capital</option><option>Sierra de Béjar</option><option>Los Arribes</option><option>Ribera del Tormes</option></select></label>
        <button type="button" aria-label="Restablecer filtros" @click="resetFilters"><UIcon name="i-lucide-rotate-ccw" /></button>
      </div>
    </section>

    <section class="section event-list">
      <div class="container">
        <div class="list-heading"><div><span class="eyebrow">Operaciones disponibles</span><h2>{{ visibleEvents.length.toString().padStart(2, '0') }} resultados</h2></div><p>Horarios en CET · La asignación de facción se confirma antes del evento.</p></div>
        <div v-if="visibleEvents.length" class="event-grid"><EventCard v-for="event in visibleEvents" :key="event.slug" :event="event" /></div>
        <div v-else class="empty-state"><UIcon name="i-lucide-radar" /><h2>Sin señal en este sector</h2><p>No hay operaciones que coincidan con los filtros seleccionados.</p><button class="button button--ghost" type="button" @click="resetFilters">Restablecer filtros</button></div>
      </div>
    </section>

    <section class="section dispatch grid-lines">
      <div class="container dispatch__inner">
        <div><span class="eyebrow">Canal de partidas</span><h2>Recibe cada nueva convocatoria.</h2></div>
        <div><p>Fechas, apertura de plazas y cambios operativos directamente en el canal oficial.</p><a href="#" class="button button--primary">Abrir Telegram <UIcon name="i-lucide-send" /></a></div>
      </div>
    </section>
  </main>
</template>

<style scoped>
.hero-stats { display: flex; flex-wrap: wrap; gap: 26px; margin-top: 34px; }
.hero-stats span { display: flex; align-items: baseline; gap: 8px; color: #848e8f; font-size: .58rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
.hero-stats strong { color: var(--paper); font-family: var(--display); font-size: 1.35rem; letter-spacing: 0; }
.filter-bar { position: relative; z-index: 3; border-bottom: 1px solid var(--line); background: #0c1012; }
.filters { display: grid; grid-template-columns: repeat(4, 1fr) 54px; }
.filters label { display: grid; gap: 8px; border-left: 1px solid var(--line); padding: 19px 22px; }
.filters label:last-of-type { border-right: 1px solid var(--line); }
.filters label span { color: #697374; font-size: .54rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
.filters select { width: 100%; border: 0; outline: 0; background: transparent; color: #d9dcda; font-size: .75rem; font-weight: 650; cursor: pointer; }
.filters select option { background: var(--graphite); }
.filters button { display: grid; place-items: center; border: 0; border-right: 1px solid var(--line); background: transparent; color: var(--olive-bright); cursor: pointer; }
.list-heading { display: flex; align-items: end; justify-content: space-between; gap: 40px; margin-bottom: 40px; }
.list-heading h2 { margin: 16px 0 0; font-family: var(--display); font-size: 2.8rem; font-weight: 680; line-height: 1; text-transform: uppercase; }
.list-heading p { max-width: 390px; margin: 0; color: #778182; font-size: .64rem; letter-spacing: .08em; text-align: right; text-transform: uppercase; }
.event-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }
.empty-state { display: grid; min-height: 440px; place-items: center; align-content: center; border: 1px solid var(--line); background: var(--ink-soft); text-align: center; }
.empty-state > svg { width: 44px; height: 44px; color: var(--olive); }
.empty-state h2 { margin: 20px 0 6px; font-family: var(--display); font-size: 2.2rem; text-transform: uppercase; }
.empty-state p { margin: 0 0 24px; color: var(--muted); }
.dispatch { border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); background-color: #0d1214; }
.dispatch__inner { display: grid; grid-template-columns: 1.4fr .6fr; align-items: end; gap: 80px; }
.dispatch h2 { max-width: 780px; margin: 20px 0 0; font-family: var(--display); font-size: clamp(3rem, 5.8vw, 5.4rem); font-weight: 680; line-height: .9; text-transform: uppercase; }
.dispatch__inner > div:last-child { display: grid; gap: 24px; }
.dispatch p { margin: 0; color: #9ba4a5; font-size: .85rem; line-height: 1.7; }
.dispatch .button { width: fit-content; }
@media (max-width: 980px) { .filters { grid-template-columns: 1fr 1fr; } .filters button { display: none; } .event-grid { grid-template-columns: 1fr 1fr; } }
@media (max-width: 680px) { .filters { width: 100%; grid-template-columns: 1fr 1fr; } .filters label { padding: 16px 14px; border-bottom: 1px solid var(--line); } .event-grid { grid-template-columns: 1fr; } .list-heading, .dispatch__inner { display: grid; grid-template-columns: 1fr; gap: 25px; } .list-heading p { text-align: left; } }
</style>
