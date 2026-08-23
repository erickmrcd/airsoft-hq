<script setup lang="ts">
const route = useRoute()
const mode = computed<'player' | 'admin'>(() => route.path.startsWith('/organizacion') ? 'admin' : 'player')
</script>

<template>
  <div class="dashboard-shell">
    <DashboardSidebar :mode="mode" />
    <div class="dashboard-body">
      <header class="dashboard-header">
        <div><span>{{ mode === 'admin' ? 'Centro de mando' : 'Área privada' }}</span><strong>{{ mode === 'admin' ? 'Estado operativo: estable' : 'Operador IOP-0640' }}</strong></div>
        <div class="dashboard-header__actions"><button type="button" aria-label="Buscar"><UIcon name="i-lucide-search" /></button><button type="button" aria-label="Notificaciones"><UIcon name="i-lucide-bell" /><i /></button><NuxtLink to="/">Ver web pública <UIcon name="i-lucide-arrow-up-right" /></NuxtLink></div>
      </header>
      <slot />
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
@media (max-width: 900px) { .dashboard-body { margin-left: 0; } .dashboard-header { padding-left: 78px; } }
@media (max-width: 560px) { .dashboard-header > div:first-child { display: none; } .dashboard-header { justify-content: flex-end; padding-right: 14px; } .dashboard-header__actions a { width: 39px; justify-content: center; padding: 0; font-size: 0; } }
</style>
