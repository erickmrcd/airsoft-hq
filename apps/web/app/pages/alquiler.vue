<script setup lang="ts">
useSeoMeta({
  title: 'Alquiler de equipo',
  description: 'Packs de alquiler de airsoft y acompañamiento para nuevos jugadores IOP.',
})

const activePack = ref(1)
const packs = [
  { name: 'Essential', price: 18, label: 'Equipo básico', description: 'Para jugadores que ya disponen de ropa y calzado adecuados.', items: ['Réplica AEG', 'Cargador mid-cap', 'Protección facial', '1.000 bolas BIO'] },
  { name: 'Operator', price: 26, label: 'Más elegido', description: 'Una configuración completa y equilibrada para tu primera operación.', items: ['Todo Essential', 'Chaleco portaequipo', '2 cargadores extra', 'Guantes tácticos'], featured: true },
  { name: 'Full Deploy', price: 38, label: 'Sin preocupaciones', description: 'Autonomía completa y equipamiento preparado para operaciones largas.', items: ['Todo Operator', 'Uniforme completo', 'Radio PMR', 'Batería adicional'] },
]

const equipment = [
  { icon: 'i-lucide-crosshair', title: 'Réplica AEG', copy: 'Configuración fiable, revisada y ajustada a potencia de fusilero.' },
  { icon: 'i-lucide-glasses', title: 'Protección', copy: 'Gafas homologadas y máscara facial con ajuste asistido.' },
  { icon: 'i-lucide-shirt', title: 'Porte y uniforme', copy: 'Chaleco regulable, guantes y uniformidad según disponibilidad.' },
  { icon: 'i-lucide-radio', title: 'Accesorios', copy: 'Radio, cargadores, baterías y consumibles para ampliar autonomía.' },
]

const steps = [
  { number: '01', title: 'Elige evento', copy: 'Comprueba que la convocatoria admite pack de alquiler.' },
  { number: '02', title: 'Añade tu pack', copy: 'Indica talla y experiencia durante la inscripción.' },
  { number: '03', title: 'Recoge y ajusta', copy: 'Te entregamos el equipo revisado antes del briefing.' },
  { number: '04', title: 'Juega acompañado', copy: 'Un marshal te ayudará con cualquier incidencia.' },
]

const faqs = [
  { question: '¿Necesito experiencia previa?', answer: 'No. El equipo de organización explica el manejo seguro de la réplica, las reglas básicas y el funcionamiento del evento.' },
  { question: '¿Qué debo traer yo?', answer: 'Calzado de montaña con sujeción, ropa resistente, agua y documentación personal. Recomendamos traer una muda.' },
  { question: '¿Puedo reservar solo una réplica?', answer: 'Sí, sujeto a disponibilidad. Escríbenos indicando el evento y el material exacto que necesitas.' },
  { question: '¿Se exige depósito?', answer: 'No se exige depósito en eventos IOP, pero el usuario es responsable del uso correcto y de devolver todo el material.' },
]
</script>

