<script setup lang="ts">
useSeoMeta({
  title: 'Tienda',
  description: 'Selección de equipamiento, consumibles y merchandising oficial IOP.',
})

const activeCategory = ref('Todo')
const cartCount = ref(0)
const categories = ['Todo', 'Merch', 'Consumibles', 'Equipo', 'Parches']
const products = [
  { name: 'Combat Tee IOP / 26', category: 'Merch', price: 34, label: 'Nueva temporada', image: '/images/hero-squad.png', position: 'center 35%', wide: true },
  { name: 'Patch Black Ridge', category: 'Parches', price: 9, label: 'Edición operación', image: '/images/event-black-ridge.png', position: 'center 55%' },
  { name: 'Bolas BIO 0.28g', category: 'Consumibles', price: 16, label: '1 kg · 3.570 uds.', image: '/images/rental-kit.png', position: '70% center' },
  { name: 'Gorra Field Ops', category: 'Merch', price: 22, label: 'Talla ajustable', image: '/images/event-op-beach.png', position: 'center 35%' },
  { name: 'Radio Pouch Modular', category: 'Equipo', price: 19, label: 'Sistema MOLLE', image: '/images/rental-kit.png', position: '35% center' },
  { name: 'Pack identificadores', category: 'Parches', price: 12, label: 'Alfa / Bravo / Medic', image: '/images/event-black-ridge.png', position: '65% center' },
  { name: 'Speedloader 150', category: 'Consumibles', price: 7, label: 'Polímero reforzado', image: '/images/rental-kit.png', position: 'center 70%' },
]

const visibleProducts = computed(() => products.filter(product => activeCategory.value === 'Todo' || product.category === activeCategory.value))
const addToCart = () => { cartCount.value += 1 }
</script>

<template>
  <main>
    <PageHero eyebrow="IOP Supply" title="Equipo con propósito" copy="Merchandising oficial, consumibles de campo y una selección pequeña de material que realmente usamos." image="/images/rental-kit.png" index="IOP / 05">
      <div class="store-notice"><UIcon name="i-lucide-package-check" /><span>Recogida gratuita en eventos IOP</span></div>
    </PageHero>

    <section class="store-toolbar"><div class="container store-toolbar__inner"><nav aria-label="Categorías de productos"><button v-for="category in categories" :key="category" type="button" :class="{ active: activeCategory === category }" @click="activeCategory = category">{{ category }}</button></nav><button class="cart" type="button"><UIcon name="i-lucide-shopping-bag" /> Cesta <span>{{ cartCount }}</span></button></div></section>

    <section class="section catalog">
      <div class="container"><div class="catalog__heading"><div><span class="eyebrow">Catálogo de campo</span><h2>{{ visibleProducts.length.toString().padStart(2, '0') }} artículos</h2></div><p>Stock orientativo · Confirmación en 24/48 h</p></div>
        <div class="product-grid"><article v-for="product in visibleProducts" :key="product.name" class="product-card" :class="{ 'product-card--wide': product.wide && activeCategory === 'Todo' }"><div class="product-card__media"><img :src="product.image" :alt="product.name" :style="{ objectPosition: product.position }"><span>{{ product.label }}</span><button type="button" aria-label="Añadir a favoritos"><UIcon name="i-lucide-heart" /></button></div><div class="product-card__body"><div><span>{{ product.category }}</span><h3>{{ product.name }}</h3></div><strong>{{ product.price }}€</strong><button type="button" aria-label="Añadir a la cesta" @click="addToCart"><UIcon name="i-lucide-plus" /></button></div></article></div>
      </div>
    </section>

    <section class="collection section--bordered">
      <div class="collection__visual"><img src="/images/event-black-ridge.png" alt="Operador de la colección Black Ridge"><div class="collection__coordinates">BR-017 · 38° 31' N</div></div>
      <div class="collection__copy"><span class="eyebrow">Cápsula de operación</span><h2>Black Ridge / 017</h2><p>Una colección limitada nacida del terreno: tonos de sierra, códigos de facción y la marca de una operación que dejó huella.</p><dl><div><dt>Serie</dt><dd>017 / 200</dd></div><div><dt>Incluye</dt><dd>Patch + lámina + dog tag</dd></div><div><dt>Disponibilidad</dt><dd>Hasta fin de existencias</dd></div></dl><button class="button button--primary" type="button" @click="addToCart">Añadir cápsula · 24€ <UIcon name="i-lucide-plus" /></button></div>
    </section>

    <section class="section store-values grid-lines"><div class="container"><SectionHeading eyebrow="Selección IOP" title="Menos catálogo. Mejor criterio." /><div class="store-values__grid"><article><UIcon name="i-lucide-leaf" /><h3>Consumibles BIO</h3><p>Material adaptado a los requisitos ambientales de nuestros campos.</p></article><article><UIcon name="i-lucide-badge-check" /><h3>Probado en campo</h3><p>Seleccionamos equipamiento sencillo, compatible y duradero.</p></article><article><UIcon name="i-lucide-package" /><h3>Recogida en evento</h3><p>Evita portes y recibe tu pedido durante la acreditación.</p></article></div></div></section>

    <section class="size-cta"><div class="container size-cta__inner"><div><span class="eyebrow">¿Dudas con una talla?</span><h2>Te ayudamos antes de preparar el pedido.</h2></div><a href="#" class="button button--ghost">Hablar con Supply <UIcon name="i-lucide-message-circle" /></a></div></section>
  </main>
