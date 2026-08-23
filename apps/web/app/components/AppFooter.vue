<template>
  <footer class="footer">
    <div class="container footer__top">
      <div class="footer__intro"><BrandMark /><p>Airsoft organizado con criterio, seguridad e inmersión.</p><span>Salamanca · España</span></div>
      <div class="footer__column"><strong>Plataforma</strong><NuxtLink to="/eventos">Eventos</NuxtLink><NuxtLink to="/comunidad">Comunidad</NuxtLink><NuxtLink to="/panel">Área de jugador</NuxtLink><NuxtLink to="/organizacion">Organización</NuxtLink></div>
      <div class="footer__column"><strong>Recursos</strong><NuxtLink to="/normativa">Normativa</NuxtLink><NuxtLink to="/alquiler">Alquiler</NuxtLink><NuxtLink to="/tienda">Tienda</NuxtLink><a href="#">Campopedia</a></div>
      <div class="footer__column"><strong>Canales oficiales</strong><a href="#">Instagram</a><a href="#">Telegram Partidas</a><a href="#">Telegram Comunidad</a><a href="#">Contacto</a></div>
    </div>
    <div class="container footer__bottom"><span>© 2026 Iberian Ops Project</span><span>Juega seguro. Juega limpio. Juega en equipo.</span><div><a href="#">Privacidad</a><a href="#">Legal</a></div></div>
  </footer>
</template>

<style scoped>
.footer { border-top: 1px solid var(--line); background: #070909; }
.footer__top { display: grid; grid-template-columns: 2fr repeat(3, 1fr); gap: 56px; padding-top: 72px; padding-bottom: 72px; }
.footer__intro p { max-width: 320px; margin: 24px 0 12px; color: #a8afaf; line-height: 1.7; }
.footer__intro > span { color: var(--olive-bright); font-size: .68rem; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; }
.footer__column { display: grid; align-content: start; gap: 13px; }
.footer__column strong { margin-bottom: 8px; color: var(--paper); font-size: .7rem; letter-spacing: .14em; text-transform: uppercase; }
.footer__column a { color: #8e9697; font-size: .84rem; transition: color 150ms ease; }
.footer__column a:hover { color: var(--olive-bright); }
.footer__bottom { display: flex; min-height: 76px; align-items: center; justify-content: space-between; gap: 24px; border-top: 1px solid var(--line); color: #707879; font-size: .67rem; letter-spacing: .05em; text-transform: uppercase; }
.footer__bottom div { display: flex; gap: 20px; }
@media (max-width: 860px) { .footer__top { grid-template-columns: 1.5fr 1fr 1fr; } .footer__intro { grid-column: 1 / -1; } }
@media (max-width: 560px) { .footer__top { grid-template-columns: 1fr 1fr; gap: 42px 24px; } .footer__column:last-child { grid-column: 1 / -1; } .footer__bottom { align-items: flex-start; flex-direction: column; padding-top: 24px; padding-bottom: 24px; } }
</style>
