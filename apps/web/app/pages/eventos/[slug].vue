<script setup lang="ts">
import { events, getEventBySlug } from '~/data/events'

const route = useRoute()
const event = computed(() => getEventBySlug(String(route.params.slug)))
const relatedEvent = events[1]!

if (!event.value) {
  throw createError({ statusCode: 404, statusMessage: 'Operación no encontrada' })
}

useSeoMeta({
  title: () => event.value?.title ?? 'Operación',
  description: () => event.value?.description ?? '',
})

const factions = [
  { code: 'ALFA', name: 'Task Force Lynx', color: '#9cab7f', spots: '7 plazas', copy: 'Reconocimiento, control de altura y comunicaciones.' },
  { code: 'BRAVO', name: 'Iron Vultures', color: '#b59b6a', spots: '11 plazas', copy: 'Defensa en profundidad, logística y contraataque.' },
]

const requirements = [
  { icon: 'i-lucide-shield', title: 'Protección ocular', copy: 'Homologada EN166B o equivalente durante toda la operación.' },
  { icon: 'i-lucide-gauge', title: 'Cronógrafo', copy: 'Todas las réplicas serán verificadas antes del despliegue.' },
  { icon: 'i-lucide-radio', title: 'Comunicaciones', copy: 'Radio PMR recomendada; obligatoria para líderes de escuadra.' },
  { icon: 'i-lucide-droplets', title: 'Autonomía', copy: 'Agua, alimento y batería para ocho horas en terreno.' },
]

const faqs = [
  { question: '¿Puedo participar si es mi primera operación?', answer: 'Sí, si ya conoces las reglas básicas de airsoft. Te asignaremos a una escuadra con experiencia y tendrás un briefing específico.' },
  { question: '¿Cómo se asignan las facciones?', answer: 'Puedes indicar preferencia al inscribirte. La organización equilibra experiencia, número de jugadores y necesidades narrativas.' },
  { question: '¿Qué ocurre si no puedo asistir?', answer: 'Las cancelaciones con más de siete días se convierten en saldo para otro evento. Después de ese plazo, la plaza puede transferirse.' },
]

const copied = ref(false)
const shareEvent = async () => {
  if (import.meta.client && navigator.share) {
    await navigator.share({ title: event.value?.title, url: window.location.href })
    return
  }
  if (import.meta.client) {
    await navigator.clipboard?.writeText(window.location.href)
    copied.value = true
    setTimeout(() => { copied.value = false }, 1800)
  }
}
</script>

