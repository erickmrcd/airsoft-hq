<script setup lang="ts">
import { events } from '~/data/events'

useSeoMeta({
  title: 'Operaciones de airsoft con propósito',
  description: 'Eventos, comunidad, normativa y recursos de Iberian Ops Project.',
})

const quickLinks = [
  { icon: 'i-lucide-map-pin', title: 'Campo de juego', copy: 'Ubicación, acceso y zonas de servicio.', to: '/comunidad#campo' },
  { icon: 'i-lucide-shield-check', title: 'Nuestro alquiler', copy: 'Todo lo necesario para tu primera operación.', to: '/alquiler' },
  { icon: 'i-lucide-calendar-days', title: 'Telegram Partidas', copy: 'Convocatorias y plazas en tiempo real.', to: '/comunidad' },
  { icon: 'i-lucide-messages-square', title: 'Telegram Chat', copy: 'Comunidad, dudas y formación de escuadras.', to: '/comunidad' },
  { icon: 'i-lucide-shopping-bag', title: 'Compras', copy: 'Merchandising y material seleccionado.', to: '/tienda' },
  { icon: 'i-lucide-book-open-check', title: 'Normativa', copy: 'Reglas comunes para una experiencia segura.', to: '/normativa' },
  { icon: 'i-lucide-library', title: 'Campopedia', copy: 'Conceptos, roles y procedimientos IOP.', to: '/normativa' },
  { icon: 'i-lucide-instagram', title: 'Instagram', copy: 'Crónicas visuales de cada despliegue.', to: '/comunidad' },
]

const steps = [
  { number: '01', icon: 'i-lucide-user-round-plus', title: 'Crea tu perfil', copy: 'Datos básicos, experiencia y documentación en un único lugar.' },
  { number: '02', icon: 'i-lucide-crosshair', title: 'Elige operación', copy: 'Consulta nivel, modalidad, plazas y condiciones antes de entrar.' },
  { number: '03', icon: 'i-lucide-clipboard-check', title: 'Prepara el despliegue', copy: 'Revisa briefing, normativa, equipo y asignación de facción.' },
  { number: '04', icon: 'i-lucide-flag', title: 'Juega en equipo', copy: 'Llega acreditado, integra tu escuadra y vive la operación.' },
]
</script>

