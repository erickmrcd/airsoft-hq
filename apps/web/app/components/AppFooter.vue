<template>
  <footer class="footer">
    <div class="container footer__top">
      <div class="footer__intro"><BrandMark /><p>Partidas de airsoft organizadas con criterio, seguridad y facilidad.</p><span>Terradillos 2.0 · Salamanca</span></div>
      <div class="footer__column"><strong>Plataforma</strong><NuxtLink to="/eventos">Partidas</NuxtLink><NuxtLink to="/account">Mi cuenta</NuxtLink><NuxtLink to="/account/replicas">Mis réplicas</NuxtLink><NuxtLink to="/admin/today">Organización</NuxtLink></div>
      <div class="footer__column"><strong>Antes de jugar</strong><NuxtLink to="/normativa">Normativa</NuxtLink><NuxtLink to="/alquiler">Alquiler</NuxtLink><NuxtLink to="/comunidad#campo">Cómo llegar</NuxtLink><a href="mailto:organizer@iberianops.demo">Contacto</a></div>
      <div class="footer__column"><strong>Importante</strong><span>No almacenamos documentación identificativa.</span><span>Pago en efectivo en el campo.</span><span>Protección ocular obligatoria.</span></div>
    </div>
    <div class="container footer__bottom"><span>© 2026 Iberian Ops Project</span><span>Juega seguro. Juega limpio. Juega en equipo.</span><div><NuxtLink to="/privacidad">Privacidad</NuxtLink><NuxtLink to="/normativa">Legal</NuxtLink></div></div>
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
.footer__column span { color: #8e9697; font-size: .78rem; line-height: 1.5; }
.footer__column a:hover { color: var(--olive-bright); }
.footer__bottom { display: flex; min-height: 76px; align-items: center; justify-content: space-between; gap: 24px; border-top: 1px solid var(--line); color: #707879; font-size: .67rem; letter-spacing: .05em; text-transform: uppercase; }
.footer__bottom div { display: flex; gap: 20px; }
@media (max-width: 860px) { .footer__top { grid-template-columns: 1.5fr 1fr 1fr; } .footer__intro { grid-column: 1 / -1; } }
@media (max-width: 560px) { .footer__top { grid-template-columns: 1fr 1fr; gap: 42px 24px; } .footer__column:last-child { grid-column: 1 / -1; } .footer__bottom { align-items: flex-start; flex-direction: column; padding-top: 24px; padding-bottom: 24px; } }
</style>