<template>
  <main v-if="event">
    <section class="event-hero">
      <img :src="event.image" :alt="event.title">
      <div class="event-hero__shade" />
      <div class="container event-hero__inner">
        <NuxtLink to="/eventos" class="event-hero__back"><UIcon name="i-lucide-arrow-left" /> Volver al calendario</NuxtLink>
        <div class="event-hero__content">
          <div class="event-hero__tags"><span v-for="tag in event.tags" :key="tag">{{ tag }}</span></div>
          <h1 class="page-title">{{ event.title }}</h1>
          <p>{{ event.subtitle }}</p>
        </div>
        <div class="event-hero__code"><span>Archivo operativo</span><strong>OP-017 / 26</strong></div>
      </div>
    </section>

    <section class="operation-bar">
      <div class="container operation-bar__grid">
        <div><UIcon name="i-lucide-calendar-days" /><span>Fecha<strong>{{ event.date }}</strong></span></div>
        <div><UIcon name="i-lucide-clock-3" /><span>Despliegue<strong>08:00 – 18:00 H</strong></span></div>
        <div><UIcon name="i-lucide-map-pin" /><span>Localización<strong>{{ event.location }}</strong></span></div>
        <div><UIcon name="i-lucide-users" /><span>Disponibilidad<strong>{{ event.spots }} / {{ event.capacity }} plazas</strong></span></div>
      </div>
    </section>

    <section class="section briefing">
      <div class="container briefing__layout">
        <article class="briefing__main">
          <span class="eyebrow">Briefing de misión</span>
          <h2>La red de comunicaciones ha caído.</h2>
          <p class="briefing__lead">Tras semanas de interferencias, el repetidor de Black Ridge ha dejado de responder. Dos fuerzas convergen sobre la cresta con órdenes incompatibles y una ventana operativa mínima.</p>
          <p>La operación combina control territorial, recursos limitados y objetivos encadenados. Cada decisión altera la información disponible para la siguiente fase. No habrá una ruta única: el mando, las comunicaciones y la iniciativa de cada escuadra determinarán el resultado.</p>
          <blockquote>“Controla la altura. Protege la señal. Mantén a tu escuadra en movimiento.”<span>Directiva de mando / Fase 01</span></blockquote>

          <div class="objectives">
            <h3>Objetivos operativos</h3>
            <div><span>01</span><p><strong>Restablecer la red</strong>Localizar tres nodos de comunicaciones y asegurar su alimentación.</p></div>
            <div><span>02</span><p><strong>Controlar el corredor</strong>Mantener abiertas las rutas de enlace entre base y primera línea.</p></div>
            <div><span>03</span><p><strong>Extraer inteligencia</strong>Recuperar el registro cifrado antes del cierre de ventana.</p></div>
          </div>
        </article>

        <aside class="register-card">
          <div class="register-card__status"><i /> {{ event.statusLabel }}</div>
          <span class="register-card__label">Acceso individual</span>
          <div class="register-card__price"><strong>{{ event.price }}€</strong><span>por operador</span></div>
          <div class="register-card__capacity"><span><b>{{ event.spots }}</b> plazas disponibles</span><div><i :style="{ width: `${Math.max(8, event.spots / event.capacity * 100)}%` }" /></div></div>
          <dl><div><dt>Modalidad</dt><dd>{{ event.mode }}</dd></div><div><dt>Nivel</dt><dd>{{ event.level }}</dd></div><div><dt>Edad mínima</dt><dd>18 años</dd></div><div><dt>Cierre</dt><dd>15 oct · 22:00</dd></div></dl>
          <NuxtLink to="/panel" class="button button--primary">Inscribirme <UIcon name="i-lucide-arrow-right" /></NuxtLink>
          <button class="register-card__share" type="button" @click="shareEvent"><UIcon :name="copied ? 'i-lucide-check' : 'i-lucide-share-2'" /> {{ copied ? 'Enlace copiado' : 'Compartir operación' }}</button>
          <small>La inscripción implica aceptar la normativa general y específica.</small>
        </aside>
      </div>
    </section>

    <section class="section factions section--bordered grid-lines">
      <div class="container">
        <SectionHeading eyebrow="Orden de batalla" title="Elige tu facción" copy="Dos doctrinas, un mismo terreno. La organización confirmará tu asignación definitiva antes del evento." />
        <div class="factions__grid">
          <article v-for="faction in factions" :key="faction.code" :style="{ '--faction': faction.color }">
            <span>{{ faction.code }}</span><UIcon name="i-lucide-shield" /><div><h3>{{ faction.name }}</h3><p>{{ faction.copy }}</p></div><strong>{{ faction.spots }}</strong>
          </article>
        </div>
      </div>
    </section>

    <section class="section requirements">
      <div class="container">
        <SectionHeading eyebrow="Antes de desplegar" title="Requisitos y equipo" copy="Prepara tu material con tiempo. Si necesitas equipo completo, puedes añadir un pack de alquiler durante la inscripción." link-label="Consultar normativa" link-to="/normativa" />
        <div class="requirements__grid"><article v-for="item in requirements" :key="item.title"><UIcon :name="item.icon" /><h3>{{ item.title }}</h3><p>{{ item.copy }}</p></article></div>
      </div>
    </section>

    <section class="section docs section--bordered">
      <div class="container docs__layout">
        <div><span class="eyebrow">Documentación</span><h2>Archivos de operación</h2><p>Revisa estos documentos antes de completar tu inscripción. El briefing final estará disponible 72 horas antes del despliegue.</p></div>
        <div class="docs__list">
          <a href="#"><UIcon name="i-lucide-file-text" /><span><strong>Normativa específica Black Ridge</strong><small>PDF · 2.4 MB · Rev. 02</small></span><UIcon name="i-lucide-download" /></a>
          <a href="#"><UIcon name="i-lucide-map" /><span><strong>Mapa general de sectores</strong><small>PDF · 6.1 MB · Actualizado</small></span><UIcon name="i-lucide-download" /></a>
          <a href="#"><UIcon name="i-lucide-clipboard-list" /><span><strong>Lista de equipo recomendado</strong><small>PDF · 740 KB · Rev. 01</small></span><UIcon name="i-lucide-download" /></a>
        </div>
      </div>
    </section>

    <section class="section faq">
      <div class="container faq__layout"><div><span class="eyebrow">Información útil</span><h2>Preguntas frecuentes</h2></div><div class="faq__list"><details v-for="(faq, index) in faqs" :key="faq.question" :open="index === 0"><summary>{{ faq.question }}<UIcon name="i-lucide-plus" /></summary><p>{{ faq.answer }}</p></details></div></div>
    </section>

    <section class="related section--bordered"><div class="container"><SectionHeading eyebrow="Siguiente despliegue" title="Continúa la temporada" link-label="Ver todos" link-to="/eventos" /><EventCard :event="relatedEvent" horizontal /></div></section>
  </main>
