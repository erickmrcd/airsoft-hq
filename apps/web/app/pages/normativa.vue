<script setup lang="ts">
useSeoMeta({
  title: 'Normativa y documentos',
  description: 'Centro documental, normativa y Campopedia de Iberian Ops Project.',
})

const activeCategory = ref('Todo')
const search = ref('')
const categories = ['Todo', 'General', 'Seguridad', 'Eventos', 'Campopedia']
const documents = [
  { icon: 'i-lucide-shield-check', category: 'General', title: 'Normativa general IOP', copy: 'Marco común de seguridad, conducta, potencias y distancias.', meta: 'PDF · 3.2 MB', revision: 'Rev. 06 · 12 AGO 2026', featured: true },
  { icon: 'i-lucide-gauge', category: 'Seguridad', title: 'Tabla de potencias y distancias', copy: 'Límites por rol, energía máxima y distancia mínima de seguridad.', meta: 'PDF · 860 KB', revision: 'Rev. 04 · 08 AGO 2026' },
  { icon: 'i-lucide-briefcase-medical', category: 'Seguridad', title: 'Protocolo de emergencia', copy: 'Señales de alto, evacuación y actuación ante una incidencia.', meta: 'PDF · 1.1 MB', revision: 'Rev. 03 · 21 JUL 2026' },
  { icon: 'i-lucide-moon', category: 'Eventos', title: 'Anexo de operaciones nocturnas', copy: 'Iluminación, marcadores, trazadoras y procedimientos nocturnos.', meta: 'PDF · 1.8 MB', revision: 'Rev. 02 · 14 JUN 2026' },
  { icon: 'i-lucide-radio', category: 'Campopedia', title: 'Comunicaciones de escuadra', copy: 'Indicativos, estructura de mensaje y disciplina de radio.', meta: 'Lectura · 8 min', revision: 'Actualizado · 02 AGO 2026' },
  { icon: 'i-lucide-map', category: 'Campopedia', title: 'Navegación y cuadrículas', copy: 'Lectura de mapa, referencias de sector y reporte de posición.', meta: 'Lectura · 12 min', revision: 'Actualizado · 18 JUL 2026' },
  { icon: 'i-lucide-users', category: 'Campopedia', title: 'Roles dentro de una facción', copy: 'Mando, líder de escuadra, sanitario, apoyo y fusilero.', meta: 'Lectura · 10 min', revision: 'Actualizado · 10 JUL 2026' },
  { icon: 'i-lucide-tent-tree', category: 'Eventos', title: 'Normativa de vivac', copy: 'Zonas, residuos, fuego, descanso y circulación en base.', meta: 'PDF · 940 KB', revision: 'Rev. 01 · 04 MAY 2026' },
]

const filteredDocuments = computed(() => documents.filter((document) => {
  const matchesCategory = activeCategory.value === 'Todo' || document.category === activeCategory.value
  const query = search.value.trim().toLocaleLowerCase('es')
  const matchesSearch = !query || `${document.title} ${document.copy}`.toLocaleLowerCase('es').includes(query)
  return matchesCategory && matchesSearch
}))

const pillars = [
  { icon: 'i-lucide-glasses', title: 'Protección siempre', copy: 'La protección ocular no se retira dentro de la zona de juego bajo ninguna circunstancia.' },
  { icon: 'i-lucide-handshake', title: 'Honestidad primero', copy: 'Reconocer impactos y respetar decisiones mantiene la experiencia justa para todos.' },
  { icon: 'i-lucide-volume-2', title: 'Alto es alto', copy: 'La señal de emergencia detiene inmediatamente toda acción, sin excepciones.' },
]
</script>

