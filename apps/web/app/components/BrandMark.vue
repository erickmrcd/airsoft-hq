<script setup lang="ts">
withDefaults(defineProps<{ compact?: boolean }>(), {
  compact: false,
})
</script>

<template>
  <NuxtLink to="/" class="brand" aria-label="Iberian Ops Project, inicio">
    <span class="brand__mark" aria-hidden="true"><span>IOP</span></span>
    <span v-if="!compact" class="brand__name">
      <strong>Iberian Ops</strong>
      <small>Project</small>
    </span>
  </NuxtLink>
</template>

<style scoped>
.brand { display: inline-flex; align-items: center; gap: 12px; }
.brand__mark { position: relative; display: grid; width: 40px; height: 40px; place-items: center; border: 1px solid rgba(167, 182, 138, .55); background: rgba(135, 147, 107, .1); clip-path: polygon(12% 0, 88% 0, 100% 22%, 100% 78%, 88% 100%, 12% 100%, 0 78%, 0 22%); color: var(--olive-bright); font-family: var(--display); font-size: .9rem; font-weight: 760; letter-spacing: .06em; }
.brand__mark::after { position: absolute; inset: 4px; border: 1px solid rgba(167, 182, 138, .2); clip-path: inherit; content: ""; }
.brand__name { display: grid; line-height: 1; text-transform: uppercase; }
.brand__name strong { font-family: var(--display); font-size: 1.15rem; font-weight: 720; letter-spacing: .04em; }
.brand__name small { margin-top: 4px; color: var(--muted); font-size: .55rem; font-weight: 750; letter-spacing: .32em; }
</style>
