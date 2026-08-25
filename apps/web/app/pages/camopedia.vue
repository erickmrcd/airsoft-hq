<script setup lang="ts">
import type { Camouflage } from '~/types/platform'

useSeoMeta({ title: 'Camopedia', description: 'Identifica tu uniformidad y descubre si te corresponde Bando Boscoso o Bando Árido.' })
const { apiFetch } = useApi()
const camouflages = ref<Camouflage[]>([])
const search = ref('')
const activeSide = ref<'ALL' | 'BOSCOSO' | 'ARIDO'>('ALL')

onMounted(async () => { camouflages.value = await apiFetch<Camouflage[]>('/camouflages').catch(() => []) })

const filtered = computed(() => camouflages.value.filter((item) => {
  const matchesSide = activeSide.value === 'ALL' || item.side === activeSide.value
  const query = search.value.trim().toLocaleLowerCase('es')
  return matchesSide && (!query || `${item.name} ${item.family}`.toLocaleLowerCase('es').includes(query))
}))
</script>

<template>
  <main>
    <PageHero eyebrow="Uniformidad y bandos" title="Camopedia" copy="Elige el patrón que llevarás y sabrás al instante en qué bando jugarás. Organización siempre puede corregir la asignación en campo." image="/images/hero-squad.png" index="IOP / 02" />
    <section class="camo-intro section--bordered"><div class="container"><article class="side side--wood"><span>Bando</span><h2>Boscoso</h2><p>Verdes, patrones vegetales y uniformidades oscuras.</p></article><article class="side side--arid"><span>Bando</span><h2>Árido</h2><p>Arena, coyote, claros y patrones de terreno seco.</p></article></div></section>
    <section class="section camo-library">
      <div class="container">
        <div class="camo-tools"><label><UIcon name="i-lucide-search" /><input v-model="search" type="search" placeholder="Buscar Woodland, Multicam, AOR…" aria-label="Buscar camuflaje"></label><div><button type="button" :class="{ active: activeSide === 'ALL' }" @click="activeSide = 'ALL'">Todos</button><button type="button" :class="{ active: activeSide === 'BOSCOSO' }" @click="activeSide = 'BOSCOSO'">Boscoso</button><button type="button" :class="{ active: activeSide === 'ARIDO' }" @click="activeSide = 'ARIDO'">Árido</button></div></div>
        <div class="camo-grid"><article v-for="camo in filtered" :key="camo.id" :class="`camo-card camo-card--${camo.side.toLowerCase()}`"><div class="camo-card__pattern" aria-hidden="true"><i /><i /><i /></div><span>{{ camo.family }}</span><h2>{{ camo.name }}</h2><p>{{ camo.description }}</p><footer><i />Te corresponde <strong>{{ camo.recommended_team.name }}</strong></footer></article></div>
        <div v-if="!filtered.length" class="empty">No encontramos ese patrón. Organización podrá ayudarte a clasificarlo.</div>
      </div>
    </section>
    <section class="camo-cta"><div class="container"><div><span class="eyebrow">¿Ya lo tienes claro?</span><h2>Seleccionarás tu camuflaje al apuntarte.</h2></div><NuxtLink to="/eventos" class="button button--primary">Ver partidas</NuxtLink></div></section>
  </main>
</template>

<style scoped>
.camo-intro .container { display:grid;grid-template-columns:1fr 1fr; }.side { min-height:210px;border-right:1px solid var(--line);padding:32px; }.side:first-child { border-left:1px solid var(--line); }.side span { color:#717b7b;font-size:.56rem;text-transform:uppercase; }.side h2 { margin:45px 0 8px;font-family:var(--display);font-size:3rem;text-transform:uppercase; }.side p { margin:0;color:#889292; }.side--wood h2 { color:var(--olive-bright); }.side--arid h2 { color:var(--khaki); }.camo-tools { position:sticky;z-index:20;top:82px;display:flex;align-items:center;justify-content:space-between;gap:20px;margin-bottom:26px;border:1px solid var(--line);background:rgba(10,14,15,.96);padding:10px;backdrop-filter:blur(18px); }.camo-tools label { display:flex;min-width:280px;flex:1;align-items:center;gap:10px;border:1px solid var(--line);padding:0 14px; }.camo-tools input { width:100%;min-height:48px;border:0;outline:0;background:transparent;color:var(--paper); }.camo-tools > div { display:flex;gap:6px; }.camo-tools button { min-height:48px;border:1px solid var(--line);background:#111719;padding:0 16px;color:#8e9797; }.camo-tools button.active { border-color:var(--olive-bright);background:var(--olive-bright);color:#11150f; }.camo-grid { display:grid;grid-template-columns:repeat(4,1fr);gap:12px; }.camo-card { overflow:hidden;border:1px solid var(--line);background:#101618;padding:18px; }.camo-card__pattern { position:relative;height:110px;margin:-18px -18px 22px;overflow:hidden;background:linear-gradient(130deg,#314131,#18241e); }.camo-card--arido .camo-card__pattern { background:linear-gradient(130deg,#a39165,#5f563e); }.camo-card__pattern i { position:absolute;width:100px;height:54px;border-radius:45%;background:rgba(4,7,7,.35);transform:rotate(-22deg); }.camo-card__pattern i:nth-child(1){top:8px;left:18px}.camo-card__pattern i:nth-child(2){right:-20px;bottom:4px}.camo-card__pattern i:nth-child(3){bottom:-15px;left:80px;background:rgba(220,225,205,.12)}.camo-card > span { color:#717b7b;font-size:.52rem;letter-spacing:.1em;text-transform:uppercase; }.camo-card h2 { margin:10px 0;font-family:var(--display);font-size:1.7rem;text-transform:uppercase; }.camo-card p { min-height:52px;color:#7f8989;font-size:.68rem;line-height:1.5; }.camo-card footer { display:flex;align-items:center;gap:7px;border-top:1px solid var(--line);padding-top:14px;color:#889292;font-size:.57rem; }.camo-card footer i { width:7px;height:7px;border-radius:50%;background:var(--olive-bright); }.camo-card--arido footer i { background:var(--khaki); }.camo-card footer strong { color:var(--paper); }.empty { min-height:200px;display:grid;place-items:center;border:1px dashed var(--line);color:#838d8d; }.camo-cta { border-top:1px solid var(--line);background:#111719;padding:55px 0; }.camo-cta .container { display:flex;align-items:center;justify-content:space-between;gap:25px; }.camo-cta h2 { margin:10px 0 0;font-family:var(--display);font-size:2.4rem;text-transform:uppercase; }
@media(max-width:1050px){.camo-grid{grid-template-columns:repeat(3,1fr)}}@media(max-width:780px){.camo-grid{grid-template-columns:1fr 1fr}.camo-tools{align-items:stretch;flex-direction:column}.camo-tools label{min-width:0}.camo-tools>div button{flex:1}.camo-cta .container{align-items:stretch;flex-direction:column}.camo-cta .button{width:100%}}@media(max-width:520px){.camo-intro .container,.camo-grid{grid-template-columns:1fr}.side{min-height:165px;border-left:1px solid var(--line)}.side h2{margin-top:28px}.camo-tools{top:80px;margin-inline:-12px;border-right:0;border-left:0}.camo-tools button{padding-inline:10px}}
</style>
