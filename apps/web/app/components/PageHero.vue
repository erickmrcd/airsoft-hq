<script setup lang="ts">
withDefaults(defineProps<{
  eyebrow: string
  title: string
  copy: string
  image?: string
  index?: string
}>(), {
  image: '/images/hero-squad.png',
  index: 'IOP / 01',
})
</script>

<template>
  <section class="page-hero">
    <img :src="image" alt="" class="page-hero__image">
    <div class="page-hero__shade" />
    <div class="container page-hero__inner">
      <div class="page-hero__copy">
        <span class="eyebrow">{{ eyebrow }}</span>
        <h1 class="page-title">{{ title }}</h1>
        <p>{{ copy }}</p>
        <slot />
      </div>
      <span class="page-hero__index">{{ index }}</span>
    </div>
  </section>
</template>

<style scoped>
.page-hero { position: relative; min-height: 560px; display: flex; align-items: flex-end; overflow: hidden; border-bottom: 1px solid var(--line); background: #090d0e; }
.page-hero__image, .page-hero__shade { position: absolute; inset: 0; width: 100%; height: 100%; }
.page-hero__image { object-fit: cover; object-position: center 44%; filter: saturate(.55); animation: page-image-in 900ms ease-out both; }
.page-hero__shade { background: linear-gradient(90deg, rgba(6, 9, 10, .98), rgba(6, 9, 10, .7) 52%, rgba(6, 9, 10, .28)), linear-gradient(0deg, #080b0c, transparent 60%); }
.page-hero__inner { position: relative; z-index: 1; display: flex; align-items: flex-end; justify-content: space-between; gap: 48px; padding-top: 170px; padding-bottom: 72px; }
.page-hero__copy { max-width: 800px; }
.page-title { margin-top: 24px; }
.page-hero p { max-width: 650px; margin: 26px 0 0; color: #adb5b4; font-size: .95rem; line-height: 1.75; }
.page-hero__index { border-left: 1px solid var(--olive); padding-left: 14px; color: #798383; font-family: var(--display); font-size: .7rem; font-weight: 650; letter-spacing: .14em; white-space: nowrap; }
@keyframes page-image-in { from { opacity: .35; transform: scale(1.025); } to { opacity: 1; transform: none; } }
@media (max-width: 640px) { .page-hero { min-height: 510px; } .page-hero__inner { padding-top: 140px; padding-bottom: 54px; } .page-hero__index { display: none; } }
</style>
