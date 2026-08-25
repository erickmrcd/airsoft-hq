<script setup lang="ts">
import type { Match } from '~/types/platform'

const route = useRoute()
const { apiFetch } = useApi()
const auth = useAuthStore()
const match = ref<Match | null>(null)
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    match.value = await apiFetch<Match>(`/matches/${String(route.params.slug)}`)
  }
  catch (reason) {
    error.value = apiErrorMessage(reason)
  }
  finally {
    loading.value = false
  }
})

const quotaFor = (teamId: number, role: string) => match.value?.role_quotas.find(quota => quota.team_id === teamId && quota.role === role)
</script>

<template>
  <main v-if="match" class="detail-page">
    <section class="detail-hero">
      <img :src="match.cover_image || '/images/hero-squad.png'" :alt="match.title">
      <div class="detail-hero__shade" />
      <div class="container detail-hero__content">
        <span class="type-label" :class="{ scripted: match.type === 'SCRIPTED' }">{{ match.type === 'SCRIPTED' ? 'Partida guionizada' : 'Partida estándar' }}</span>
        <h1>{{ match.title }}</h1>
        <p>{{ match.short_description }}</p>
        <div class="detail-facts"><div><UIcon name="i-lucide-calendar" /><span>Fecha</span><strong>{{ formatDate(match.date) }}</strong></div><div><UIcon name="i-lucide-clock" /><span>Horario</span><strong>{{ match.start_time }} – {{ match.expected_end_time }}</strong></div><div><UIcon name="i-lucide-map-pin" /><span>Campo</span><strong>{{ match.field.name }}</strong></div><div><UIcon name="i-lucide-users" /><span>Plazas</span><strong>{{ match.registered }} / {{ match.capacity }}</strong></div></div>
      </div>
    </section>

    <section class="detail-content section--compact">
      <div class="container detail-grid">
        <div class="detail-main">
          <section class="content-block"><span class="eyebrow">La jornada</span><h2>Todo lo que necesitas saber</h2><p>{{ match.description }}</p></section>
          <section v-if="match.type === 'SCRIPTED'" class="story-block"><span>Contexto narrativo</span><h2>{{ match.story }}</h2><dl><div><dt>Briefing</dt><dd>{{ match.briefing }}</dd></div><div><dt>Objetivos</dt><dd>{{ match.objectives }}</dd></div></dl></section>
          <section class="content-block"><span class="eyebrow">Tres modos</span><h2>Modos de esta jornada</h2><div class="detail-modes"><article v-for="mode in match.modes" :key="mode.id"><span>0{{ mode.order }}</span><div><small>{{ mode.description }}</small><h3>{{ mode.name }}</h3><p>{{ mode.rules }}</p></div></article></div></section>
          <section class="content-block"><span class="eyebrow">Bandos por uniformidad</span><h2>¿En qué bando jugarás?</h2><p>No tienes que adivinarlo. Durante la inscripción eliges tu camuflaje y la Camopedia te recomienda el bando habitual.</p><div class="team-grid"><article v-for="team in match.teams" :key="team.id" :class="`team--${team.slug}`"><header><i /><h3>{{ team.name }}</h3></header><p>{{ team.description }}</p><div><span>Apoyo <strong>{{ quotaFor(team.id, 'APOYO')?.available }} libres</strong></span><span>DMR <strong>{{ quotaFor(team.id, 'DMR')?.available }} libres</strong></span><span>Sniper <strong>{{ quotaFor(team.id, 'SNIPER')?.available }} libres</strong></span></div></article></div></section>
          <section class="content-block field-block">
            <div class="field-heading"><span class="eyebrow">Dónde jugamos</span><h2>{{ match.field.name }}</h2><p class="field-location"><UIcon name="i-lucide-map-pin" />{{ match.field.locality }}, {{ match.field.province }} · {{ match.field.postal_code }}</p><p>{{ match.field.description }}</p></div>
            <a :href="match.field.google_maps_url" target="_blank" rel="noopener" class="button button--primary field-map-link">Cómo llegar <UIcon name="i-lucide-navigation" /></a>
            <div class="arrival-grid">
              <article><UIcon name="i-lucide-clock" /><span>Apertura y crono</span><strong>{{ match.field_open_time }} / {{ match.chrono_start_time }}</strong><small>Apertura del campo y comienzo del pase de cronógrafo</small></article>
              <article><UIcon name="i-lucide-calendar" /><span>Briefing y juego</span><strong>{{ match.briefing_time }} / {{ match.start_time }}</strong><small>Fin aproximado a las {{ match.expected_end_time }}</small></article>
            </div>
            <div class="field-instructions"><article><span>Acceso al campo</span><p>{{ match.field.arrival_instructions }}</p></article><article><span>Indicaciones del organizador</span><p>{{ match.briefing || 'Llega con tiempo, sigue la señalización de IOP y no equipes la réplica hasta acceder a la zona habilitada.' }}</p></article></div>
          </section>
          <section class="content-block rules"><span class="eyebrow">Normas básicas</span><h2>Jugar seguro es parte de la partida</h2><p>{{ match.field.specific_rules }}</p><p v-if="match.specific_rules">{{ match.specific_rules }}</p><NuxtLink to="/rules">Consultar normativa completa <UIcon name="i-lucide-arrow-right" /></NuxtLink></section>
        </div>
        <aside class="registration-card">
          <span>{{ match.type === 'SCRIPTED' ? 'Partida guionizada' : 'Partida estándar' }}</span>
          <strong>{{ formatMoney(match.price) }}</strong>
          <small>por jugador</small>
          <div><p><span>Plazas disponibles</span><strong>{{ match.available }}</strong></p><i><b :style="{ width: `${match.registered / match.capacity * 100}%` }" /></i><small>{{ match.registered }} personas ya inscritas</small></div>
          <NuxtLink v-if="match.status === 'REGISTRATION_OPEN' && match.available > 0" :to="`/eventos/${match.slug}/apuntarme`" class="button button--primary">Apuntarme</NuxtLink>
          <NuxtLink v-else-if="match.status === 'FULL' || match.available === 0" :to="`/eventos/${match.slug}/apuntarme`" class="button button--primary">Unirme a la lista de espera</NuxtLink>
          <button v-else type="button" class="button button--ghost" disabled>Inscripción no disponible</button>
          <NuxtLink v-if="!auth.isAuthenticated" :to="{ path: '/register', query: { redirect: `/eventos/${match.slug}/apuntarme` } }" class="registration-create">Crear cuenta para apuntarme</NuxtLink>
          <ul><li><UIcon name="i-lucide-check" />Confirmación inmediata</li><li><UIcon name="i-lucide-wallet-cards" />Pago en efectivo en el campo</li><li><UIcon name="i-lucide-package" />Alquiler opcional +20 €</li></ul>
        </aside>
      </div>
    </section>
    <div class="mobile-cta"><div><span>Precio</span><strong>{{ formatMoney(match.price) }}</strong></div><NuxtLink :to="`/eventos/${match.slug}/apuntarme`" class="button button--primary">{{ match.available > 0 ? 'Apuntarme' : 'Lista de espera' }}</NuxtLink></div>
  </main>
  <main v-else class="loading-page"><p>{{ loading ? 'Cargando partida…' : error }}</p><NuxtLink v-if="!loading" to="/eventos" class="button button--ghost">Volver a partidas</NuxtLink></main>
