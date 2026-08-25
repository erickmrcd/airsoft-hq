<script setup lang="ts">
const props = withDefaults(defineProps<{ mode?: 'player' | 'admin' }>(), { mode: 'player' })
const route = useRoute()
const open = ref(false)

const playerNav = [
  { label: 'Mi cuenta', to: '/account', icon: 'i-lucide-layout-dashboard' },
  { label: 'Mis partidas', to: '/account', icon: 'i-lucide-clipboard-check' },
  { label: 'Mis réplicas', to: '/account/replicas', icon: 'i-lucide-package' },
  { label: 'Camopedia', to: '/camopedia', icon: 'i-lucide-library' },
  { label: 'Buscar partida', to: '/eventos', icon: 'i-lucide-calendar-days' },
]

const adminNav = [
  { label: 'Hoy', to: '/admin/today', icon: 'i-lucide-layout-dashboard' },
  { label: 'Partidas', to: '/admin/matches', icon: 'i-lucide-calendar-range' },
  { label: 'Inscripciones', to: '/admin/operations#registrations', icon: 'i-lucide-clipboard-check' },
  { label: 'Jugadores', to: '/admin/users', icon: 'i-lucide-users' },
  { label: 'Bandos', to: '/admin/operations#sides', icon: 'i-lucide-flag' },
  { label: 'Escuadras', to: '/admin/operations#squads', icon: 'i-lucide-users' },
  { label: 'Crono', to: '/admin/operations#chrono', icon: 'i-lucide-gauge' },
  { label: 'Alquileres', to: '/admin/operations#rentals', icon: 'i-lucide-package-check' },
  { label: 'Feedback', to: '/admin/insights', icon: 'i-lucide-message-square' },
  { label: 'Camopedia', to: '/camopedia', icon: 'i-lucide-library' },
  { label: 'Normativa', to: '/rules', icon: 'i-lucide-book-check' },
  { label: 'Galerías', to: '/galeria', icon: 'i-lucide-images' },
  { label: 'Configuración', to: '/admin/operations#config', icon: 'i-lucide-sliders-horizontal' },
]

const navigation = computed(() => props.mode === 'admin' ? adminNav : playerNav)
const isActive = (to: string) => {
  const [path, hash] = to.split('#')
  return route.path === path && (!hash || route.hash === `#${hash}`)
}

watch(() => route.fullPath, () => { open.value = false })
</script>

<template>
  <button class="sidebar-toggle" type="button" :aria-expanded="open" aria-label="Abrir navegación del panel" @click="open = !open"><UIcon :name="open ? 'i-lucide-x' : 'i-lucide-menu'" /></button>
  <aside class="sidebar" :class="{ 'sidebar--open': open }">
    <div class="sidebar__brand"><BrandLogo size="small" /><span>{{ mode === 'admin' ? 'OPS CONTROL' : 'PLAYER OS' }}</span></div>
    <div class="sidebar__season"><span>Temporada activa</span><strong>26 / 27</strong><i /></div>
    <nav aria-label="Navegación del panel"><span class="sidebar__label">{{ mode === 'admin' ? 'Organización' : 'Mi área' }}</span><NuxtLink v-for="item in navigation" :key="item.label" :to="item.to" :class="{ active: isActive(item.to) }"><UIcon :name="item.icon" /><span>{{ item.label }}</span><UIcon name="i-lucide-chevron-right" /></NuxtLink></nav>
    <div class="sidebar__switch"><span>Vista actual</span><NuxtLink :to="mode === 'admin' ? '/account' : '/admin/today'"><UIcon :name="mode === 'admin' ? 'i-lucide-user-round' : 'i-lucide-shield-cog'" />{{ mode === 'admin' ? 'Vista de jugador' : 'Modo organización' }}</NuxtLink></div>
    <div class="sidebar__profile"><span class="sidebar__avatar">IOP</span><div><strong>{{ mode === 'admin' ? 'Control de campo' : 'Mi perfil' }}</strong><small>Iberian Ops Project</small></div></div>
  </aside>
  <button v-if="open" class="sidebar-backdrop" type="button" aria-label="Cerrar navegación" @click="open = false" />