<template>
  <main>
    <section class="rental-hero">
      <img src="/images/rental-kit.png" alt="Pack completo de alquiler para airsoft">
      <div class="rental-hero__shade" />
      <div class="container rental-hero__inner">
        <div class="rental-hero__copy"><span class="eyebrow">Primera operación</span><h1 class="page-title">Ven sin equipo.<br><em>Sal con experiencia.</em></h1><p>Material revisado, protección homologada y acompañamiento en terreno. Tú trae las ganas; nosotros preparamos el despliegue.</p><a href="#packs" class="button button--primary">Ver packs <UIcon name="i-lucide-arrow-down" /></a></div>
        <div class="rental-hero__badge"><UIcon name="i-lucide-shield-check" /><div><strong>100%</strong><span>Equipo revisado<br>antes de cada uso</span></div></div>
      </div>
    </section>

    <section class="rental-strip"><div class="container"><span><UIcon name="i-lucide-check" /> Protección homologada</span><span><UIcon name="i-lucide-check" /> Ajuste asistido</span><span><UIcon name="i-lucide-check" /> Bolas BIO incluidas</span><span><UIcon name="i-lucide-check" /> Soporte en campo</span></div></section>

    <section id="packs" class="section packs">
      <div class="container"><SectionHeading eyebrow="Configuraciones" title="Elige cómo desplegar" copy="Todos los packs se reservan junto con tu inscripción y se entregan listos para pasar el cronógrafo." /><div class="packs__grid">
        <article v-for="(pack, index) in packs" :key="pack.name" :class="{ 'pack-card--featured': pack.featured, 'pack-card--active': activePack === index }" class="pack-card" @click="activePack = index">
          <div class="pack-card__top"><span>{{ pack.label }}</span><i :class="{ active: activePack === index }" /></div><h2>{{ pack.name }}</h2><p>{{ pack.description }}</p><div class="pack-card__price"><strong>{{ pack.price }}€</strong><span>/ evento</span></div><ul><li v-for="item in pack.items" :key="item"><UIcon name="i-lucide-check" />{{ item }}</li></ul><button class="button" :class="pack.featured ? 'button--primary' : 'button--ghost'" type="button">Seleccionar pack</button>
        </article>
      </div></div>
    </section>

    <section class="section equipment section--bordered grid-lines"><div class="container"><SectionHeading eyebrow="Inventario" title="Material preparado para jugar" copy="No alquilamos una caja cerrada: ajustamos cada elemento y explicamos su uso antes de entrar al campo." /><div class="equipment__grid"><article v-for="item in equipment" :key="item.title"><UIcon :name="item.icon" /><span>Incluido según pack</span><h3>{{ item.title }}</h3><p>{{ item.copy }}</p></article></div></div></section>

    <section class="section first-time">
      <div class="container first-time__layout"><div class="first-time__visual"><img src="/images/hero-squad.png" alt="Jugadores recibiendo instrucciones antes de una partida"><span>Briefing de iniciación · 25 min</span></div><div class="first-time__copy"><span class="eyebrow">Nunca has jugado</span><h2>No necesitas saberlo todo para empezar bien.</h2><p>Antes del despliegue practicaremos postura segura, manipulación, recarga, comunicación de impactos y señales de emergencia.</p><div class="first-time__points"><span><UIcon name="i-lucide-user-check" /> Asignación a escuadra con experiencia</span><span><UIcon name="i-lucide-badge-check" /> Instructor durante la preparación</span><span><UIcon name="i-lucide-heart-handshake" /> Formato adaptado a nuevos jugadores</span></div></div></div>
    </section>

    <section class="section process section--bordered"><div class="container"><SectionHeading eyebrow="Proceso de reserva" title="De cero al terreno" /><div class="process__grid"><article v-for="step in steps" :key="step.number"><span>{{ step.number }}</span><h3>{{ step.title }}</h3><p>{{ step.copy }}</p></article></div></div></section>

    <section class="section rental-faq"><div class="container rental-faq__layout"><div><span class="eyebrow">Antes de reservar</span><h2>Preguntas frecuentes</h2><p>Si tu duda depende de un evento concreto, contacta con organización indicando la fecha.</p></div><div><details v-for="(faq, index) in faqs" :key="faq.question" :open="index === 0"><summary>{{ faq.question }}<UIcon name="i-lucide-plus" /></summary><p>{{ faq.answer }}</p></details></div></div></section>

    <section class="rental-cta"><div class="container rental-cta__inner"><div><span class="eyebrow">Disponibilidad limitada</span><h2>Reserva equipo con tu plaza.</h2><p>Consulta el próximo evento compatible con alquiler o habla con nosotros para un grupo privado.</p></div><div><NuxtLink to="/eventos" class="button button--primary">Ver eventos <UIcon name="i-lucide-arrow-right" /></NuxtLink><a href="#" class="button button--ghost">Consultar disponibilidad</a></div></div></section>
  </main>
</template>

