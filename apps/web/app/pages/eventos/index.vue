<script setup lang="ts">
import type { Match } from '~/types/platform'

useSeoMeta({ title: 'Próximas partidas' })
const { apiFetch } = useApi()
const matches = ref<Match[]>([])
const selected = ref<'ALL' | 'STANDARD' | 'SCRIPTED'>('ALL')
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    matches.value = await apiFetch<Match[]>('/matches')
  }
  catch (reason) {
    error.value = apiErrorMessage(reason)
  }
  finally {
    loading.value = false
  }
})

const filtered = computed(() => selected.value === 'ALL' ? matches.value : matches.value.filter(match => match.type === selected.value))
</script>

<template>
  <main class="matches-page">
    <section class="matches-hero">
      <div class="container"><span class="eyebrow">Calendario 2026</span><h1 class="page-title">Próximas partidas</h1><p>Elige la jornada que mejor encaje contigo. Antes de apuntarte verás uniformidad, roles, normas, plazas y precio total.</p></div>
    </section>
    <section class="section--compact">
      <div class="container">
        <div class="filter-row" role="group" aria-label="Filtrar partidas">
          <button v-for="option in [{ value: 'ALL', label: 'Todas' }, { value: 'STANDARD', label: 'Estándar · 10 €' }, { value: 'SCRIPTED', label: 'Guionizadas · 15 €' }]" :key="option.value" type="button" :class="{ active: selected === option.value }" @click="selected = option.value as typeof selected">{{ option.label }}</button>
        </div>
        <div v-if="loading" class="feedback">Cargando partidas…</div>
        <div v-else-if="error" class="feedback feedback--error">{{ error }}<br><small>Comprueba que la API está disponible en el puerto 8000.</small></div>
        <div v-else class="match-list">
          <NuxtLink v-for="match in filtered" :key="match.id" :to="`/eventos/${match.slug}`" class="match-card">
            <img :src="match.cover_image || '/images/hero-squad.png'" :alt="`Campo de la partida ${match.title}`">
            <div class="match-card__body">
              <div class="match-card__top"><span :class="{ scripted: match.type === 'SCRIPTED' }">{{ match.type === 'SCRIPTED' ? 'Partida guionizada' : 'Partida estándar' }}</span><strong>{{ formatMoney(match.price) }}</strong></div>
              <h2>{{ match.title }}</h2>
              <p>{{ match.short_description }}</p>
              <div class="match-card__meta"><span><UIcon name="i-lucide-calendar" />{{ formatDate(match.date) }}</span><span><UIcon name="i-lucide-clock" />{{ match.start_time }}</span><span><UIcon name="i-lucide-map-pin" />{{ match.field.name }}</span></div>
              <div class="match-card__bottom"><div><strong>{{ match.registered }} / {{ match.capacity }}</strong><span>jugadores</span></div><div class="progress"><i :style="{ width: `${match.registered / match.capacity * 100}%` }" /></div><span>Ver partida <UIcon name="i-lucide-arrow-right" /></span></div>
            </div>
          </NuxtLink>
        </div>
      </div>
    </section>
  </main>
</template>

<style scoped>
.matches-page { padding-top: 82px; }
.matches-hero { border-bottom: 1px solid var(--line); background: radial-gradient(circle at 80% 0, rgba(135,147,107,.15), transparent 28rem), #0d1214; padding: 82px 0 64px; }
.matches-hero p { max-width: 640px; margin: 26px 0 0; color: #939c9c; font-size: 1rem; line-height: 1.7; }
.filter-row { display: flex; gap: 8px; overflow-x: auto; margin-bottom: 30px; padding-bottom: 3px; scrollbar-width: none; }
.filter-row button { min-height: 46px; flex: none; border: 1px solid var(--line); background: #101618; padding: 0 18px; color: #9ba3a2; font-size: .72rem; font-weight: 700; }
.filter-row button.active { border-color: var(--olive-bright); background: var(--olive-bright); color: #11150f; }
.feedback { min-height: 250px; display: grid; place-items: center; border: 1px solid var(--line); color: #8d9696; text-align: center; }
.feedback--error { color: var(--danger); }
.match-list { display: grid; gap: 18px; }
.match-card { display: grid; min-height: 320px; grid-template-columns: minmax(280px, .7fr) 1.3fr; overflow: hidden; border: 1px solid var(--line); background: #101618; transition: border-color 160ms ease, transform 160ms ease; }
.match-card:hover { border-color: rgba(167,182,138,.5); transform: translateY(-2px); }
.match-card > img { width: 100%; height: 100%; object-fit: cover; filter: saturate(.62); }
.match-card__body { display: flex; min-width: 0; flex-direction: column; padding: clamp(22px, 4vw, 40px); }
.match-card__top { display: flex; align-items: center; justify-content: space-between; gap: 20px; }
.match-card__top span { color: var(--olive-bright); font-size: .59rem; font-weight: 760; letter-spacing: .12em; text-transform: uppercase; }
.match-card__top span.scripted { color: var(--khaki); }
.match-card__top strong { font-family: var(--display); font-size: 1.6rem; }
.match-card h2 { margin: 20px 0 10px; font-family: var(--display); font-size: clamp(2.3rem, 5vw, 4rem); font-weight: 700; line-height: .9; text-transform: uppercase; }
.match-card__body > p { margin: 0; color: #899292; line-height: 1.55; }
.match-card__meta { display: flex; flex-wrap: wrap; gap: 18px; margin-top: 24px; }
.match-card__meta span { display: flex; align-items: center; gap: 7px; color: #a8afae; font-size: .7rem; }
.match-card__meta svg { color: var(--olive-bright); }
.match-card__bottom { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 18px; margin-top: auto; padding-top: 28px; }
.match-card__bottom > div:first-child { display: grid; }.match-card__bottom > div:first-child strong { font-size: .8rem; }.match-card__bottom > div:first-child span { color: #707a7a; font-size: .55rem; }
.progress { height: 3px; background: #293234; }.progress i { display: block; height: 100%; background: var(--olive-bright); }
.match-card__bottom > span { display: flex; align-items: center; gap: 8px; color: var(--olive-bright); font-size: .65rem; font-weight: 700; text-transform: uppercase; }
@media (max-width: 760px) { .matches-hero { padding: 58px 0 45px; } .match-card { grid-template-columns: 1fr; } .match-card > img { height: 210px; } .match-card__bottom { grid-template-columns: auto 1fr; } .match-card__bottom > span { grid-column: 1 / -1; min-height: 48px; justify-content: center; border: 1px solid var(--line); } }
</style>