</template>

<style scoped>
.sidebar { position: fixed; z-index: 60; top: 0; bottom: 0; left: 0; display: flex; width: 270px; flex-direction: column; border-right: 1px solid var(--line); background: #0a0e0f; }
.sidebar__brand { display: flex; min-height: 84px; align-items: center; justify-content: space-between; gap: 8px; border-bottom: 1px solid var(--line); padding: 0 18px; }
.sidebar__brand :deep(.brand-logo) { width: 132px; }
.sidebar__brand > span { border: 1px solid rgba(167,182,138,.25); padding: 5px 7px; color: var(--olive-bright); font-size: .47rem; font-weight: 750; letter-spacing: .12em; }
.sidebar__season { position: relative; display: grid; gap: 5px; margin: 22px; border: 1px solid var(--line); background: #101618; padding: 15px; }
.sidebar__season span, .sidebar__label, .sidebar__switch > span { color: #616c6d; font-size: .5rem; font-weight: 720; letter-spacing: .14em; text-transform: uppercase; }
.sidebar__season strong { font-family: var(--display); font-size: 1.25rem; letter-spacing: .08em; }
.sidebar__season i { position: absolute; top: 16px; right: 16px; width: 7px; height: 7px; border-radius: 50%; background: var(--olive-bright); box-shadow: 0 0 0 5px rgba(167,182,138,.08); }
.sidebar nav { display: grid; overflow-y: auto; gap: 3px; padding: 3px 13px 18px; }
.sidebar__label { margin: 0 10px 8px; }
.sidebar nav a { display: grid; min-height: 40px; grid-template-columns: 20px 1fr 14px; align-items: center; gap: 10px; border-left: 2px solid transparent; padding: 0 12px; color: #879091; font-size: .64rem; font-weight: 620; transition: 150ms ease; }
.sidebar nav a > svg:first-child { color: #687273; }
.sidebar nav a > svg:last-child { width: 13px; height: 13px; opacity: 0; }
.sidebar nav a:hover, .sidebar nav a.active { border-left-color: var(--olive-bright); background: rgba(135,147,107,.09); color: #e0e2de; }
.sidebar nav a.active > svg:first-child, .sidebar nav a.active > svg:last-child { color: var(--olive-bright); opacity: 1; }
.sidebar__switch { display: grid; gap: 10px; margin: auto 22px 18px; border-top: 1px solid var(--line); padding-top: 18px; }
.sidebar__switch a { display: flex; min-height: 42px; align-items: center; gap: 10px; border: 1px solid var(--line); padding: 0 12px; color: #9ea6a5; font-size: .63rem; }
.sidebar__switch a:hover { border-color: var(--olive); color: var(--olive-bright); }
.sidebar__profile { display: grid; min-height: 78px; grid-template-columns: auto 1fr auto; align-items: center; gap: 11px; border-top: 1px solid var(--line); padding: 13px 18px; }
.sidebar__avatar { display: grid; width: 38px; height: 38px; place-items: center; border: 1px solid rgba(167,182,138,.4); background: rgba(135,147,107,.12); color: var(--olive-bright); font-family: var(--display); font-weight: 700; }
.sidebar__profile div { display: grid; min-width: 0; gap: 4px; }
.sidebar__profile strong { overflow: hidden; font-size: .66rem; text-overflow: ellipsis; white-space: nowrap; }
.sidebar__profile small { color: #687273; font-size: .52rem; }
.sidebar__profile button { border: 0; background: transparent; color: #778182; }
.sidebar-toggle { position: fixed; z-index: 80; top: 20px; left: 18px; display: none; width: 42px; height: 42px; place-items: center; border: 1px solid var(--line-strong); background: #0c1113; color: var(--paper); }
.sidebar-backdrop { position: fixed; z-index: 55; inset: 0; border: 0; background: rgba(3,5,6,.72); }
@media (max-width: 900px) { .sidebar { transform: translateX(-100%); transition: transform 200ms ease; } .sidebar--open { transform: none; } .sidebar-toggle { display: grid; } }
</style>