</template>

<style scoped>
.event-hero { position: relative; min-height: 720px; display: flex; align-items: flex-end; overflow: hidden; }
.event-hero > img, .event-hero__shade { position: absolute; inset: 0; width: 100%; height: 100%; }
.event-hero > img { object-fit: cover; filter: saturate(.62); }
.event-hero__shade { background: linear-gradient(90deg, rgba(5, 8, 9, .92), rgba(5, 8, 9, .25)), linear-gradient(0deg, #080b0c, transparent 68%); }
.event-hero__inner { position: relative; z-index: 1; display: grid; grid-template-columns: 1fr auto; align-items: end; gap: 40px; padding-top: 160px; padding-bottom: 72px; }
.event-hero__back { position: absolute; top: 135px; left: 20px; display: flex; align-items: center; gap: 8px; color: #b1b8b7; font-size: .64rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }
.event-hero__tags { display: flex; gap: 8px; margin-bottom: 24px; }
.event-hero__tags span { border: 1px solid rgba(255,255,255,.22); background: rgba(5,8,9,.44); padding: 6px 9px; color: #c8cdca; font-size: .58rem; font-weight: 730; letter-spacing: .1em; text-transform: uppercase; backdrop-filter: blur(10px); }
.event-hero__content p { margin: 22px 0 0; color: var(--olive-bright); font-size: .86rem; font-weight: 680; letter-spacing: .08em; text-transform: uppercase; }
.event-hero__code { display: grid; gap: 8px; border-left: 1px solid var(--olive); padding-left: 18px; }
.event-hero__code span { color: #687273; font-size: .53rem; letter-spacing: .13em; text-transform: uppercase; }
.event-hero__code strong { font-family: var(--display); font-size: 1rem; letter-spacing: .08em; }
.operation-bar { border-bottom: 1px solid var(--line); background: #0b0f10; }
.operation-bar__grid { display: grid; grid-template-columns: repeat(4, 1fr); }
.operation-bar__grid > div { display: flex; min-height: 116px; align-items: center; gap: 15px; border-right: 1px solid var(--line); padding: 24px; }
.operation-bar__grid > div:first-child { border-left: 1px solid var(--line); }
.operation-bar svg { flex: 0 0 auto; color: var(--olive-bright); }
.operation-bar span { display: grid; gap: 6px; color: #697374; font-size: .54rem; letter-spacing: .12em; text-transform: uppercase; }
.operation-bar strong { color: #d6dad7; font-size: .69rem; letter-spacing: .02em; }
.briefing__layout { display: grid; grid-template-columns: minmax(0, 1fr) 370px; align-items: start; gap: 9vw; }
.briefing__main h2, .docs h2, .faq h2 { max-width: 800px; margin: 24px 0 30px; font-family: var(--display); font-size: clamp(3rem, 5.6vw, 5rem); font-weight: 680; line-height: .9; text-transform: uppercase; }
.briefing__main > p { max-width: 740px; color: #8f999a; font-size: .9rem; line-height: 1.85; }
.briefing__main .briefing__lead { color: #d3d7d3; font-size: 1.08rem; }
blockquote { margin: 42px 0; border-left: 2px solid var(--olive); background: linear-gradient(90deg, rgba(135,147,107,.1), transparent); padding: 26px 28px; color: #d6dbd5; font-family: var(--display); font-size: 1.5rem; font-weight: 550; letter-spacing: .02em; text-transform: uppercase; }
blockquote span { display: block; margin-top: 12px; color: #778182; font-family: var(--body); font-size: .55rem; letter-spacing: .12em; }
.objectives { margin-top: 54px; }
.objectives h3 { margin: 0 0 18px; font-family: var(--display); font-size: 1.6rem; text-transform: uppercase; }
.objectives > div { display: grid; grid-template-columns: 54px 1fr; gap: 20px; border-top: 1px solid var(--line); padding: 20px 0; }
.objectives > div:last-child { border-bottom: 1px solid var(--line); }
.objectives span { color: var(--olive-bright); font-family: var(--display); }
.objectives p { display: grid; gap: 5px; margin: 0; color: #8e9899; font-size: .78rem; line-height: 1.5; }
.objectives strong { color: #d8dcd8; font-size: .82rem; }
.register-card { position: sticky; top: 24px; display: grid; border: 1px solid var(--line-strong); background: linear-gradient(145deg, #182024, #101517); padding: 28px; box-shadow: 0 24px 70px rgba(0,0,0,.28); }
.register-card__status { display: flex; align-items: center; gap: 9px; color: var(--warning); font-size: .62rem; font-weight: 750; letter-spacing: .1em; text-transform: uppercase; }
.register-card__status i { width: 7px; height: 7px; border-radius: 50%; background: currentColor; box-shadow: 0 0 0 5px rgba(208,167,95,.08); }
.register-card__label { margin-top: 32px; color: #697374; font-size: .56rem; letter-spacing: .12em; text-transform: uppercase; }
.register-card__price { display: flex; align-items: end; gap: 11px; margin: 4px 0 25px; }
.register-card__price strong { font-family: var(--display); font-size: 4.3rem; font-weight: 680; line-height: 1; }
.register-card__price span { margin-bottom: 10px; color: #747e7f; font-size: .63rem; }
.register-card__capacity > span { display: flex; justify-content: space-between; color: #8d9797; font-size: .64rem; }
.register-card__capacity b { color: var(--olive-bright); }
.register-card__capacity > div { height: 3px; margin-top: 10px; background: #293134; }
.register-card__capacity i { display: block; height: 100%; background: var(--olive-bright); }
.register-card dl { display: grid; gap: 0; margin: 24px 0; border-top: 1px solid var(--line); }
.register-card dl div { display: flex; justify-content: space-between; border-bottom: 1px solid var(--line); padding: 12px 0; }
.register-card dt { color: #717b7c; font-size: .6rem; text-transform: uppercase; }
.register-card dd { margin: 0; color: #c8ccca; font-size: .67rem; }
.register-card__share { display: flex; min-height: 42px; align-items: center; justify-content: center; gap: 9px; border: 0; background: transparent; color: #9ba3a3; font-size: .62rem; font-weight: 700; letter-spacing: .09em; text-transform: uppercase; cursor: pointer; }
.register-card small { border-top: 1px solid var(--line); padding-top: 15px; color: #687172; font-size: .55rem; line-height: 1.5; text-align: center; }
.factions { background-color: #0b0f10; }
.factions__grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.factions article { position: relative; display: grid; min-height: 230px; grid-template-columns: auto 1fr auto; align-items: center; gap: 25px; overflow: hidden; border: 1px solid var(--line); background: rgba(11,15,16,.8); padding: 34px; }
.factions article::before { position: absolute; top: 0; right: 0; left: 0; height: 3px; background: var(--faction); content: ''; }
.factions article > span { position: absolute; top: 22px; right: 24px; color: #5f696a; font-family: var(--display); font-size: .64rem; letter-spacing: .15em; }
.factions article > svg { width: 55px; height: 55px; color: var(--faction); }
.factions h3 { margin: 0 0 8px; font-family: var(--display); font-size: 2rem; text-transform: uppercase; }
.factions p { max-width: 330px; margin: 0; color: #879192; font-size: .74rem; line-height: 1.55; }
.factions article > strong { align-self: end; color: var(--faction); font-size: .62rem; letter-spacing: .1em; text-transform: uppercase; }
.requirements__grid { display: grid; grid-template-columns: repeat(4, 1fr); }
.requirements article { min-height: 250px; border: 1px solid var(--line); border-right: 0; padding: 28px; }
.requirements article:last-child { border-right: 1px solid var(--line); }
.requirements article svg { width: 32px; height: 32px; margin-bottom: 54px; color: var(--olive-bright); }
.requirements h3 { margin: 0 0 12px; font-family: var(--display); font-size: 1.35rem; text-transform: uppercase; }
.requirements p { margin: 0; color: #808a8b; font-size: .72rem; line-height: 1.6; }
.docs { background: linear-gradient(145deg, #12191c, #0b0f10); }
.docs__layout { display: grid; grid-template-columns: .8fr 1.2fr; gap: 8vw; }
.docs h2 { font-size: clamp(2.8rem, 4vw, 4rem); }
.docs__layout > div:first-child p { max-width: 480px; color: #8c9697; font-size: .84rem; line-height: 1.75; }
.docs__list { border-top: 1px solid var(--line); }
.docs__list a { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 18px; border-bottom: 1px solid var(--line); padding: 22px 8px; transition: background 160ms ease; }
.docs__list a:hover { background: rgba(135,147,107,.06); }
.docs__list a > svg { color: var(--olive-bright); }
.docs__list span { display: grid; gap: 6px; }
.docs__list strong { font-size: .76rem; }
.docs__list small { color: #6e7879; font-size: .57rem; letter-spacing: .08em; text-transform: uppercase; }
.faq__layout { display: grid; grid-template-columns: .65fr 1.35fr; gap: 8vw; }
.faq h2 { font-size: clamp(2.8rem, 4vw, 4rem); }
.faq__list { border-top: 1px solid var(--line); }
.faq details { border-bottom: 1px solid var(--line); }
.faq summary { display: flex; min-height: 76px; align-items: center; justify-content: space-between; gap: 20px; color: #d1d5d2; font-size: .8rem; font-weight: 650; cursor: pointer; list-style: none; }
.faq summary::-webkit-details-marker { display: none; }
.faq details[open] summary svg { transform: rotate(45deg); }
.faq summary svg { color: var(--olive-bright); transition: 150ms ease; }
.faq details p { max-width: 720px; margin: -3px 0 24px; color: #899394; font-size: .78rem; line-height: 1.7; }
.related { padding: 104px 0; background: #0b0f10; }
@media (max-width: 920px) { .operation-bar__grid { grid-template-columns: 1fr 1fr; } .briefing__layout { grid-template-columns: 1fr; } .register-card { position: static; } .requirements__grid { grid-template-columns: 1fr 1fr; } .requirements article:nth-child(2) { border-right: 1px solid var(--line); } }
@media (max-width: 680px) { .event-hero { min-height: 620px; } .event-hero__inner { grid-template-columns: 1fr; padding-bottom: 50px; } .event-hero__back { top: 118px; left: 14px; } .event-hero__code { display: none; } .operation-bar__grid { grid-template-columns: 1fr 1fr; } .operation-bar__grid > div { min-height: 105px; padding: 15px; } .operation-bar strong { font-size: .6rem; } .factions__grid, .docs__layout, .faq__layout { grid-template-columns: 1fr; } .factions article { grid-template-columns: auto 1fr; min-height: 210px; padding: 26px; } .factions article > strong { grid-column: 2; } .requirements__grid { grid-template-columns: 1fr; } .requirements article { min-height: 220px; border-right: 1px solid var(--line); } .requirements article svg { margin-bottom: 38px; } .related { padding: 72px 0; } }
</style>
