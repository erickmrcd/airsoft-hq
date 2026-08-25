<script setup lang="ts">
useSeoMeta({ title: 'Privacidad' })
</script>

<template>
  <main class="privacy-page">
    <div class="container privacy-shell">
      <span class="eyebrow">Información legal de la demo</span>
      <h1>Política de privacidad</h1>
      <p>Esta demo de Iberian Ops Project usa los datos de la cuenta para gestionar el perfil, las réplicas, las inscripciones y la asistencia a partidas.</p>
      <section><h2>Datos necesarios</h2><p>Guardamos alias, nombre, apellidos, email y teléfono. No solicitamos ni almacenamos DNI, fotografías de documentación ni datos de pago.</p></section>
      <section><h2>Comunicaciones</h2><p>La aceptación de novedades es opcional e independiente de la creación de la cuenta. Puedes seguir usando la plataforma si no la marcas.</p></section>
      <section><h2>Control de tu perfil</h2><p>Puedes corregir tus datos desde Mi cuenta. En una implantación real, las solicitudes de acceso o eliminación se tramitarían con la organización.</p></section>
      <NuxtLink to="/register" class="button button--ghost"><UIcon name="i-lucide-arrow-left" />Volver al registro</NuxtLink>
    </div>
  </main>
</template>

<style scoped>
.privacy-page { min-height: 100vh; padding: 150px 0 80px; }.privacy-shell { max-width: 840px; }.privacy-shell > h1 { margin: 20px 0 30px; font-family: var(--display); font-size: clamp(3.8rem,8vw,7rem); line-height: .86; text-transform: uppercase; }.privacy-shell > p { color: #a5adab; font-size: 1rem; line-height: 1.75; }.privacy-shell section { margin-top: 24px; border: 1px solid var(--line); background: #101618; padding: 24px; }.privacy-shell h2 { margin: 0 0 10px; font-family: var(--display); font-size: 1.7rem; text-transform: uppercase; }.privacy-shell section p { margin: 0; color: #899292; line-height: 1.65; }.privacy-shell > .button { margin-top: 30px; }
</style>
