<script setup lang="ts">
const route = useRoute()
const isOpen = ref(false)
const auth = useAuthStore()
const navigation = [
  { label: 'Inicio', to: '/' },
  { label: 'Partidas', to: '/eventos' },
  { label: 'Camopedia', to: '/camopedia' },
  { label: 'Normativa', to: '/rules' },
  { label: 'Equipamiento', to: '/equipment' },
  { label: 'Galería', to: '/galeria' },
  { label: 'Sobre IOP', to: '/organizacion' },
]

watch(() => route.fullPath, () => { isOpen.value = false })
const isActive = (path: string) => path === '/' ? route.path === '/' : route.path.startsWith(path)
</script>

<template>
  <header class="header">
    <div class="container header__inner">
      <BrandLogo size="small" />
      <nav class="header__nav" aria-label="Navegación principal">
        <NuxtLink v-for="item in navigation" :key="item.to" :to="item.to" :class="{ active: isActive(item.to) }">
          {{ item.label }}
        </NuxtLink>
      </nav>
      <div class="header__actions">
        <NuxtLink v-if="!auth.isAuthenticated" to="/register" class="button button--primary button--small">Crear cuenta</NuxtLink>
        <NuxtLink :to="auth.isAuthenticated ? '/account' : '/login'" class="button button--ghost button--small">{{ auth.isAuthenticated ? auth.user?.alias : 'Entrar' }} <UIcon name="i-lucide-arrow-up-right" /></NuxtLink>
        <button class="header__menu" type="button" :aria-expanded="isOpen" aria-label="Abrir menú" @click="isOpen = !isOpen">
          <UIcon :name="isOpen ? 'i-lucide-x' : 'i-lucide-menu'" />
        </button>
      </div>
    </div>
    <Transition name="menu">
      <nav v-if="isOpen" class="mobile-nav" aria-label="Navegación móvil">
        <NuxtLink v-for="item in navigation" :key="item.to" :to="item.to">{{ item.label }} <UIcon name="i-lucide-arrow-up-right" /></NuxtLink>
        <NuxtLink :to="auth.isAuthenticated ? '/account' : '/login'" class="mobile-nav__panel">{{ auth.isAuthenticated ? 'Mi cuenta' : 'Iniciar sesión' }}</NuxtLink>
        <NuxtLink v-if="!auth.isAuthenticated" to="/register" class="mobile-nav__panel">Crear cuenta</NuxtLink>
        <NuxtLink v-if="auth.isAuthenticated" to="/account/replicas">Mis réplicas</NuxtLink>
        <NuxtLink v-if="auth.isOrganizer" to="/admin/today">Organización</NuxtLink>
      </nav>
    </Transition>
  </header>
</template>

<style scoped>
.header { position: absolute; z-index: 50; top: 0; right: 0; left: 0; border-bottom: 1px solid rgba(255, 255, 255, .09); background: linear-gradient(to bottom, rgba(4, 7, 8, .78), transparent); }
.header__inner { display: flex; min-height: 82px; align-items: center; justify-content: space-between; gap: 24px; }
.header__nav { display: flex; align-items: center; gap: clamp(14px, 1.6vw, 26px); }
.header__nav a { position: relative; padding: 32px 0 28px; color: #b7bdbd; font-size: .72rem; font-weight: 700; letter-spacing: .09em; text-transform: uppercase; transition: color 160ms ease; }
.header__nav a::after { position: absolute; right: 0; bottom: 0; left: 0; height: 2px; background: var(--olive-bright); content: ""; opacity: 0; transform: scaleX(.4); transition: 160ms ease; }
.header__nav a:hover, .header__nav a.active { color: var(--paper); }
.header__nav a.active::after { opacity: 1; transform: scaleX(1); }
.header__actions { display: flex; align-items: center; gap: 12px; }
.header__menu { display: none; width: 42px; height: 42px; place-items: center; border: 1px solid var(--line-strong); background: rgba(8, 11, 12, .65); color: var(--paper); font-size: 1.2rem; }
.mobile-nav { display: grid; border-top: 1px solid var(--line); background: rgba(8, 11, 12, .98); padding: 12px 20px 24px; }
.mobile-nav a { display: flex; min-height: 54px; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--line); font-family: var(--display); font-size: 1.25rem; font-weight: 650; letter-spacing: .04em; text-transform: uppercase; }
.mobile-nav__panel { margin-top: 16px; justify-content: center !important; border: 0 !important; background: var(--olive-bright); color: var(--ink); }
.menu-enter-active, .menu-leave-active { transition: 180ms ease; }
.menu-enter-from, .menu-leave-to { opacity: 0; transform: translateY(-10px); }
@media (max-width: 1180px) { .header__nav, .header__actions .button { display: none; } .header__menu { display: grid; } }
</style>