<style scoped>
.rental-hero { position: relative; min-height: 820px; display: flex; align-items: center; overflow: hidden; }
.rental-hero > img, .rental-hero__shade { position: absolute; inset: 0; width: 100%; height: 100%; }
.rental-hero > img { object-fit: cover; object-position: center; filter: saturate(.6); }
.rental-hero__shade { background: linear-gradient(90deg, rgba(5,8,9,.98), rgba(5,8,9,.7) 52%, rgba(5,8,9,.25)), linear-gradient(0deg, #080b0c, transparent 50%); }
.rental-hero__inner { position: relative; z-index: 1; display: grid; grid-template-columns: 1fr auto; align-items: end; gap: 50px; padding-top: 170px; padding-bottom: 100px; }
.rental-hero__copy { max-width: 820px; }
.rental-hero h1 { margin-top: 26px; }
.rental-hero h1 em { color: var(--olive-bright); font-style: normal; }
.rental-hero__copy > p { max-width: 620px; margin: 28px 0 32px; color: #b1b8b7; font-size: .94rem; line-height: 1.75; }
.rental-hero__badge { display: flex; align-items: center; gap: 18px; border: 1px solid var(--line-strong); background: rgba(8,11,12,.72); padding: 22px; backdrop-filter: blur(14px); }
.rental-hero__badge > svg { width: 38px; height: 38px; color: var(--olive-bright); }
.rental-hero__badge > div { display: grid; }
.rental-hero__badge strong { font-family: var(--display); font-size: 1.8rem; line-height: 1; }
.rental-hero__badge span { margin-top: 4px; color: #818b8c; font-size: .56rem; line-height: 1.5; text-transform: uppercase; }
.rental-strip { border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); background: #0b0f10; }
.rental-strip .container { display: grid; grid-template-columns: repeat(4, 1fr); }
.rental-strip span { display: flex; min-height: 82px; align-items: center; gap: 10px; border-right: 1px solid var(--line); padding: 18px 24px; color: #9da5a4; font-size: .63rem; font-weight: 680; letter-spacing: .06em; text-transform: uppercase; }
.rental-strip span:first-child { border-left: 1px solid var(--line); }
.rental-strip svg { color: var(--olive-bright); }
.packs__grid { display: grid; grid-template-columns: repeat(3, 1fr); align-items: stretch; gap: 18px; }
.pack-card { position: relative; display: grid; border: 1px solid var(--line); background: #111719; padding: 30px; cursor: pointer; transition: 180ms ease; }
.pack-card:hover, .pack-card--active { border-color: rgba(167,182,138,.5); transform: translateY(-3px); }
.pack-card--featured { background: linear-gradient(145deg, rgba(135,147,107,.2), #111719 55%); }
.pack-card--featured::before { position: absolute; top: 0; right: 0; left: 0; height: 3px; background: var(--olive-bright); content: ''; }
.pack-card__top { display: flex; align-items: center; justify-content: space-between; color: var(--olive-bright); font-size: .58rem; font-weight: 720; letter-spacing: .12em; text-transform: uppercase; }
.pack-card__top i { width: 15px; height: 15px; border: 1px solid #596364; border-radius: 50%; }
.pack-card__top i.active { border: 4px solid var(--olive-bright); }
.pack-card h2 { margin: 65px 0 10px; font-family: var(--display); font-size: 2.7rem; font-weight: 680; text-transform: uppercase; }
.pack-card > p { min-height: 55px; margin: 0; color: #849091; font-size: .74rem; line-height: 1.6; }
.pack-card__price { display: flex; align-items: end; gap: 8px; margin: 30px 0 22px; }
.pack-card__price strong { font-family: var(--display); font-size: 3.5rem; line-height: .9; }
.pack-card__price span { color: #737e7f; font-size: .6rem; }
.pack-card ul { display: grid; gap: 13px; margin: 0 0 30px; border-top: 1px solid var(--line); padding: 22px 0 0; list-style: none; }
.pack-card li { display: flex; align-items: center; gap: 9px; color: #aab1af; font-size: .7rem; }
.pack-card li svg { color: var(--olive-bright); }
.pack-card .button { align-self: end; }
.equipment { background-color: #0b0f10; }
.equipment__grid { display: grid; grid-template-columns: repeat(4, 1fr); }
.equipment article { min-height: 290px; border: 1px solid var(--line); border-right: 0; background: rgba(8,11,12,.76); padding: 27px; }
.equipment article:last-child { border-right: 1px solid var(--line); }
.equipment article > svg { width: 38px; height: 38px; margin-bottom: 32px; color: var(--olive-bright); }
.equipment article > span { display: block; color: #626d6e; font-size: .52rem; letter-spacing: .1em; text-transform: uppercase; }
.equipment h3 { margin: 50px 0 11px; font-family: var(--display); font-size: 1.65rem; text-transform: uppercase; }
.equipment p { margin: 0; color: #7c8788; font-size: .71rem; line-height: 1.6; }
.first-time { background: linear-gradient(130deg, #0d1214, #12191c); }
.first-time__layout { display: grid; grid-template-columns: 1.1fr .9fr; align-items: center; gap: 8vw; }
.first-time__visual { position: relative; }
.first-time__visual img { width: 100%; height: 600px; object-fit: cover; filter: saturate(.55); }
.first-time__visual > span { position: absolute; right: 0; bottom: 0; left: 0; border-top: 1px solid var(--line); background: rgba(8,11,12,.78); padding: 18px; color: #939d9d; font-size: .56rem; letter-spacing: .1em; text-transform: uppercase; backdrop-filter: blur(12px); }
.first-time h2, .rental-faq h2, .rental-cta h2 { margin: 22px 0 28px; font-family: var(--display); font-size: clamp(3rem, 5vw, 4.8rem); font-weight: 680; line-height: .9; text-transform: uppercase; }
.first-time__copy > p { color: #909a9b; font-size: .84rem; line-height: 1.8; }
.first-time__points { display: grid; gap: 0; margin-top: 34px; border-top: 1px solid var(--line); }
.first-time__points span { display: flex; align-items: center; gap: 12px; border-bottom: 1px solid var(--line); padding: 15px 0; color: #b5bcba; font-size: .7rem; }
.first-time__points svg { color: var(--olive-bright); }
.process__grid { display: grid; grid-template-columns: repeat(4, 1fr); }
.process article { min-height: 240px; border-top: 1px solid var(--line); border-right: 1px solid var(--line); border-bottom: 1px solid var(--line); padding: 26px; }
.process article:first-child { border-left: 1px solid var(--line); }
.process article > span { color: var(--olive-bright); font-family: var(--display); font-size: .7rem; }
.process h3 { margin: 74px 0 10px; font-family: var(--display); font-size: 1.55rem; text-transform: uppercase; }
.process p { margin: 0; color: #7f898a; font-size: .7rem; line-height: 1.6; }
.rental-faq { background: #0b0f10; }
.rental-faq__layout { display: grid; grid-template-columns: .75fr 1.25fr; gap: 8vw; }
.rental-faq__layout > div:first-child p { max-width: 410px; color: #7f898a; font-size: .78rem; line-height: 1.7; }
.rental-faq details { border-top: 1px solid var(--line); }
.rental-faq details:last-child { border-bottom: 1px solid var(--line); }
.rental-faq summary { display: flex; min-height: 73px; align-items: center; justify-content: space-between; gap: 20px; color: #d0d5d1; font-size: .78rem; font-weight: 650; cursor: pointer; list-style: none; }
.rental-faq summary::-webkit-details-marker { display: none; }
.rental-faq summary svg { color: var(--olive-bright); }
.rental-faq details[open] summary svg { transform: rotate(45deg); }
.rental-faq details p { margin: -2px 0 23px; color: #849091; font-size: .75rem; line-height: 1.7; }
.rental-cta { border-top: 1px solid var(--line); background: radial-gradient(circle at 80% 30%, rgba(135,147,107,.13), transparent 28rem), #101618; padding: 90px 0; }
.rental-cta__inner { display: grid; grid-template-columns: 1fr auto; align-items: end; gap: 60px; }
.rental-cta h2 { margin-bottom: 16px; }
.rental-cta p { max-width: 600px; margin: 0; color: #899394; font-size: .8rem; line-height: 1.7; }
.rental-cta__inner > div:last-child { display: flex; flex-wrap: wrap; gap: 10px; }
@media (max-width: 900px) { .packs__grid { grid-template-columns: 1fr 1fr; } .pack-card:last-child { grid-column: 1 / -1; } .equipment__grid, .process__grid { grid-template-columns: 1fr 1fr; } .equipment article:nth-child(2) { border-right: 1px solid var(--line); } .first-time__layout, .rental-faq__layout { grid-template-columns: 1fr; } }
@media (max-width: 640px) { .rental-hero { min-height: 760px; } .rental-hero__inner { grid-template-columns: 1fr; padding-top: 150px; padding-bottom: 70px; } .rental-hero__badge { display: none; } .rental-strip .container { grid-template-columns: 1fr 1fr; } .rental-strip span { min-height: 72px; padding: 14px 10px; font-size: .54rem; } .packs__grid, .equipment__grid, .process__grid { grid-template-columns: 1fr; } .pack-card:last-child { grid-column: auto; } .equipment article { border-right: 1px solid var(--line); } .first-time__visual img { height: 430px; } .rental-cta__inner { grid-template-columns: 1fr; } .rental-cta__inner > div:last-child { display: grid; } }
</style>
