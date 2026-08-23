<script setup lang="ts">
defineProps<{
  eyebrow: string
  title: string
  copy?: string
  linkLabel?: string
  linkTo?: string
}>()
</script>

<template>
  <div class="section-heading">
    <div>
      <span class="eyebrow">{{ eyebrow }}</span>
      <h2>{{ title }}</h2>
    </div>
    <div class="section-heading__aside">
      <p v-if="copy">{{ copy }}</p>
      <NuxtLink v-if="linkLabel && linkTo" :to="linkTo">
        {{ linkLabel }} <UIcon name="i-lucide-arrow-right" />
      </NuxtLink>
    </div>
  </div>
</template>

<style scoped>
.section-heading { display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(280px, .65fr); align-items: end; gap: 50px; margin-bottom: 42px; }
h2 { max-width: 780px; margin: 18px 0 0; font-family: var(--display); font-size: clamp(2.7rem, 5.5vw, 5rem); font-weight: 690; letter-spacing: -.025em; line-height: .92; text-transform: uppercase; }
.section-heading__aside { display: grid; gap: 22px; }
p { margin: 0; color: #a8b0b1; font-size: .94rem; line-height: 1.75; }
a { display: inline-flex; width: fit-content; align-items: center; gap: 10px; border-bottom: 1px solid var(--olive); padding-bottom: 5px; color: var(--olive-bright); font-size: .72rem; font-weight: 750; letter-spacing: .1em; text-transform: uppercase; }
@media (max-width: 760px) { .section-heading { grid-template-columns: 1fr; gap: 24px; margin-bottom: 32px; } }
</style>