<template>
  <main>
    <PageHero eyebrow="Centro documental" title="Reglas claras. Juego mejor." copy="Toda la normativa, los anexos de operación y el conocimiento de campo en una única fuente actualizada." image="/images/event-black-ridge.png" index="IOP / 04">
      <div class="document-status"><span><i /> Documentación vigente</span><strong>Última revisión · 12 agosto 2026</strong></div>
    </PageHero>

    <section class="section principles">
      <div class="container"><SectionHeading eyebrow="Principios no negociables" title="La seguridad sostiene la inmersión" copy="No hay narrativa ni resultado que esté por encima del cuidado de las personas y del terreno." /><div class="principles__grid"><article v-for="pillar in pillars" :key="pillar.title"><UIcon :name="pillar.icon" /><h3>{{ pillar.title }}</h3><p>{{ pillar.copy }}</p></article></div></div>
    </section>

    <section class="library section--bordered">
      <div class="container library__header"><div><span class="eyebrow">Biblioteca IOP</span><h2>Documentos y Campopedia</h2></div><label class="search"><UIcon name="i-lucide-search" /><input v-model="search" type="search" placeholder="Buscar documento o concepto..." aria-label="Buscar documentos"></label></div>
      <div class="library__filters"><div class="container"><button v-for="category in categories" :key="category" type="button" :class="{ active: activeCategory === category }" @click="activeCategory = category">{{ category }}</button></div></div>
      <div class="container document-grid">
        <article v-for="document in filteredDocuments" :key="document.title" class="document-card" :class="{ 'document-card--featured': document.featured }">
          <div class="document-card__top"><span>{{ document.category }}</span><UIcon name="i-lucide-arrow-up-right" /></div><UIcon :name="document.icon" class="document-card__icon" /><div><h3>{{ document.title }}</h3><p>{{ document.copy }}</p></div><div class="document-card__meta"><span>{{ document.meta }}</span><span>{{ document.revision }}</span></div>
        </article>
        <div v-if="!filteredDocuments.length" class="document-empty"><UIcon name="i-lucide-file-x-2" /><p>No hay documentos que coincidan con la búsqueda.</p></div>
      </div>
    </section>

    <section class="section power-table">
      <div class="container power-table__layout">
        <div><span class="eyebrow">Referencia rápida</span><h2>Potencias y distancias</h2><p>Resumen orientativo. La medición oficial se realiza en julios y prevalece la normativa vigente del evento.</p><NuxtLink to="#" class="button button--ghost">Descargar tabla completa <UIcon name="i-lucide-download" /></NuxtLink></div>
        <div class="table-wrap"><table><thead><tr><th>Rol</th><th>Energía máx.</th><th>Distancia</th><th>Modo</th></tr></thead><tbody><tr><td>Fusilero</td><td>1.14 J</td><td>0 m</td><td>Semi</td></tr><tr><td>Apoyo</td><td>1.49 J</td><td>15 m</td><td>Auto</td></tr><tr><td>DMR</td><td>1.88 J</td><td>20 m</td><td>Semi</td></tr><tr><td>Francotirador</td><td>2.81 J</td><td>30 m</td><td>Cerrojo</td></tr></tbody></table></div>
      </div>
    </section>

    <section class="revision"><div class="container revision__inner"><UIcon name="i-lucide-badge-check" /><div><span>Control documental</span><h2>¿Tienes una versión anterior?</h2><p>Comprueba siempre el número de revisión. Los documentos de esta biblioteca son la única referencia oficial para eventos IOP.</p></div><a href="#" class="button button--primary">Consultar una duda <UIcon name="i-lucide-message-circle" /></a></div></section>
  </main>
</template>

