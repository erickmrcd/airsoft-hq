<script setup lang="ts">
type GuideSection = { slug: string, title: string, items: string[] }
useSeoMeta({ title: 'Equipamiento', description: 'Guía de equipamiento obligatorio y recomendado para jugar con Iberian Ops Project.' })
const { apiFetch } = useApi()
const guide = ref<GuideSection[]>([])
onMounted(async () => { guide.value = await apiFetch<GuideSection[]>('/equipment').catch(() => []) })
const icons: Record<string, string> = { obligatorio: 'i-lucide-shield-check', recomendado: 'i-lucide-backpack', replica: 'i-lucide-crosshair', nocturnas: 'i-lucide-moon' }
</script>

<template>
  <main><PageHero eyebrow="Preparación sencilla" title="Equipamiento" copy="Una guía práctica para llegar preparado. No es una tienda: solo reunimos lo necesario y explicamos para qué sirve." image="/images/rental-kit.png" index="IOP / 04" />
    <section class="section"><div class="container equipment-grid"><article v-for="section in guide" :key="section.slug"><header><UIcon :name="icons[section.slug] || 'i-lucide-package'" /><span>{{ section.title }}</span></header><ul><li v-for="item in section.items" :key="item"><UIcon name="i-lucide-check" />{{ item }}</li></ul><a href="#recommended" class="recommend-link">Ver opción recomendada <UIcon name="i-lucide-arrow-up-right" /></a></article></div></section>
    <section class="section section--bordered starter"><div class="container"><div><span class="eyebrow">No tienes equipo</span><h2>Empieza con un pack de alquiler.</h2><p>La solicitud se añade a tu inscripción por 20 € y se valida con organización, sin guardar documentación sensible.</p></div><NuxtLink to="/alquiler" class="button button--primary">Ver alquileres</NuxtLink></div></section>
  </main>
</template>

<style scoped>
.equipment-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}.equipment-grid article{display:grid;min-height:330px;align-content:space-between;border:1px solid var(--line);background:#101618;padding:28px}.equipment-grid header{display:flex;align-items:center;gap:13px}.equipment-grid header svg{width:30px;height:30px;color:var(--olive-bright)}.equipment-grid header span{font-family:var(--display);font-size:2rem;text-transform:uppercase}.equipment-grid ul{display:grid;gap:13px;margin:35px 0;padding:0;list-style:none}.equipment-grid li{display:flex;align-items:center;gap:10px;color:#9aa3a2;font-size:.76rem}.equipment-grid li svg{color:var(--olive-bright)}.recommend-link{display:flex;min-height:46px;align-items:center;justify-content:space-between;border-top:1px solid var(--line);padding-top:15px;color:#8c9695;font-size:.6rem;text-transform:uppercase}.starter .container{display:flex;align-items:end;justify-content:space-between;gap:30px}.starter h2{margin:15px 0;font-family:var(--display);font-size:clamp(3rem,6vw,5rem);line-height:.9;text-transform:uppercase}.starter p{max-width:650px;color:#899292;line-height:1.7}
@media(max-width:700px){.equipment-grid{grid-template-columns:1fr}.equipment-grid article{min-height:300px}.starter .container{align-items:stretch;flex-direction:column}.starter .button{width:100%}}
</style>