<template>
  <main>
    <section class="hero">
      <img class="hero__image" src="/images/hero-squad.png" alt="Escuadra de airsoft avanzando por una dehesa salmantina">
      <div class="hero__overlay" />
      <div class="hero__coordinates">40.9701° N &nbsp; / &nbsp; 5.6635° W</div>

      <div class="container hero__inner">
        <div class="hero__content">
          <span class="hero__season"><i /> Temporada 26/27 · Operaciones activas</span>
          <h1 class="display-title">Más que una partida.<br><em>Una operación.</em></h1>
          <p>Airsoft organizado, inmersivo y profesional. Entra en una comunidad donde cada jugador cuenta y cada misión tiene propósito.</p>
          <div class="hero__actions">
            <NuxtLink to="/eventos" class="button button--primary">Ver operaciones <UIcon name="i-lucide-arrow-right" /></NuxtLink>
            <NuxtLink to="/comunidad" class="button button--ghost">Únete a la comunidad</NuxtLink>
          </div>
        </div>

        <NuxtLink to="/eventos/operacion-black-ridge" class="hero-brief surface">
          <div class="hero-brief__top"><span>Próxima operación</span><b>OP-017</b></div>
          <div class="hero-brief__date"><strong>19</strong><span>OCT<br>2026</span></div>
          <div><span class="hero-brief__status">Últimas plazas</span><h2>Black Ridge</h2><p>Control de altura · Episodio I</p></div>
          <dl><div><dt>Localización</dt><dd>Sierra de Béjar</dd></div><div><dt>Despliegue</dt><dd>08:00 H</dd></div><div><dt>Plazas</dt><dd>18 / 96</dd></div></dl>
          <span class="hero-brief__link">Ver briefing <UIcon name="i-lucide-arrow-up-right" /></span>
        </NuxtLink>
      </div>

      <div class="hero__scroll"><span>Explorar plataforma</span><i /></div>
    </section>

    <section class="metrics">
      <div class="container metrics__grid">
        <div><strong>+640</strong><span>Operadores activos</span></div>
        <div><strong>48</strong><span>Operaciones realizadas</span></div>
        <div><strong>9</strong><span>Años de comunidad</span></div>
        <div class="metrics__signal"><span><i /> Estado de red</span><strong>Operativa</strong></div>
      </div>
    </section>

    <section class="section operations">
      <div class="container">
        <SectionHeading eyebrow="Próximos despliegues" title="Elige tu próxima operación" copy="Partidas diseñadas con objetivos claros, organización previa y formatos para distintos niveles de experiencia." link-label="Ver calendario completo" link-to="/eventos" />
        <div class="operations__grid"><EventCard v-for="event in events.slice(0, 3)" :key="event.slug" :event="event" /></div>
      </div>
    </section>

    <section class="section manifesto section--bordered">
      <div class="container manifesto__grid">
        <div class="manifesto__visual">
          <img src="/images/event-black-ridge.png" alt="Operadores coordinando una misión en la sierra">
          <div class="manifesto__stamp"><strong>IOP</strong><span>Est. 2017<br>Salamanca</span></div>
          <span class="manifesto__caption">Disciplina · Respeto · Inmersión</span>
        </div>
        <div class="manifesto__copy">
          <span class="eyebrow">Quiénes somos</span>
          <h2>Una comunidad creada para jugar mejor.</h2>
          <p class="manifesto__lead">Iberian Ops Project nace para convertir una afición compartida en experiencias memorables, seguras y bien coordinadas.</p>
          <p>No buscamos simular un ejército. Diseñamos escenarios donde la comunicación, la toma de decisiones y el juego limpio importan tanto como acertar un objetivo.</p>
          <div class="manifesto__values"><div><strong>01</strong><span>Organización antes, durante y después.</span></div><div><strong>02</strong><span>Seguridad sin excepciones.</span></div><div><strong>03</strong><span>Inmersión al servicio del juego.</span></div></div>
          <NuxtLink to="/comunidad" class="button button--ghost">Conocer la comunidad <UIcon name="i-lucide-arrow-right" /></NuxtLink>
        </div>
      </div>
    </section>

    <section class="section quick-access">
      <div class="container">
        <SectionHeading eyebrow="Centro de operaciones" title="Todo IOP, en un solo lugar" copy="La información que antes estaba dispersa ahora forma parte de una plataforma clara, útil y preparada para crecer." />
        <div class="quick-grid">
          <NuxtLink v-for="(link, index) in quickLinks" :key="link.title" :to="link.to" class="quick-card">
            <span class="quick-card__number">0{{ index + 1 }}</span><UIcon :name="link.icon" class="quick-card__icon" /><div><h3>{{ link.title }}</h3><p>{{ link.copy }}</p></div><UIcon name="i-lucide-arrow-up-right" class="quick-card__arrow" />
          </NuxtLink>
        </div>
      </div>
    </section>

    <section class="section process grid-lines">
      <div class="container">
        <SectionHeading eyebrow="Tu primera misión" title="Del registro al terreno" copy="Cuatro pasos sencillos para llegar preparado y centrarte en lo importante: jugar con tu equipo." />
        <div class="process__grid">
          <article v-for="step in steps" :key="step.number" class="process-card"><span>{{ step.number }}</span><UIcon :name="step.icon" /><h3>{{ step.title }}</h3><p>{{ step.copy }}</p></article>
        </div>
      </div>
    </section>

    <section class="section resources section--bordered">
      <div class="container resources__grid">
        <article class="resource-card resource-card--rules"><span class="eyebrow">Seguridad primero</span><h2>Normativa y recursos de campo</h2><p>Potencias, distancias, roles, señales y procedimientos explicados antes de cada operación.</p><NuxtLink to="/normativa">Abrir centro documental <UIcon name="i-lucide-arrow-right" /></NuxtLink><UIcon name="i-lucide-shield-check" class="resource-card__watermark" /></article>
        <article class="resource-card resource-card--rental"><img src="/images/rental-kit.png" alt="Equipo completo de alquiler de airsoft"><div><span class="eyebrow">Primera vez</span><h2>Ven sin equipo. Sal con experiencia.</h2><p>Packs completos, ajuste asistido y briefing específico para nuevos jugadores.</p><NuxtLink to="/alquiler">Ver packs de alquiler <UIcon name="i-lucide-arrow-right" /></NuxtLink></div></article>
      </div>
    </section>

    <section class="section gallery">
      <div class="container">
        <SectionHeading eyebrow="Después de la acción" title="Historias desde el terreno" copy="Cada operación deja decisiones, equipos y momentos que merecen formar parte de la crónica IOP." link-label="Seguir en Instagram" link-to="/comunidad" />
        <div class="gallery__grid"><figure class="gallery__large"><img src="/images/event-op-beach.png" alt="Operación de airsoft junto a la ribera del Tormes"><figcaption>OP: Tormes · Incursión fluvial</figcaption></figure><figure><img src="/images/hero-squad.png" alt="Escuadra en bosque"><figcaption>Sunday Ops · Formación</figcaption></figure><figure><img src="/images/event-black-ridge.png" alt="Briefing de escuadra"><figcaption>Black Ridge · Reconocimiento</figcaption></figure></div>
      </div>
    </section>

    <section class="final-cta">
      <div class="container final-cta__inner"><div><span class="eyebrow">Tu próxima historia empieza aquí</span><h2>¿Listo para entrar<br>en operaciones?</h2></div><div><p>Consulta el calendario, elige tu nivel y reserva plaza en tu próxima experiencia IOP.</p><NuxtLink to="/eventos" class="button button--primary">Explorar eventos <UIcon name="i-lucide-arrow-right" /></NuxtLink></div></div>
    </section>
  </main>
