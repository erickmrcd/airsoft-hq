<script setup lang="ts">
import type { Match } from '~/types/platform'

useSeoMeta({
  title: 'Partidas de airsoft en Terradillos 2.0',
  description: 'Consulta la próxima partida de Iberian Ops Project, elige uniformidad y apúntate en pocos pasos.',
})

const { apiFetch } = useApi()
const matches = ref<Match[]>([])
const loading = ref(true)

onMounted(async () => {
  try {
    matches.value = await apiFetch<Match[]>('/matches')
  }
  finally {
    loading.value = false
  }
})

const nextMatch = computed(() => matches.value[0])
const steps = [
  { icon: 'i-lucide-shirt', title: 'Elige tu uniformidad', copy: 'La Camopedia te asigna Bando Boscoso o Bando Árido.' },
  { icon: 'i-lucide-user-check', title: 'Indica tu rol', copy: 'Consulta al momento las plazas de Apoyo, DMR y Sniper.' },
  { icon: 'i-lucide-package-check', title: 'Confirma tu plaza', copy: 'Sin pagos online: abonas el importe en efectivo al llegar.' },
]
const pillars = [
  { icon: 'i-lucide-calendar-check', title: 'Menos plazas desperdiciadas', copy: 'Cancelación sencilla, lista de espera y plazas que vuelven a ponerse en juego.' },
  { icon: 'i-lucide-crosshair', title: 'Mejores partidas', copy: 'Bandos claros, roles, crono, briefing, objetivos y operación de campo.' },
  { icon: 'i-lucide-users', title: 'Mejor comunidad', copy: 'Tu alias, historial, réplicas y recuerdos construyen continuidad real.' },
  { icon: 'i-lucide-trending-up', title: 'Mejora continua', copy: 'Feedback breve, asistencia y AAR para aprender después de cada jornada.' },
]
</script>

<template>
  <main>
    <section class="home-hero">
      <img src="/images/hero-squad.png" alt="Jugadores de airsoft avanzando por el campo de Terradillos">
      <div class="home-hero__shade" />
      <div class="container home-hero__content">
        <div class="home-hero__copy">
          <span class="live-pill"><i /> Inscripciones abiertas</span>
          <BrandLogo size="large" :linked="false" />
          <h1>Airsoft. Organización. Inmersión. Comunidad.</h1>
          <p>Todo lo que necesitas antes, durante y después de jugar en Terradillos 2.0, con una organización preparada para que solo tengas que preocuparte de disfrutar.</p>
          <div class="home-hero__actions">
            <NuxtLink to="/eventos" class="button button--primary">Ver próxima partida <UIcon name="i-lucide-arrow-right" /></NuxtLink>
            <NuxtLink to="/register?first=1" class="button button--ghost">Soy nuevo</NuxtLink>
          </div>
        </div>

        <article v-if="nextMatch" class="next-card">
          <header>
            <span>Próxima partida</span>
            <strong :class="{ scripted: nextMatch.type === 'SCRIPTED' }">{{ nextMatch.type === 'SCRIPTED' ? 'Partida guionizada' : 'Partida estándar' }}</strong>
          </header>
          <h2>{{ nextMatch.title }}</h2>
          <p><UIcon name="i-lucide-map-pin" /> {{ nextMatch.field.name }}</p>
          <div class="next-card__facts">
            <div><span>Fecha</span><strong>{{ formatDate(nextMatch.date, { day: 'numeric', month: 'long' }) }}</strong></div>
            <div><span>Hora</span><strong>{{ nextMatch.start_time }}</strong></div>
            <div><span>Precio</span><strong>{{ formatMoney(nextMatch.price) }}</strong></div>
            <div><span>Jugadores</span><strong>{{ nextMatch.registered }} / {{ nextMatch.capacity }}</strong></div>
          </div>
          <NuxtLink :to="`/eventos/${nextMatch.slug}`" class="button button--primary">Apuntarme a esta partida</NuxtLink>
          <small>Pago en efectivo el día de la partida</small>
        </article>
        <article v-else class="next-card next-card--loading">
          <span>{{ loading ? 'Cargando próxima partida…' : 'No hay partidas publicadas' }}</span>
        </article>
      </div>
    </section>

    <section class="pillars section--bordered">
      <div class="container pillars__grid"><article v-for="pillar in pillars" :key="pillar.title"><UIcon :name="pillar.icon" /><h2>{{ pillar.title }}</h2><p>{{ pillar.copy }}</p></article></div>
    </section>

    <section v-if="nextMatch" class="section day-modes">
      <div class="container">
        <div class="section-intro">
          <div><span class="eyebrow">Así será la jornada</span><h2>Modos de esta partida</h2></div>
          <p>Tres modos explicados sin letra pequeña. Empezamos calentando y después pasamos a los objetivos principales.</p>
        </div>
        <div class="mode-grid">
          <article v-for="mode in nextMatch.modes" :key="mode.id">
            <span>0{{ mode.order }}</span>
            <UIcon :name="mode.order === 1 ? 'i-lucide-activity' : 'i-lucide-flag'" />
            <div><small>{{ mode.description }}</small><h3>{{ mode.name }}</h3><p>{{ mode.rules }}</p></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section section--bordered easy-flow">
      <div class="container">
        <div class="section-intro">
          <div><span class="eyebrow">Fácil desde el móvil</span><h2>Apuntarte lleva menos de dos minutos</h2></div>
          <p>Tu alias es lo primero. El resto del formulario te guía paso a paso y puedes revisar todo antes de confirmar.</p>
        </div>
        <div class="step-grid">
          <article v-for="(step, index) in steps" :key="step.title"><span>0{{ index + 1 }}</span><UIcon :name="step.icon" /><h3>{{ step.title }}</h3><p>{{ step.copy }}</p></article>
        </div>
      </div>
    </section>

    <section class="cash-banner">
      <div class="container"><UIcon name="i-lucide-wallet-cards" /><div><span>Sin pasarela online</span><h2>Pagas en efectivo al llegar a Terradillos 2.0.</h2></div><NuxtLink to="/eventos" class="button button--ghost">Elegir partida</NuxtLink></div>
    </section>
  </main>