</template>

<style scoped>
.detail-page { padding-bottom: 0; }
.detail-hero { position: relative; min-height: 690px; display: grid; align-items: end; overflow: hidden; padding: 150px 0 62px; }.detail-hero > img,.detail-hero__shade { position: absolute; inset: 0; width: 100%; height: 100%; }.detail-hero > img { object-fit: cover; filter: saturate(.58); }.detail-hero__shade { background: linear-gradient(0deg, #080b0c 0%, rgba(8,11,12,.3) 70%), linear-gradient(90deg, rgba(7,10,11,.88), transparent); }.detail-hero__content { position: relative; }.type-label { display: inline-flex; border: 1px solid rgba(167,182,138,.45); padding: 7px 10px; color: var(--olive-bright); font-size: .62rem; font-weight: 760; letter-spacing: .13em; text-transform: uppercase; }.type-label.scripted { border-color: rgba(213,189,141,.5); color: var(--khaki); }.detail-hero h1 { max-width: 980px; margin: 25px 0 14px; font-family: var(--display); font-size: clamp(4rem, 9vw, 8.5rem); font-weight: 760; letter-spacing: -.045em; line-height: .82; text-transform: uppercase; }.detail-hero__content > p { max-width: 680px; color: #c2c7c5; font-size: 1.05rem; line-height: 1.6; }.detail-facts { display: grid; grid-template-columns: repeat(4, 1fr); margin-top: 40px; border: 1px solid var(--line-strong); background: rgba(10,14,15,.72); backdrop-filter: blur(18px); }.detail-facts > div { display: grid; grid-template-columns: auto 1fr; gap: 5px 11px; border-right: 1px solid var(--line); padding: 18px; }.detail-facts > div:last-child { border-right: 0; }.detail-facts svg { grid-row: 1 / 3; align-self: center; color: var(--olive-bright); }.detail-facts span { color: #737d7d; font-size: .53rem; text-transform: uppercase; }.detail-facts strong { font-size: .72rem; }
.detail-grid { display: grid; grid-template-columns: minmax(0, 1fr) 340px; align-items: start; gap: 56px; }.detail-main { display: grid; gap: 0; }.content-block { border-bottom: 1px solid var(--line); padding: 48px 0; }.content-block:first-child { padding-top: 0; }.content-block > h2 { margin: 17px 0 20px; font-family: var(--display); font-size: clamp(2.7rem, 5vw, 4.6rem); font-weight: 700; line-height: .9; text-transform: uppercase; }.content-block > p { max-width: 760px; color: #939c9c; line-height: 1.75; }.detail-modes { display: grid; gap: 1px; background: var(--line); }.detail-modes article { display: grid; grid-template-columns: 56px 1fr; gap: 18px; background: #101618; padding: 24px; }.detail-modes article > span { color: #657071; font-family: var(--display); font-size: 1.2rem; }.detail-modes small { color: var(--olive-bright); font-size: .57rem; font-weight: 750; letter-spacing: .1em; text-transform: uppercase; }.detail-modes h3 { margin: 7px 0; font-family: var(--display); font-size: 1.8rem; text-transform: uppercase; }.detail-modes p { margin: 0; color: #899292; font-size: .8rem; line-height: 1.55; }.team-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 28px; }.team-grid article { border: 1px solid var(--line); background: #101618; padding: 24px; }.team-grid header { display: flex; align-items: center; gap: 11px; }.team-grid header i { width: 11px; height: 11px; border-radius: 50%; }.team--boscoso header i { background: var(--olive-bright); }.team--arido header i { background: var(--khaki); }.team-grid h3 { margin: 0; font-family: var(--display); font-size: 1.7rem; text-transform: uppercase; }.team-grid article > p { min-height: 60px; color: #879090; font-size: .78rem; line-height: 1.55; }.team-grid article > div { display: grid; gap: 8px; border-top: 1px solid var(--line); padding-top: 15px; }.team-grid article > div span { display: flex; justify-content: space-between; color: #8f9898; font-size: .68rem; }.team-grid article > div strong { color: var(--paper); }.story-block { border: 1px solid rgba(213,189,141,.28); background: rgba(213,189,141,.06); padding: 30px; }.story-block > span { color: var(--khaki); font-size: .6rem; font-weight: 760; letter-spacing: .12em; text-transform: uppercase; }.story-block > h2 { margin: 16px 0 28px; font-family: var(--display); font-size: 2.2rem; font-weight: 600; line-height: 1.1; }.story-block dl { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin: 0; }.story-block dt { color: var(--khaki); font-size: .58rem; text-transform: uppercase; }.story-block dd { margin: 8px 0 0; color: #a8afad; font-size: .78rem; line-height: 1.6; }.field-block { display: grid; grid-template-columns: 1fr auto; align-items: end; gap: 26px; }.field-heading h2 { margin: 17px 0 12px; font-family: var(--display); font-size: clamp(2.7rem, 5vw, 4.6rem); line-height: .9; text-transform: uppercase; }.field-heading > p { max-width: 760px; color: #939c9c; line-height: 1.7; }.field-heading .field-location { display: flex; align-items: center; gap: 7px; color: var(--paper); font-size: .72rem; font-weight: 700; }.field-location svg { color: var(--olive-bright); }.field-map-link { min-height: 56px; }.arrival-grid { grid-column: 1 / -1; display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }.arrival-grid article { display: grid; grid-template-columns: auto 1fr; gap: 4px 13px; border: 1px solid var(--line); background: #101618; padding: 20px; }.arrival-grid svg { grid-row: 1 / 4; color: var(--olive-bright); }.arrival-grid span,.field-instructions span { color: #717b7b; font-size: .55rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }.arrival-grid strong { font-family: var(--display); font-size: 1.8rem; }.arrival-grid small { color: #899292; }.field-instructions { grid-column: 1 / -1; display: grid; grid-template-columns: 1fr 1fr; gap: 22px; border-left: 2px solid var(--olive-bright); padding: 8px 0 8px 20px; }.field-instructions p { margin: 8px 0 0; color: #a6aeac; font-size: .72rem; line-height: 1.6; }.rules a { display: inline-flex; align-items: center; gap: 8px; margin-top: 15px; color: var(--olive-bright); font-size: .7rem; font-weight: 700; text-transform: uppercase; }
.registration-card { position: sticky; top: 110px; display: grid; border: 1px solid var(--line-strong); background: #111719; padding: 28px; }.registration-card > span { color: var(--olive-bright); font-size: .58rem; font-weight: 750; letter-spacing: .12em; text-transform: uppercase; }.registration-card > strong { margin-top: 22px; font-family: var(--display); font-size: 3.8rem; line-height: .9; }.registration-card > small { color: #727c7c; }.registration-card > div { margin: 25px 0; border-top: 1px solid var(--line); padding-top: 20px; }.registration-card p { display: flex; justify-content: space-between; margin: 0; color: #7c8686; font-size: .65rem; }.registration-card p strong { color: var(--paper); }.registration-card i { display: block; height: 4px; margin: 12px 0 8px; background: #293234; }.registration-card i b { display: block; height: 100%; background: var(--olive-bright); }.registration-card .button { min-height: 56px; }.registration-create { margin-top: 13px; color: var(--olive-bright); font-size: .62rem; font-weight: 700; text-align: center; }.registration-card ul { display: grid; gap: 12px; margin: 24px 0 0; padding: 0; list-style: none; }.registration-card li { display: flex; align-items: center; gap: 9px; color: #909999; font-size: .68rem; }.registration-card li svg { color: var(--olive-bright); }.mobile-cta { display: none; }.loading-page { min-height: 100vh; display: grid; place-content: center; justify-items: center; gap: 20px; padding: 120px 20px; color: #929a9a; }
@media (max-width: 900px) { .detail-facts { grid-template-columns: 1fr 1fr; }.detail-facts > div:nth-child(2) { border-right: 0; }.detail-facts > div:nth-child(-n+2) { border-bottom: 1px solid var(--line); }.detail-grid { grid-template-columns: 1fr; }.registration-card { position: static; }.detail-content { padding-bottom: 110px; }.mobile-cta { position: fixed; z-index: 85; right: 0; bottom: 68px; left: 0; display: grid; grid-template-columns: auto 1fr; align-items: center; gap: 16px; border-top: 1px solid var(--line-strong); background: rgba(10,14,15,.97); padding: 10px 14px; }.mobile-cta > div { display: grid; }.mobile-cta span { color: #778181; font-size: .55rem; }.mobile-cta strong { font-family: var(--display); font-size: 1.45rem; }.mobile-cta .button { min-height: 52px; }}
@media (max-width: 620px) { .detail-hero { min-height: auto; padding: 140px 0 38px; }.detail-hero h1 { font-size: clamp(3.8rem, 18vw, 5.6rem); }.detail-facts { grid-template-columns: 1fr; }.detail-facts > div { border-right: 0; border-bottom: 1px solid var(--line); }.team-grid, .story-block dl,.arrival-grid,.field-instructions { grid-template-columns: 1fr; }.field-block { grid-template-columns: 1fr; align-items: start; }.field-block .button { width: 100%; } }
</style>