</template>

<style scoped>
.hero { position: relative; min-height: 920px; display: flex; align-items: center; overflow: hidden; background: #080b0c; }
.hero__image, .hero__overlay { position: absolute; inset: 0; width: 100%; height: 100%; }
.hero__image { object-fit: cover; object-position: center; animation: hero-in 1.4s ease-out both; }
.hero__overlay { background: linear-gradient(90deg, rgba(5, 8, 9, .98) 0%, rgba(5, 8, 9, .82) 36%, rgba(5, 8, 9, .28) 70%, rgba(5, 8, 9, .5) 100%), linear-gradient(0deg, #080b0c 0%, transparent 28%); }
.hero__inner { position: relative; z-index: 2; display: grid; grid-template-columns: minmax(0, 1.35fr) 360px; align-items: end; gap: 90px; padding-top: 170px; padding-bottom: 120px; }
.hero__content { max-width: 780px; animation: content-in .8s .15s ease-out both; }
.hero__season { display: inline-flex; align-items: center; gap: 10px; margin-bottom: 30px; color: #bac1bc; font-size: .68rem; font-weight: 750; letter-spacing: .15em; text-transform: uppercase; }
.hero__season i, .metrics__signal i { width: 7px; height: 7px; border-radius: 50%; background: var(--olive-bright); box-shadow: 0 0 0 5px rgba(167, 182, 138, .1); }
.display-title em { color: var(--olive-bright); font-style: normal; }
.hero__content > p { max-width: 630px; margin: 30px 0 34px; color: #bbc1c0; font-size: 1.02rem; line-height: 1.75; }
.hero__actions { display: flex; flex-wrap: wrap; gap: 12px; }
.hero-brief { display: grid; gap: 22px; padding: 26px; color: var(--paper); animation: content-in .8s .35s ease-out both; }
.hero-brief__top { display: flex; justify-content: space-between; color: #8f9898; font-size: .58rem; font-weight: 750; letter-spacing: .14em; text-transform: uppercase; }
.hero-brief__top b { color: var(--olive-bright); }
.hero-brief__date { display: flex; align-items: center; gap: 11px; }
.hero-brief__date strong { font-family: var(--display); font-size: 4.3rem; line-height: .8; }
.hero-brief__date span { color: var(--muted); font-size: .66rem; font-weight: 760; line-height: 1.45; }
.hero-brief__status { color: var(--warning); font-size: .59rem; font-weight: 760; letter-spacing: .1em; text-transform: uppercase; }
.hero-brief h2 { margin: 8px 0 0; font-family: var(--display); font-size: 2.6rem; font-weight: 680; line-height: .9; text-transform: uppercase; }
.hero-brief p { margin: 8px 0 0; color: #929b9b; font-size: .72rem; }
.hero-brief dl { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 0; padding: 18px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.hero-brief dt { color: #6f797a; font-size: .53rem; letter-spacing: .1em; text-transform: uppercase; }
.hero-brief dd { margin: 5px 0 0; font-size: .7rem; }
.hero-brief__link { display: flex; align-items: center; justify-content: space-between; color: var(--olive-bright); font-size: .66rem; font-weight: 750; letter-spacing: .09em; text-transform: uppercase; }
.hero__coordinates { position: absolute; z-index: 2; top: 50%; right: -58px; color: rgba(255, 255, 255, .35); font-size: .55rem; letter-spacing: .18em; transform: rotate(90deg); }
.hero__scroll { position: absolute; z-index: 2; bottom: 25px; left: 50%; display: flex; align-items: center; gap: 15px; color: #697273; font-size: .55rem; letter-spacing: .14em; text-transform: uppercase; transform: translateX(-50%); }
.hero__scroll i { width: 54px; height: 1px; background: linear-gradient(90deg, var(--olive), transparent); }
.metrics { position: relative; z-index: 3; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); background: rgba(9, 13, 14, .93); }
.metrics__grid { display: grid; grid-template-columns: repeat(3, 1fr) 1.25fr; }
.metrics__grid > div { display: grid; min-height: 124px; align-content: center; border-right: 1px solid var(--line); padding: 20px 34px; }
.metrics__grid > div:first-child { border-left: 1px solid var(--line); }
.metrics strong { font-family: var(--display); font-size: 2.1rem; font-weight: 650; }
.metrics span { color: #7f898a; font-size: .6rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }
.metrics__signal { grid-template-columns: 1fr auto; align-items: center; }
.metrics__signal span { display: flex; align-items: center; gap: 10px; }
.metrics__signal strong { color: var(--olive-bright); font-family: var(--body); font-size: .68rem; letter-spacing: .12em; text-transform: uppercase; }
.operations__grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
.manifesto { background: linear-gradient(135deg, #0b0f10, #111719); }
.manifesto__grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(380px, .85fr); align-items: center; gap: 8vw; }
.manifesto__visual { position: relative; min-height: 620px; }
.manifesto__visual img { width: 100%; height: 620px; object-fit: cover; filter: saturate(.65) contrast(1.08); }
.manifesto__visual::after { position: absolute; inset: 18px -18px -18px 18px; z-index: -1; border: 1px solid rgba(167, 182, 138, .22); content: ""; }
.manifesto__stamp { position: absolute; right: -40px; bottom: 52px; display: flex; width: 170px; height: 96px; align-items: center; gap: 15px; border: 1px solid var(--line-strong); background: rgba(8, 11, 12, .9); padding: 18px; backdrop-filter: blur(12px); }
.manifesto__stamp strong { color: var(--olive-bright); font-family: var(--display); font-size: 2rem; }
.manifesto__stamp span { border-left: 1px solid var(--line); padding-left: 14px; color: var(--muted); font-size: .57rem; line-height: 1.6; text-transform: uppercase; }
.manifesto__caption { position: absolute; bottom: -27px; left: 0; color: #677172; font-size: .54rem; letter-spacing: .14em; text-transform: uppercase; }
.manifesto__copy h2, .resource-card h2, .final-cta h2 { margin: 20px 0 28px; font-family: var(--display); font-size: clamp(3rem, 5.5vw, 5rem); font-weight: 680; letter-spacing: -.025em; line-height: .9; text-transform: uppercase; }
.manifesto__copy p { color: #949d9e; font-size: .88rem; line-height: 1.8; }
.manifesto__copy .manifesto__lead { color: #d6d9d5; font-size: 1.08rem; }
.manifesto__values { display: grid; gap: 0; margin: 34px 0; border-top: 1px solid var(--line); }
.manifesto__values div { display: grid; grid-template-columns: 42px 1fr; gap: 14px; border-bottom: 1px solid var(--line); padding: 15px 0; }
.manifesto__values strong { color: var(--olive-bright); font-family: var(--display); font-weight: 600; }
.manifesto__values span { color: #aab1b1; font-size: .75rem; }
.quick-grid { display: grid; grid-template-columns: repeat(4, 1fr); border-top: 1px solid var(--line); border-left: 1px solid var(--line); }
.quick-card { position: relative; display: grid; min-height: 230px; align-content: space-between; border-right: 1px solid var(--line); border-bottom: 1px solid var(--line); padding: 25px; transition: background 180ms ease; }
.quick-card:hover { background: rgba(135, 147, 107, .08); }
.quick-card__number { position: absolute; top: 20px; right: 20px; color: #4f595a; font-family: var(--display); font-size: .7rem; }
.quick-card__icon { width: 29px; height: 29px; color: var(--olive-bright); }
.quick-card h3 { margin: 28px 0 8px; font-family: var(--display); font-size: 1.55rem; font-weight: 650; text-transform: uppercase; }
.quick-card p { margin: 0; color: #818b8c; font-size: .72rem; line-height: 1.55; }
.quick-card__arrow { position: absolute; right: 22px; bottom: 24px; color: #697273; transition: 160ms ease; }
.quick-card:hover .quick-card__arrow { color: var(--olive-bright); transform: translate(2px, -2px); }
.process { border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); background-color: #0b0f10; }
.process__grid { display: grid; grid-template-columns: repeat(4, 1fr); }
.process-card { min-height: 310px; border: 1px solid var(--line); border-right: 0; background: rgba(8, 11, 12, .72); padding: 28px; }
.process-card:last-child { border-right: 1px solid var(--line); }
.process-card > span { display: block; color: #4d5657; font-family: var(--display); font-size: .75rem; }
.process-card > svg { width: 34px; height: 34px; margin: 48px 0 28px; color: var(--olive-bright); }
.process-card h3 { margin: 0 0 12px; font-family: var(--display); font-size: 1.7rem; font-weight: 660; text-transform: uppercase; }
.process-card p { margin: 0; color: #858f90; font-size: .76rem; line-height: 1.65; }
.resources__grid { display: grid; grid-template-columns: .85fr 1.15fr; gap: 20px; }
.resource-card { position: relative; min-height: 540px; overflow: hidden; border: 1px solid var(--line); }
.resource-card--rules { display: flex; align-items: flex-start; flex-direction: column; justify-content: flex-end; background: linear-gradient(145deg, #162126, #0d1214); padding: 44px; }
.resource-card h2 { max-width: 560px; margin-bottom: 22px; font-size: clamp(2.8rem, 4.5vw, 4.2rem); }
.resource-card p { max-width: 520px; margin: 0 0 28px; color: #9ca5a6; font-size: .84rem; line-height: 1.7; }
.resource-card a { display: inline-flex; align-items: center; gap: 10px; color: var(--olive-bright); font-size: .68rem; font-weight: 760; letter-spacing: .1em; text-transform: uppercase; }
.resource-card__watermark { position: absolute; top: 50px; right: 50px; width: 160px; height: 160px; color: rgba(167, 182, 138, .08); }
.resource-card--rental img { width: 100%; height: 100%; object-fit: cover; }
.resource-card--rental::after { position: absolute; inset: 0; background: linear-gradient(to top, rgba(7, 10, 11, .97), rgba(7, 10, 11, .05) 72%); content: ""; }
.resource-card--rental > div { position: absolute; z-index: 1; right: 0; bottom: 0; left: 0; padding: 44px; }
.gallery__grid { display: grid; grid-template-columns: 1.45fr 1fr; grid-template-rows: 260px 260px; gap: 14px; }
.gallery figure { position: relative; min-height: 0; overflow: hidden; margin: 0; }
.gallery__large { grid-row: 1 / 3; }
.gallery img { width: 100%; height: 100%; object-fit: cover; filter: saturate(.68); transition: 400ms ease; }
.gallery figure:hover img { filter: saturate(.9); transform: scale(1.025); }
.gallery figcaption { position: absolute; right: 0; bottom: 0; left: 0; padding: 60px 20px 18px; background: linear-gradient(transparent, rgba(5, 8, 9, .9)); color: #c6ccca; font-size: .64rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }
.final-cta { border-top: 1px solid var(--line); background: radial-gradient(circle at 70% 30%, rgba(135, 147, 107, .12), transparent 30rem), #0a0e0f; padding: 100px 0; }
.final-cta__inner { display: grid; grid-template-columns: 1.4fr .6fr; align-items: end; gap: 80px; }
.final-cta h2 { margin-bottom: 0; }
.final-cta__inner > div:last-child { display: grid; gap: 28px; }
.final-cta p { margin: 0; color: #9ba4a5; font-size: .9rem; line-height: 1.7; }
.final-cta .button { width: fit-content; }
@keyframes hero-in { from { opacity: .3; transform: scale(1.04); } to { opacity: 1; transform: scale(1); } }
@keyframes content-in { from { opacity: 0; transform: translateY(24px); } to { opacity: 1; transform: none; } }
@media (max-width: 1080px) { .hero__inner { grid-template-columns: 1fr 320px; gap: 40px; } .operations__grid { grid-template-columns: repeat(2, 1fr); } .operations__grid > :last-child { display: none; } .quick-grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 860px) { .hero { min-height: auto; } .hero__inner { grid-template-columns: 1fr; padding-top: 180px; } .hero-brief { max-width: 520px; } .metrics__grid { grid-template-columns: 1fr 1fr; } .metrics__grid > div { border-bottom: 1px solid var(--line); } .manifesto__grid { grid-template-columns: 1fr; gap: 90px; } .manifesto__visual { width: calc(100% - 18px); } .process__grid { grid-template-columns: 1fr 1fr; } .process-card:nth-child(2) { border-right: 1px solid var(--line); } .resources__grid, .final-cta__inner { grid-template-columns: 1fr; } }
@media (max-width: 640px) { .hero__inner { padding-top: 150px; padding-bottom: 100px; } .hero__content > p { font-size: .9rem; } .hero__actions { display: grid; } .hero__actions .button { width: 100%; } .hero-brief { padding: 22px; } .hero__coordinates { display: none; } .metrics__grid { grid-template-columns: 1fr 1fr; } .metrics__grid > div { min-height: 104px; padding: 18px; } .metrics__signal { grid-column: 1 / -1; } .operations__grid { grid-template-columns: 1fr; } .operations__grid > :last-child { display: block; } .manifesto__visual, .manifesto__visual img { min-height: 430px; height: 430px; } .manifesto__stamp { right: -12px; } .quick-grid { grid-template-columns: 1fr; } .quick-card { min-height: 190px; } .process__grid { grid-template-columns: 1fr; } .process-card { min-height: 260px; border-right: 1px solid var(--line); } .process-card > svg { margin: 34px 0 24px; } .resource-card { min-height: 480px; } .resource-card--rules, .resource-card--rental > div { padding: 28px; } .gallery__grid { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; } .gallery figure { min-width: 88%; height: 430px; scroll-snap-align: center; } .final-cta { padding: 74px 0; } .final-cta__inner { gap: 34px; } }
</style>