</template>

<style scoped>
.home-hero { position: relative; min-height: 780px; display: grid; align-items: end; overflow: hidden; padding: 150px 0 72px; }
.home-hero > img, .home-hero__shade { position: absolute; inset: 0; width: 100%; height: 100%; }
.home-hero > img { object-fit: cover; filter: saturate(.62) contrast(1.05); }
.home-hero__shade { background: linear-gradient(90deg, rgba(7,10,11,.96) 0%, rgba(7,10,11,.72) 48%, rgba(7,10,11,.22)), linear-gradient(0deg, #080b0c 0%, transparent 45%); }
.home-hero__content { position: relative; display: grid; grid-template-columns: 1.08fr .72fr; align-items: end; gap: clamp(40px, 7vw, 110px); }
.live-pill { display: inline-flex; align-items: center; gap: 9px; color: var(--olive-bright); font-size: .72rem; font-weight: 750; letter-spacing: .13em; text-transform: uppercase; }
.live-pill i { width: 8px; height: 8px; border-radius: 50%; background: currentColor; box-shadow: 0 0 0 6px rgba(167,182,138,.1); }
.home-hero__copy :deep(.brand-logo) { margin-top: 26px; }
.home-hero h1 { max-width: 780px; margin: 25px 0; font-family: var(--display); font-size: clamp(3.2rem, 6.4vw, 6.2rem); font-weight: 760; letter-spacing: -.04em; line-height: .86; text-transform: uppercase; }
.home-hero__copy > p { max-width: 650px; margin: 0; color: #c1c7c5; font-size: clamp(1rem, 1.5vw, 1.18rem); line-height: 1.65; }
.home-hero__actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 34px; }
.next-card { border: 1px solid var(--line-strong); background: rgba(12,17,19,.88); padding: clamp(22px, 3vw, 34px); backdrop-filter: blur(22px); }
.next-card header { display: flex; align-items: center; justify-content: space-between; gap: 14px; color: #899293; font-size: .66rem; letter-spacing: .1em; text-transform: uppercase; }
.next-card header strong { border: 1px solid rgba(167,182,138,.3); padding: 6px 8px; color: var(--olive-bright); font-size: .56rem; }
.next-card header strong.scripted { border-color: rgba(213,189,141,.4); color: var(--khaki); }
.next-card h2 { margin: 28px 0 8px; font-family: var(--display); font-size: clamp(2.3rem, 4vw, 3.5rem); font-weight: 700; line-height: .93; text-transform: uppercase; }
.next-card > p { display: flex; align-items: center; gap: 8px; margin: 0; color: #9ca4a3; font-size: .78rem; }
.next-card__facts { display: grid; grid-template-columns: 1fr 1fr; gap: 1px; margin: 25px 0; background: var(--line); }
.next-card__facts div { display: grid; gap: 7px; background: #111719; padding: 15px; }
.next-card__facts span { color: #778182; font-size: .56rem; letter-spacing: .1em; text-transform: uppercase; }
.next-card__facts strong { font-size: .84rem; }
.next-card .button { width: 100%; min-height: 56px; }
.next-card > small { display: block; margin-top: 13px; color: #7d8686; text-align: center; }
.next-card--loading { min-height: 350px; display: grid; place-items: center; color: #899293; }
.pillars { background: #0b0f10; }
.pillars__grid { display: grid; grid-template-columns: repeat(4, 1fr); }
.pillars article { min-height: 230px; border-right: 1px solid var(--line); padding: 30px 24px; }
.pillars article:first-child { border-left: 1px solid var(--line); }
.pillars svg { width: 30px; height: 30px; color: var(--olive-bright); }
.pillars h2 { margin: 56px 0 10px; font-family: var(--display); font-size: 1.45rem; line-height: 1; text-transform: uppercase; }
.pillars p { margin: 0; color: #858e8e; font-size: .72rem; line-height: 1.6; }
.section-intro { display: flex; align-items: end; justify-content: space-between; gap: 48px; margin-bottom: 42px; }
.section-intro h2 { max-width: 760px; margin: 16px 0 0; font-family: var(--display); font-size: clamp(3rem, 6vw, 5rem); font-weight: 700; letter-spacing: -.025em; line-height: .9; text-transform: uppercase; }
.section-intro > p { max-width: 420px; margin: 0; color: #8f9898; line-height: 1.7; }
.mode-grid { display: grid; grid-template-columns: repeat(3, 1fr); }
.mode-grid article { position: relative; min-height: 330px; display: grid; grid-template-columns: auto 1fr; align-content: space-between; gap: 24px; border: 1px solid var(--line); border-right: 0; background: #101618; padding: 26px; }
.mode-grid article:last-child { border-right: 1px solid var(--line); }
.mode-grid article > span { color: #596465; font-family: var(--display); font-size: 1.15rem; }
.mode-grid article > svg { justify-self: end; width: 26px; height: 26px; color: var(--olive-bright); }
.mode-grid article > div { grid-column: 1 / -1; }
.mode-grid small { color: var(--olive-bright); font-size: .59rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }
.mode-grid h3 { margin: 10px 0 13px; font-family: var(--display); font-size: 2.1rem; text-transform: uppercase; }
.mode-grid p { margin: 0; color: #929a9a; font-size: .82rem; line-height: 1.6; }
.step-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.step-grid article { position: relative; min-height: 260px; border: 1px solid var(--line); background: linear-gradient(145deg, #151c1f, #0f1416); padding: 25px; }
.step-grid article > span { position: absolute; top: 22px; right: 22px; color: #566061; font-family: var(--display); }
.step-grid svg { width: 34px; height: 34px; color: var(--olive-bright); }
.step-grid h3 { margin: 62px 0 12px; font-family: var(--display); font-size: 1.75rem; text-transform: uppercase; }
.step-grid p { margin: 0; color: #8d9696; line-height: 1.65; }
.cash-banner { border-top: 1px solid rgba(167,182,138,.25); border-bottom: 1px solid rgba(167,182,138,.25); background: rgba(135,147,107,.09); padding: 45px 0; }
.cash-banner .container { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 28px; }
.cash-banner svg { width: 42px; height: 42px; color: var(--olive-bright); }
.cash-banner span { color: var(--olive-bright); font-size: .6rem; font-weight: 750; letter-spacing: .12em; text-transform: uppercase; }
.cash-banner h2 { margin: 7px 0 0; font-family: var(--display); font-size: clamp(1.7rem, 4vw, 2.6rem); text-transform: uppercase; }
@media (max-width: 960px) { .home-hero__content { grid-template-columns: 1fr; } .next-card { max-width: 620px; } .pillars__grid { grid-template-columns: 1fr 1fr; } .pillars article:nth-child(3) { border-left: 1px solid var(--line); } .mode-grid { grid-template-columns: 1fr; } .mode-grid article { min-height: 230px; border-right: 1px solid var(--line); } }
@media (max-width: 700px) { .home-hero { min-height: auto; padding: 130px 0 50px; } .home-hero__shade { background: linear-gradient(0deg, #080b0c 0%, rgba(7,10,11,.65) 60%, rgba(7,10,11,.5)); } .home-hero h1 { font-size: clamp(3.25rem, 16vw, 5rem); } .home-hero__actions { display: grid; } .home-hero__actions .button { width: 100%; min-height: 54px; } .pillars__grid { grid-template-columns: 1fr; }.pillars article { min-height: 190px; border-left: 1px solid var(--line); }.pillars h2 { margin-top: 36px; } .section-intro { align-items: start; flex-direction: column; gap: 18px; } .step-grid { grid-template-columns: 1fr; } .cash-banner .container { grid-template-columns: auto 1fr; } .cash-banner .button { grid-column: 1 / -1; width: 100%; } }
</style>