</template>

<style scoped>
.store-notice { display: flex; width: fit-content; align-items: center; gap: 9px; margin-top: 30px; border: 1px solid var(--line-strong); background: rgba(8,11,12,.55); padding: 10px 13px; color: #bac2bf; font-size: .59rem; font-weight: 680; letter-spacing: .08em; text-transform: uppercase; }
.store-notice svg { color: var(--olive-bright); }
.store-toolbar { position: sticky; z-index: 20; top: 0; border-bottom: 1px solid var(--line); background: rgba(9,13,14,.95); backdrop-filter: blur(18px); }
.store-toolbar__inner { display: flex; align-items: center; justify-content: space-between; gap: 30px; }
.store-toolbar nav { display: flex; overflow-x: auto; }
.store-toolbar nav button { min-height: 68px; border: 0; border-right: 1px solid var(--line); background: transparent; padding: 0 24px; color: #727d7e; font-size: .59rem; font-weight: 720; letter-spacing: .1em; text-transform: uppercase; cursor: pointer; }
.store-toolbar nav button:first-child { border-left: 1px solid var(--line); }
.store-toolbar nav button.active { background: rgba(135,147,107,.12); color: var(--olive-bright); }
.cart { display: flex; min-height: 42px; align-items: center; gap: 9px; border: 1px solid var(--line-strong); background: transparent; padding: 0 13px; color: #c8cdca; font-size: .59rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
.cart span { display: grid; width: 20px; height: 20px; place-items: center; border-radius: 50%; background: var(--olive-bright); color: var(--ink); font-size: .55rem; }
.catalog__heading { display: flex; align-items: end; justify-content: space-between; gap: 30px; margin-bottom: 38px; }
.catalog__heading h2 { margin: 16px 0 0; font-family: var(--display); font-size: 2.7rem; font-weight: 680; text-transform: uppercase; }
.catalog__heading p { color: #6e7879; font-size: .57rem; letter-spacing: .1em; text-transform: uppercase; }
.product-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
.product-card { min-width: 0; border: 1px solid var(--line); background: #101618; transition: 180ms ease; }
.product-card:hover { border-color: rgba(167,182,138,.36); transform: translateY(-3px); }
.product-card--wide { grid-column: span 2; }
.product-card__media { position: relative; height: 380px; overflow: hidden; background: #151b1e; }
.product-card--wide .product-card__media { height: 500px; }
.product-card__media::after { position: absolute; inset: 0; background: linear-gradient(0deg, rgba(8,11,12,.6), transparent 55%); content: ''; }
.product-card__media img { width: 100%; height: 100%; object-fit: cover; filter: saturate(.42) contrast(1.05); transition: 400ms ease; }
.product-card:hover img { filter: saturate(.62); transform: scale(1.025); }
.product-card__media > span { position: absolute; z-index: 1; bottom: 18px; left: 18px; border: 1px solid rgba(255,255,255,.2); background: rgba(8,11,12,.72); padding: 6px 8px; color: #bfc5c2; font-size: .52rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }
.product-card__media > button { position: absolute; z-index: 1; top: 16px; right: 16px; display: grid; width: 38px; height: 38px; place-items: center; border: 1px solid var(--line-strong); background: rgba(8,11,12,.64); color: #c3c8c5; cursor: pointer; }
.product-card__body { display: grid; grid-template-columns: 1fr auto auto; align-items: center; gap: 18px; padding: 21px; }
.product-card__body > div { min-width: 0; }
.product-card__body span { color: var(--olive-bright); font-size: .52rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
.product-card h3 { margin: 6px 0 0; overflow: hidden; font-family: var(--display); font-size: 1.35rem; font-weight: 650; text-overflow: ellipsis; text-transform: uppercase; white-space: nowrap; }
.product-card__body > strong { font-family: var(--display); font-size: 1.45rem; }
.product-card__body > button { display: grid; width: 38px; height: 38px; place-items: center; border: 1px solid var(--line-strong); background: transparent; color: var(--olive-bright); cursor: pointer; transition: 150ms ease; }
.product-card__body > button:hover { background: var(--olive-bright); color: var(--ink); }
.collection { display: grid; grid-template-columns: 1.2fr .8fr; min-height: 720px; background: #0d1214; }
.collection__visual { position: relative; overflow: hidden; }
.collection__visual img { width: 100%; height: 100%; object-fit: cover; filter: saturate(.5); }
.collection__visual::after { position: absolute; inset: 0; background: linear-gradient(90deg, transparent 65%, #0d1214); content: ''; }
.collection__coordinates { position: absolute; z-index: 1; bottom: 28px; left: 34px; color: rgba(255,255,255,.55); font-size: .58rem; letter-spacing: .14em; }
.collection__copy { display: grid; align-content: center; padding: 8vw; padding-left: 5vw; }
.collection h2 { margin: 23px 0; font-family: var(--display); font-size: clamp(3.4rem, 6vw, 6rem); font-weight: 680; line-height: .85; text-transform: uppercase; }
.collection__copy > p { color: #909a9b; font-size: .85rem; line-height: 1.75; }
.collection dl { margin: 30px 0; border-top: 1px solid var(--line); }
.collection dl div { display: grid; grid-template-columns: 110px 1fr; border-bottom: 1px solid var(--line); padding: 14px 0; }
.collection dt { color: #6f7a7b; font-size: .54rem; letter-spacing: .1em; text-transform: uppercase; }
.collection dd { margin: 0; color: #bcc2bf; font-size: .68rem; }
.collection .button { width: fit-content; }
.store-values { border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); background-color: #0b0f10; }
.store-values__grid { display: grid; grid-template-columns: repeat(3, 1fr); }
.store-values article { min-height: 250px; border: 1px solid var(--line); border-right: 0; background: rgba(8,11,12,.7); padding: 28px; }
.store-values article:last-child { border-right: 1px solid var(--line); }
.store-values svg { width: 33px; height: 33px; margin-bottom: 62px; color: var(--olive-bright); }
.store-values h3 { margin: 0 0 12px; font-family: var(--display); font-size: 1.55rem; text-transform: uppercase; }
.store-values p { margin: 0; color: #7e8889; font-size: .72rem; line-height: 1.6; }
.size-cta { background: #101618; padding: 70px 0; }
.size-cta__inner { display: flex; align-items: end; justify-content: space-between; gap: 50px; }
.size-cta h2 { max-width: 760px; margin: 15px 0 0; font-family: var(--display); font-size: clamp(2.4rem, 4vw, 3.8rem); font-weight: 680; line-height: .92; text-transform: uppercase; }
@media (max-width: 900px) { .product-grid { grid-template-columns: 1fr 1fr; } .product-card--wide { grid-column: span 2; } .collection { grid-template-columns: 1fr; } .collection__visual { min-height: 580px; } .collection__visual::after { background: linear-gradient(0deg, #0d1214, transparent 40%); } .collection__copy { padding: 72px 30px; } }
@media (max-width: 640px) { .store-toolbar__inner { width: 100%; padding-left: 14px; } .store-toolbar nav { flex: 1; } .store-toolbar nav button { padding: 0 17px; } .cart { margin-right: 14px; font-size: 0; } .product-grid { grid-template-columns: 1fr; } .product-card--wide { grid-column: auto; } .product-card__media, .product-card--wide .product-card__media { height: 400px; } .collection__visual { min-height: 480px; } .store-values__grid { grid-template-columns: 1fr; } .store-values article { border-right: 1px solid var(--line); } .size-cta__inner { align-items: stretch; flex-direction: column; } }
</style>
