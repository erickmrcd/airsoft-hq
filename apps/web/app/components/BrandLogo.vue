<script setup lang="ts">
import logo from '~/assets/branding/iberian-ops-logo-wordmark.webp'

const props = withDefaults(defineProps<{
  size?: 'small' | 'medium' | 'large'
  linked?: boolean
}>(), {
  size: 'medium',
  linked: true,
})
</script>

<template>
  <NuxtLink
    v-if="props.linked"
    to="/"
    class="brand-logo"
    :class="`brand-logo--${props.size}`"
    aria-label="Iberian Ops Project, inicio"
  >
    <img
      :src="logo"
      width="576"
      height="192"
      alt="Iberian Ops Project"
      decoding="async"
    >
  </NuxtLink>
  <div v-else class="brand-logo" :class="`brand-logo--${props.size}`">
    <img
      :src="logo"
      width="576"
      height="192"
      alt="Iberian Ops Project"
      decoding="async"
    >
  </div>
</template>

<style scoped>
.brand-logo { display: inline-flex; width: min(100%, 216px); flex: none; align-items: center; }
.brand-logo img { display: block; width: 100%; height: auto; aspect-ratio: 3 / 1; object-fit: contain; }
.brand-logo--small { width: 150px; }
.brand-logo--medium { width: 216px; }
.brand-logo--large { width: min(100%, 540px); }
@media (max-width: 520px) { .brand-logo--medium { width: 178px; } .brand-logo--small { width: 132px; } }
</style>
