<template>
  <div class="page-shell">
    <AppHeader />
    <slot />
    <AppFooter />
    <nav class="mobile-tabs" aria-label="Navegación rápida">
      <NuxtLink to="/"><UIcon name="i-lucide-home" /><span>Inicio</span></NuxtLink>
      <NuxtLink to="/eventos"><UIcon name="i-lucide-calendar-days" /><span>Partidas</span></NuxtLink>
      <NuxtLink to="/account"><UIcon name="i-lucide-clipboard-check" /><span>Inscripción</span></NuxtLink>
      <NuxtLink to="/account"><UIcon name="i-lucide-user-round" /><span>Perfil</span></NuxtLink>
    </nav>
  </div>
</template>

<style scoped>
.mobile-tabs { display: none; }
@media (max-width: 700px) {
  .page-shell { padding-bottom: 74px; }
  .mobile-tabs { position: fixed; z-index: 90; right: 0; bottom: 0; left: 0; display: grid; min-height: 68px; grid-template-columns: repeat(4, 1fr); border-top: 1px solid var(--line-strong); background: rgba(9,13,14,.97); padding-bottom: env(safe-area-inset-bottom); backdrop-filter: blur(18px); }
  .mobile-tabs a { display: grid; min-height: 64px; place-content: center; justify-items: center; gap: 5px; color: #879091; font-size: .62rem; }
  .mobile-tabs svg { width: 20px; height: 20px; }
  .mobile-tabs a.router-link-active { color: var(--olive-bright); }
}
</style>
