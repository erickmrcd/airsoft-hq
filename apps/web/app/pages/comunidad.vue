<script setup lang="ts">
useSeoMeta({
  title: 'Comunidad',
  description: 'Canales, recursos y puntos de encuentro de la comunidad Iberian Ops Project.',
})

const channels = [
  { icon: 'i-lucide-send', label: 'Convocatorias', title: 'Telegram Partidas', copy: 'Apertura de plazas, fechas y comunicaciones operativas. Solo información de organización.', meta: '1.240 miembros', action: 'Abrir canal', featured: true },
  { icon: 'i-lucide-messages-square', label: 'Comunidad', title: 'Telegram Chat', copy: 'Resuelve dudas, conoce jugadores y encuentra una escuadra antes del evento.', meta: 'Conversación activa', action: 'Unirme al chat' },
  { icon: 'i-lucide-instagram', label: 'Crónicas visuales', title: 'Instagram', copy: 'Fotografías, resúmenes y próximos despliegues desde el terreno.', meta: '@iberianopsproject', action: 'Ver perfil' },
]

const resources = [
  { icon: 'i-lucide-map-pin', index: '01', title: 'Campo de juego', copy: 'Cómo llegar, accesos, aparcamiento y zonas de servicio.', to: '#campo' },
  { icon: 'i-lucide-shield-check', index: '02', title: 'Nuestro alquiler', copy: 'Packs completos para empezar con seguridad y asesoramiento.', to: '/alquiler' },
  { icon: 'i-lucide-book-open-check', index: '03', title: 'Normativa', copy: 'Potencias, distancias, conducta y protocolos comunes.', to: '/normativa' },
  { icon: 'i-lucide-library', index: '04', title: 'Campopedia', copy: 'Roles, terminología y procedimientos de una operación IOP.', to: '/normativa' },
  { icon: 'i-lucide-headphones', index: '05', title: 'Contacto', copy: 'Habla con organización para resolver cualquier duda.', to: '#contacto' },
]

const values = [
  { number: '01', title: 'Juego limpio', copy: 'La confianza entre jugadores sostiene cada dinámica y cada resultado.' },
  { number: '02', title: 'Seguridad', copy: 'Reglas conocidas, controles rigurosos y organización siempre presente.' },
  { number: '03', title: 'Comunidad', copy: 'Competimos dentro del escenario; fuera de él construimos equipo.' },
]
</script>

<template>
  <main>
    <PageHero eyebrow="Red IOP" title="Tu escuadra empieza aquí" copy="Canales oficiales, recursos de campo y una comunidad que comparte una forma más organizada de vivir el airsoft." image="/images/hero-squad.png" index="IOP / 03">
      <a href="#canales" class="button button--primary community-cta">Entrar en la red <UIcon name="i-lucide-arrow-down" /></a>
    </PageHero>

    <section id="canales" class="section channels">
      <div class="container">
        <SectionHeading eyebrow="Canales oficiales" title="Mantente en frecuencia" copy="Cada canal tiene un propósito claro. Información operativa donde importa; conversación abierta donde suma." />
        <div class="channels__grid">
          <a v-for="channel in channels" :key="channel.title" href="#" class="channel-card" :class="{ 'channel-card--featured': channel.featured }">
            <span class="channel-card__label">{{ channel.label }}</span><UIcon :name="channel.icon" class="channel-card__icon" /><div><h2>{{ channel.title }}</h2><p>{{ channel.copy }}</p></div><div class="channel-card__footer"><span>{{ channel.meta }}</span><strong>{{ channel.action }} <UIcon name="i-lucide-arrow-up-right" /></strong></div>
          </a>
        </div>
      </div>
    </section>

    <section class="section resources section--bordered grid-lines">
      <div class="container">
        <SectionHeading eyebrow="Puesto de mando" title="Todo lo que necesitas" copy="La antigua colección de enlaces convertida en una entrada clara a todos los servicios de Iberian Ops Project." />
        <div class="resources__grid">
          <NuxtLink v-for="resource in resources" :key="resource.title" :to="resource.to" class="resource-link"><span>{{ resource.index }}</span><UIcon :name="resource.icon" /><div><h3>{{ resource.title }}</h3><p>{{ resource.copy }}</p></div><UIcon name="i-lucide-arrow-up-right" class="resource-link__arrow" /></NuxtLink>
        </div>
      </div>
    </section>

    <section id="campo" class="section field">
      <div class="container field__layout">
        <div class="field__map grid-lines"><span class="field__north">N</span><div class="field__rings"><i /><i /><i /></div><div class="field__pin"><span><UIcon name="i-lucide-map-pin" /></span><strong>TERRADILLOS 2.0</strong><small>40.8378518° N / 5.541386° W</small></div><span class="field__sector">TERRADILLOS<br>SALAMANCA</span></div>
        <div class="field__copy"><span class="eyebrow">Campo principal</span><h2>Terradillos 2.0.</h2><p>El campo habitual de Iberian Ops Project combina bosque, claros y zonas de objetivo en un entorno preparado para partidas estándar y guionizadas.</p><dl><div><dt>Ubicación</dt><dd>37882 Terradillos, Salamanca</dd></div><div><dt>Acceso</dt><dd>Vehículo · Parking habilitado</dd></div><div><dt>Servicios</dt><dd>Zona segura · Crono · Recarga</dd></div></dl><a href="https://www.google.com/maps/place/37882+Terradillos,+Salamanca/@40.8550027,-5.555034,340m/data=!3m1!1e3!4m6!3m5!1s0xd3f3d428fda70d3:0xfec8f1975f2f9c0a!8m2!3d40.8378518!4d-5.541386" target="_blank" rel="noopener" class="button button--primary">Cómo llegar <UIcon name="i-lucide-navigation" /></a></div>
      </div>
    </section>

    <section class="section values section--bordered">
      <div class="container"><SectionHeading eyebrow="Código común" title="Lo que nos mantiene unidos" /><div class="values__grid"><article v-for="value in values" :key="value.number"><span>{{ value.number }}</span><h3>{{ value.title }}</h3><p>{{ value.copy }}</p></article></div></div>
    </section>

    <section id="contacto" class="community-footer">
      <img src="/images/event-op-beach.png" alt="Comunidad reunida durante una operación">
      <div class="community-footer__shade" />
      <div class="container community-footer__inner"><span class="eyebrow">Siguiente paso</span><h2>¿Aún no conoces a nadie?</h2><p>Entra al chat, preséntate y te ayudaremos a encontrar una partida y una escuadra adecuadas a tu experiencia.</p><a href="#" class="button button--primary">Unirme a la comunidad <UIcon name="i-lucide-send" /></a></div>
    </section>
  </main>
