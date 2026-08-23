<script setup lang="ts">
import type { OpsEvent } from '~/data/events'

const props = defineProps<{ event: OpsEvent; horizontal?: boolean }>()
const statusClass = computed(() => `event-card__status--${props.event.status}`)
</script>

<template>
  <article class="event-card" :class="{ 'event-card--horizontal': horizontal }">
    <div class="event-card__media">
      <img :src="event.image" :alt="`Operación ${event.title}`">
      <span class="event-card__date">{{ event.shortDate }}</span>
      <span class="event-card__status" :class="statusClass">{{ event.statusLabel }}</span>
    </div>
    <div class="event-card__body">
      <div class="event-card__tags"><span v-for="tag in event.tags.slice(0, 2)" :key="tag">{{ tag }}</span></div>
      <h3>{{ event.title }}</h3>
      <p class="event-card__subtitle">{{ event.subtitle }}</p>
      <p class="event-card__description">{{ event.description }}</p>
      <dl class="event-card__meta">
        <div><UIcon name="i-lucide-map-pin" /><span>{{ event.location }}</span></div>
        <div><UIcon name="i-lucide-users" /><span>{{ event.spots }} plazas libres</span></div>
      </dl>
      <div class="event-card__footer">
        <span><strong>{{ event.price }}€</strong> / jugador</span>
        <NuxtLink :to="`/eventos/${event.slug}`">Ver operación <UIcon name="i-lucide-arrow-up-right" /></NuxtLink>
      </div>
    </div>
  </article>
</template>

<style scoped>
.event-card { overflow: hidden; border: 1px solid var(--line); background: var(--graphite); transition: transform 220ms ease, border-color 220ms ease; }
.event-card:hover { border-color: rgba(167, 182, 138, .36); transform: translateY(-5px); }
.event-card__media { position: relative; height: 244px; overflow: hidden; }
.event-card__media::after { position: absolute; inset: 0; background: linear-gradient(to top, rgba(8, 11, 12, .78), transparent 58%); content: ""; }
.event-card__media img { width: 100%; height: 100%; object-fit: cover; transition: transform 500ms ease; }
.event-card:hover .event-card__media img { transform: scale(1.035); }
.event-card__date { position: absolute; z-index: 1; bottom: 16px; left: 18px; font-family: var(--display); font-size: 1.75rem; font-weight: 720; letter-spacing: .02em; }
.event-card__status { position: absolute; z-index: 1; top: 16px; right: 16px; padding: 7px 9px; background: rgba(8, 11, 12, .82); color: var(--paper); font-size: .58rem; font-weight: 780; letter-spacing: .09em; text-transform: uppercase; backdrop-filter: blur(12px); }
.event-card__status--open { color: var(--olive-bright); }
.event-card__status--last { color: var(--warning); }
.event-card__status--full { color: #a7adae; }
.event-card__status--soon { color: #8fb2bf; }
.event-card__body { padding: 25px; }
.event-card__tags { display: flex; gap: 7px; }
.event-card__tags span { border: 1px solid var(--line); padding: 5px 7px; color: var(--steel-light); font-size: .57rem; font-weight: 700; letter-spacing: .09em; text-transform: uppercase; }
h3 { margin: 18px 0 3px; font-family: var(--display); font-size: 2rem; font-weight: 680; letter-spacing: -.01em; line-height: 1; text-transform: uppercase; }
.event-card__subtitle { margin: 0; color: var(--olive-bright); font-size: .72rem; font-weight: 650; letter-spacing: .04em; }
.event-card__description { min-height: 50px; margin: 17px 0 20px; color: #9ca5a6; font-size: .82rem; line-height: 1.55; }
.event-card__meta { display: grid; gap: 9px; margin: 0; padding: 18px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.event-card__meta div { display: flex; align-items: center; gap: 9px; color: #aeb5b5; font-size: .72rem; }
.event-card__meta svg { color: var(--olive-bright); }
.event-card__footer { display: flex; align-items: center; justify-content: space-between; gap: 18px; padding-top: 20px; color: #7f898a; font-size: .62rem; text-transform: uppercase; }
.event-card__footer strong { color: var(--paper); font-size: 1rem; }
.event-card__footer a { display: inline-flex; align-items: center; gap: 7px; color: var(--olive-bright); font-weight: 760; letter-spacing: .08em; }
.event-card--horizontal { display: grid; grid-template-columns: 1.2fr 1fr; }
.event-card--horizontal .event-card__media { height: 100%; min-height: 430px; }
@media (max-width: 740px) { .event-card--horizontal { grid-template-columns: 1fr; } .event-card--horizontal .event-card__media { min-height: 260px; } }
</style>
