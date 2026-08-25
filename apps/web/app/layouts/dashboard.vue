<script setup lang="ts">
const route = useRoute()
const mode = computed<'player' | 'admin'>(() => route.path.startsWith('/admin') ? 'admin' : 'player')
const auth = useAuthStore()
</script>

<template>
  <div class="dashboard-shell">
    <DashboardSidebar :mode="mode" />
    <div class="dashboard-body">
      <header class="dashboard-header">
        <div><span>{{ mode === 'admin' ? 'Organización' : 'Área privada' }}</span><strong>{{ mode === 'admin' ? 'Control operativo · Terradillos 2.0' : `Jugador · ${auth.user?.alias || 'IOP'}` }}</strong></div>
        <div class="dashboard-header__actions"><NuxtLink to="/">Ver web pública <UIcon name="i-lucide-home" /></NuxtLink></div>
      </header>
      <slot />
      <nav v-if="mode === 'admin'" class="admin-mobile-tabs" aria-label="Navegación de organización"><NuxtLink to="/admin/today"><UIcon name="i-lucide-home" /><span>Hoy</span></NuxtLink><NuxtLink to="/admin/users"><UIcon name="i-lucide-users" /><span>Jugadores</span></NuxtLink><NuxtLink to="/admin/matches"><UIcon name="i-lucide-calendar-days" /><span>Partidas</span></NuxtLink><NuxtLink to="/admin/operations"><UIcon name="i-lucide-menu" /><span>Más</span></NuxtLink></nav>
    </div>
  </div>
</template>

<style scoped>
.dashboard-shell { min-height: 100vh; background: radial-gradient(circle at 85% 0, rgba(42,64,68,.17), transparent 28rem), #0b0f10; }
.dashboard-body { min-width: 0; margin-left: 270px; }
.dashboard-header { position: sticky; z-index: 30; top: 0; display: flex; min-height: 84px; align-items: center; justify-content: space-between; gap: 24px; border-bottom: 1px solid var(--line); background: rgba(11,15,16,.92); padding: 0 clamp(24px, 4vw, 58px); backdrop-filter: blur(18px); }
.dashboard-header > div:first-child { display: grid; gap: 5px; }
.dashboard-header > div:first-child span { color: #646f70; font-size: .5rem; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; }
.dashboard-header > div:first-child strong { color: #b9c0be; font-size: .66rem; font-weight: 620; }
.dashboard-header__actions { display: flex; align-items: center; gap: 9px; }
.dashboard-header__actions button { position: relative; display: grid; width: 39px; height: 39px; place-items: center; border: 1px solid var(--line); background: #101618; color: #aab2b0; }
.dashboard-header__actions button i { position: absolute; top: 8px; right: 8px; width: 5px; height: 5px; border-radius: 50%; background: var(--warning); }
.dashboard-header__actions a { display: flex; min-height: 39px; align-items: center; gap: 8px; border: 1px solid var(--line); padding: 0 13px; color: #9fa7a6; font-size: .58rem; font-weight: 680; letter-spacing: .07em; text-transform: uppercase; }
.dashboard-header__actions a svg { width: 16px; height: 16px; flex: none; }
.admin-mobile-tabs{display:none}
@media (max-width: 900px) { .dashboard-body { margin-left: 0; } .dashboard-header { padding-left: 78px; } }
@media (max-width: 560px) { .dashboard-body{padding-bottom:72px}.dashboard-header > div:first-child { display: none; } .dashboard-header { justify-content: flex-end; padding-right: 14px; } .dashboard-header__actions a { width: 39px; justify-content: center; padding: 0; font-size: 0; }.admin-mobile-tabs{position:fixed;z-index:90;right:0;bottom:0;left:0;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--line-strong);background:rgba(9,13,14,.97);padding-bottom:env(safe-area-inset-bottom)}.admin-mobile-tabs a{display:grid;min-height:66px;place-content:center;justify-items:center;gap:5px;color:#879091;font-size:.58rem}.admin-mobile-tabs a.router-link-active{color:var(--olive-bright)} }
</style>