</template>

<style scoped>
.community-cta { width: fit-content; margin-top: 30px; }
.channels__grid { display: grid; grid-template-columns: 1.3fr 1fr 1fr; gap: 18px; }
.channel-card { display: grid; min-height: 440px; align-content: space-between; overflow: hidden; border: 1px solid var(--line); background: linear-gradient(145deg, #141b1e, #0e1315); padding: 30px; transition: 200ms ease; }
.channel-card:hover { border-color: rgba(167,182,138,.4); transform: translateY(-4px); }
.channel-card--featured { background: linear-gradient(145deg, rgba(135,147,107,.22), #111719 58%); }
.channel-card__label { color: #737d7e; font-size: .57rem; font-weight: 720; letter-spacing: .14em; text-transform: uppercase; }
.channel-card__icon { width: 46px; height: 46px; margin: 55px 0 38px; color: var(--olive-bright); }
.channel-card h2 { margin: 0 0 14px; font-family: var(--display); font-size: clamp(2rem, 3vw, 3.1rem); font-weight: 680; line-height: .92; text-transform: uppercase; }
.channel-card p { margin: 0; color: #8d9798; font-size: .76rem; line-height: 1.65; }
.channel-card__footer { display: flex; align-items: center; justify-content: space-between; gap: 18px; border-top: 1px solid var(--line); margin-top: 34px; padding-top: 20px; }
.channel-card__footer span { color: #6f797a; font-size: .57rem; text-transform: uppercase; }
.channel-card__footer strong { display: flex; align-items: center; gap: 7px; color: var(--olive-bright); font-size: .6rem; letter-spacing: .08em; text-transform: uppercase; }
.resources { background-color: #0b0f10; }
.resources__grid { display: grid; grid-template-columns: repeat(3, 1fr); border-top: 1px solid var(--line); border-left: 1px solid var(--line); }
.resource-link { position: relative; display: grid; min-height: 260px; align-content: space-between; border-right: 1px solid var(--line); border-bottom: 1px solid var(--line); background: rgba(8,11,12,.75); padding: 28px; }
.resource-link > span { position: absolute; top: 22px; right: 23px; color: #505a5b; font-family: var(--display); font-size: .67rem; }
.resource-link > svg:first-of-type { width: 34px; height: 34px; color: var(--olive-bright); }
.resource-link h3 { margin: 48px 0 10px; font-family: var(--display); font-size: 1.75rem; font-weight: 660; text-transform: uppercase; }
.resource-link p { max-width: 290px; margin: 0; color: #7f898a; font-size: .72rem; line-height: 1.55; }
.resource-link__arrow { position: absolute; right: 24px; bottom: 26px; color: #5c6667; transition: 160ms ease; }
.resource-link:hover { background: rgba(135,147,107,.09); }
.resource-link:hover .resource-link__arrow { color: var(--olive-bright); transform: translate(2px,-2px); }
.field { background: linear-gradient(125deg, #0e1416, #080b0c); }
.field__layout { display: grid; grid-template-columns: 1.2fr .8fr; align-items: center; gap: 8vw; }
.field__map { position: relative; min-height: 590px; overflow: hidden; border: 1px solid var(--line); background-color: #101719; }
.field__map::before { position: absolute; inset: 0; background: radial-gradient(ellipse at center, transparent, #0a0e0f 85%); content: ''; }
.field__north, .field__sector { position: absolute; z-index: 1; color: #627071; font-family: var(--display); font-size: .65rem; letter-spacing: .16em; }
.field__north { top: 24px; left: 50%; }
.field__sector { right: 24px; bottom: 24px; line-height: 1.7; text-align: right; }
.field__rings { position: absolute; top: 50%; left: 50%; width: 420px; height: 420px; transform: translate(-50%,-50%); }
.field__rings i { position: absolute; inset: 0; border: 1px solid rgba(167,182,138,.1); border-radius: 50%; }
.field__rings i:nth-child(2) { inset: 70px; }.field__rings i:nth-child(3) { inset: 140px; }
.field__pin { position: absolute; z-index: 2; top: 50%; left: 50%; display: grid; place-items: center; transform: translate(-50%,-50%); }
.field__pin > span { display: grid; width: 62px; height: 62px; place-items: center; border: 1px solid var(--olive); border-radius: 50%; background: rgba(135,147,107,.12); color: var(--olive-bright); }
.field__pin strong { margin-top: 16px; font-family: var(--display); font-size: 1.2rem; letter-spacing: .08em; }
.field__pin small { margin-top: 6px; color: #6d7878; font-size: .51rem; letter-spacing: .12em; }
.field__copy h2 { margin: 22px 0 28px; font-family: var(--display); font-size: clamp(3rem, 5vw, 4.8rem); font-weight: 680; line-height: .9; text-transform: uppercase; }
.field__copy > p { color: #909a9b; font-size: .87rem; line-height: 1.8; }
.field dl { margin: 34px 0; border-top: 1px solid var(--line); }
.field dl div { display: grid; grid-template-columns: 100px 1fr; gap: 20px; border-bottom: 1px solid var(--line); padding: 15px 0; }
.field dt { color: #697374; font-size: .58rem; letter-spacing: .1em; text-transform: uppercase; }
.field dd { margin: 0; color: #c6cbc8; font-size: .7rem; }
.values__grid { display: grid; grid-template-columns: repeat(3, 1fr); }
.values article { border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); border-right: 1px solid var(--line); padding: 28px; }
.values article:first-child { border-left: 1px solid var(--line); }
.values article > span { color: var(--olive-bright); font-family: var(--display); font-size: .68rem; }
.values h3 { margin: 70px 0 15px; font-family: var(--display); font-size: 2.3rem; font-weight: 650; text-transform: uppercase; }
.values p { margin: 0; color: #858f90; font-size: .76rem; line-height: 1.65; }
.community-footer { position: relative; min-height: 620px; display: flex; align-items: center; overflow: hidden; border-top: 1px solid var(--line); }
.community-footer > img, .community-footer__shade { position: absolute; inset: 0; width: 100%; height: 100%; }
.community-footer > img { object-fit: cover; filter: saturate(.5); }
.community-footer__shade { background: linear-gradient(90deg, rgba(6,9,10,.96), rgba(6,9,10,.55), rgba(6,9,10,.42)); }
.community-footer__inner { position: relative; z-index: 1; }
.community-footer h2 { max-width: 730px; margin: 22px 0; font-family: var(--display); font-size: clamp(3.3rem, 6vw, 6rem); font-weight: 680; line-height: .87; text-transform: uppercase; }
.community-footer p { max-width: 560px; margin: 0 0 30px; color: #b4bab8; font-size: .85rem; line-height: 1.75; }
@media (max-width: 900px) { .channels__grid { grid-template-columns: 1fr 1fr; } .channel-card--featured { grid-column: 1 / -1; } .resources__grid { grid-template-columns: 1fr 1fr; } .field__layout { grid-template-columns: 1fr; } }
@media (max-width: 620px) { .channels__grid, .resources__grid, .values__grid { grid-template-columns: 1fr; } .channel-card--featured { grid-column: auto; } .channel-card { min-height: 390px; } .resource-link { min-height: 220px; } .field__map { min-height: 450px; } .field__rings { width: 330px; height: 330px; } .values article { border-left: 1px solid var(--line); } }
</style>