<style scoped>
.document-status { display: flex; flex-wrap: wrap; gap: 22px; margin-top: 32px; }
.document-status span { display: flex; align-items: center; gap: 9px; color: var(--olive-bright); font-size: .61rem; font-weight: 720; letter-spacing: .1em; text-transform: uppercase; }
.document-status i { width: 7px; height: 7px; border-radius: 50%; background: currentColor; }
.document-status strong { color: #757f80; font-size: .58rem; font-weight: 650; letter-spacing: .08em; text-transform: uppercase; }
.principles__grid { display: grid; grid-template-columns: repeat(3, 1fr); }
.principles article { min-height: 270px; border: 1px solid var(--line); border-right: 0; padding: 30px; }
.principles article:last-child { border-right: 1px solid var(--line); }
.principles svg { width: 34px; height: 34px; margin-bottom: 64px; color: var(--olive-bright); }
.principles h3 { margin: 0 0 13px; font-family: var(--display); font-size: 1.7rem; font-weight: 660; text-transform: uppercase; }
.principles p { margin: 0; color: #848e8f; font-size: .74rem; line-height: 1.65; }
.library { padding: 96px 0 104px; background: #0b0f10; }
.library__header { display: grid; grid-template-columns: 1fr 390px; align-items: end; gap: 50px; }
.library h2, .power-table h2 { margin: 20px 0 0; font-family: var(--display); font-size: clamp(3rem, 5vw, 4.8rem); font-weight: 680; line-height: .9; text-transform: uppercase; }
.search { display: flex; min-height: 52px; align-items: center; gap: 12px; border: 1px solid var(--line-strong); background: #101618; padding: 0 16px; }
.search svg { color: var(--olive-bright); }
.search input { width: 100%; border: 0; outline: 0; background: transparent; color: var(--paper); font-size: .75rem; }
.search input::placeholder { color: #697374; }
.library__filters { margin: 46px 0 28px; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.library__filters .container { display: flex; overflow-x: auto; }
.library__filters button { min-width: 120px; min-height: 56px; border: 0; border-right: 1px solid var(--line); background: transparent; color: #758081; font-size: .62rem; font-weight: 720; letter-spacing: .1em; text-transform: uppercase; cursor: pointer; }
.library__filters button:first-child { border-left: 1px solid var(--line); }
.library__filters button.active { background: var(--olive-bright); color: var(--ink); }
.document-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.document-card { display: grid; min-height: 350px; align-content: space-between; border: 1px solid var(--line); background: #111719; padding: 26px; transition: 180ms ease; cursor: pointer; }
.document-card:hover { border-color: rgba(167,182,138,.4); transform: translateY(-3px); }
.document-card--featured { grid-column: span 2; background: linear-gradient(125deg, rgba(135,147,107,.2), #111719 58%); }
.document-card__top { display: flex; align-items: center; justify-content: space-between; color: #6e7879; font-size: .56rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
.document-card__top svg { color: #5f696a; }
.document-card__icon { width: 38px; height: 38px; margin: 38px 0 30px; color: var(--olive-bright); }
.document-card h3 { max-width: 500px; margin: 0 0 12px; font-family: var(--display); font-size: 1.75rem; font-weight: 660; line-height: 1; text-transform: uppercase; }
.document-card p { max-width: 520px; margin: 0; color: #818b8c; font-size: .71rem; line-height: 1.6; }
.document-card__meta { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 10px; border-top: 1px solid var(--line); margin-top: 30px; padding-top: 17px; color: #657071; font-size: .52rem; letter-spacing: .07em; text-transform: uppercase; }
.document-empty { grid-column: 1 / -1; display: grid; min-height: 340px; place-items: center; align-content: center; border: 1px solid var(--line); color: #788283; text-align: center; }
.document-empty svg { width: 38px; height: 38px; color: var(--olive); }
.power-table__layout { display: grid; grid-template-columns: .7fr 1.3fr; align-items: center; gap: 8vw; }
.power-table p { max-width: 470px; margin: 24px 0 28px; color: #8b9596; font-size: .82rem; line-height: 1.7; }
.table-wrap { overflow-x: auto; border: 1px solid var(--line); }
table { width: 100%; border-collapse: collapse; background: #0d1214; }
th, td { height: 65px; border-bottom: 1px solid var(--line); padding: 0 22px; font-size: .72rem; text-align: left; white-space: nowrap; }
th { background: #151c1f; color: #748082; font-size: .54rem; letter-spacing: .12em; text-transform: uppercase; }
td:first-child { color: #d5d9d6; font-weight: 650; }
td:not(:first-child) { color: #929c9d; }
tbody tr:last-child td { border-bottom: 0; }
.revision { border-top: 1px solid var(--line); background: linear-gradient(90deg, #182024, #0c1113); padding: 64px 0; }
.revision__inner { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 30px; }
.revision__inner > svg { width: 54px; height: 54px; color: var(--olive-bright); }
.revision span { color: var(--olive-bright); font-size: .57rem; font-weight: 720; letter-spacing: .12em; text-transform: uppercase; }
.revision h2 { margin: 7px 0 5px; font-family: var(--display); font-size: 2rem; font-weight: 660; text-transform: uppercase; }
.revision p { margin: 0; color: #818c8d; font-size: .72rem; }
@media (max-width: 880px) { .library__header, .power-table__layout { grid-template-columns: 1fr; } .search { max-width: 500px; } .document-grid { grid-template-columns: 1fr 1fr; } .document-card--featured { grid-column: span 2; } }
@media (max-width: 620px) { .principles__grid, .document-grid { grid-template-columns: 1fr; } .principles article { border-right: 1px solid var(--line); } .principles svg { margin-bottom: 42px; } .document-card--featured { grid-column: auto; } .library { padding: 72px 0; } .revision__inner { grid-template-columns: 1fr; } .revision__inner > svg { width: 40px; height: 40px; } }
</style>
