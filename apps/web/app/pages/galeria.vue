<script setup lang="ts">
import type { Gallery } from '~/types/platform'

useSeoMeta({ title: 'Galería', description: 'Recuerdos de las jornadas de Iberian Ops Project en Terradillos 2.0.' })
const { apiFetch } = useApi()
const galleries = ref<Gallery[]>([])
onMounted(async () => { galleries.value = await apiFetch<Gallery[]>('/galleries').catch(() => []) })
</script>

<template>
  <main><PageHero eyebrow="Después de jugar" title="Galería" copy="Cada jornada deja recuerdos. Las colecciones pueden vivir en Google Drive, Photos u otro servicio externo sin cargar el servidor de la plataforma." image="/images/event-op-beach.png" index="IOP / 05" />
    <section class="section"><div class="container gallery-grid"><article v-for="gallery in galleries" :key="gallery.id"><img :src="gallery.cover_image || '/images/hero-squad.png'" :alt="gallery.title"><div><span>{{ gallery.match ? formatDate(gallery.match.date) : 'Iberian Ops Project' }}</span><h2>{{ gallery.title }}</h2><div><NuxtLink v-if="gallery.match" :to="`/matches/${gallery.match.slug}/aar`">Ver AAR</NuxtLink><a :href="gallery.external_url" target="_blank" rel="noopener">Abrir álbum <UIcon name="i-lucide-arrow-up-right" /></a></div></div></article><div v-if="!galleries.length" class="empty"><UIcon name="i-lucide-images" /><h2>Próximamente</h2><p>Las galerías publicadas por organización aparecerán aquí.</p></div></div></section>
  </main>
</template>

<style scoped>
.gallery-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.gallery-grid article{position:relative;min-height:520px;display:grid;align-items:end;overflow:hidden;border:1px solid var(--line)}.gallery-grid article>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:saturate(.65)}.gallery-grid article::after{position:absolute;inset:30% 0 0;background:linear-gradient(transparent,rgba(7,10,11,.98));content:""}.gallery-grid article>div{position:relative;z-index:1;padding:28px}.gallery-grid span{color:var(--olive-bright);font-size:.56rem;text-transform:uppercase}.gallery-grid h2{margin:10px 0 24px;font-family:var(--display);font-size:2.4rem;text-transform:uppercase}.gallery-grid article>div>div{display:flex;gap:8px}.gallery-grid a{min-height:44px;display:inline-flex;align-items:center;gap:7px;border:1px solid var(--line-strong);padding:0 13px;color:#d5d9d6;font-size:.6rem;text-transform:uppercase}.empty{grid-column:1/-1;min-height:350px;display:grid;place-content:center;justify-items:center;border:1px dashed var(--line);color:#818b8b;text-align:center}.empty svg{width:38px;height:38px;color:var(--olive-bright)}.empty h2{font-family:var(--display);font-size:2rem;text-transform:uppercase}
@media(max-width:720px){.gallery-grid{grid-template-columns:1fr}.gallery-grid article{min-height:420px}.gallery-grid h2{font-size:2rem}}
</style>
