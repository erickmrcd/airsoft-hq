<script setup lang="ts">
const route = useRoute()
const auth = useAuthStore()
const email = ref('player@iberianops.demo')
const password = ref('IopDemo2026!')
const busy = ref(false)
const error = ref('')
const showPassword = ref(false)
const forgotOpen = ref(false)
const forgotEmail = ref('')
const forgotMessage = ref('')

const redirectPath = computed(() => {
  const value = typeof route.query.redirect === 'string' ? route.query.redirect : ''
  return value.startsWith('/') && !value.startsWith('//') ? value : ''
})
const registerLink = computed(() => ({
  path: '/register',
  query: redirectPath.value ? { redirect: redirectPath.value } : {},
}))

useSeoMeta({ title: 'Iniciar sesión' })

function chooseDemo(role: 'player' | 'organizer' | 'admin') {
  email.value = `${role}@iberianops.demo`
  password.value = 'IopDemo2026!'
}

async function submit() {
  busy.value = true
  error.value = ''
  try {
    await auth.login(email.value, password.value)
    const redirect = redirectPath.value || (auth.isOrganizer ? '/admin/today' : '/account')
    await navigateTo(redirect)
  }
  catch (reason) {
    error.value = apiErrorMessage(reason)
  }
  finally {
    busy.value = false
  }
}

async function requestPassword() {
  forgotMessage.value = ''
  try {
    const config = useRuntimeConfig()
    const response = await $fetch<{ message: string }>('/auth/forgot-password', {
      baseURL: config.public.apiBase,
      method: 'POST',
      body: { email: forgotEmail.value },
    })
    forgotMessage.value = response.message
  }
  catch (reason) {
    forgotMessage.value = apiErrorMessage(reason)
  }
}
</script>

<template>
  <main class="login-page">
    <div class="container login-shell">
      <section class="login-copy"><span class="eyebrow">Área privada</span><h1>Todo listo para tu próxima partida.</h1><p>Consulta tus inscripciones, gestiona tus réplicas o abre el control de campo con una cuenta de organización.</p><div class="login-benefits"><span><UIcon name="i-lucide-shield-check" />Contraseñas almacenadas de forma segura</span><span><UIcon name="i-lucide-wallet-cards" />Sin pagos online</span><span><UIcon name="i-lucide-smartphone" />Pensado para móvil y tablet</span></div></section>
      <section class="login-card">
        <BrandLogo size="small" />
        <header><span>Bienvenido</span><h2>Iniciar sesión</h2><p>{{ redirectPath ? 'Inicia sesión para continuar con tu inscripción.' : 'Usa una cuenta demo o introduce tus datos.' }}</p></header>
        <div class="demo-users"><button type="button" @click="chooseDemo('player')"><UIcon name="i-lucide-user-round" /><span><strong>Jugador</strong><small>player@iberianops.demo</small></span></button><button type="button" @click="chooseDemo('organizer')"><UIcon name="i-lucide-shield-cog" /><span><strong>Organizador</strong><small>organizer@iberianops.demo</small></span></button><button type="button" @click="chooseDemo('admin')"><UIcon name="i-lucide-badge-check" /><span><strong>Admin</strong><small>admin@iberianops.demo</small></span></button></div>
        <form @submit.prevent="submit"><label>Email<input v-model="email" type="email" autocomplete="email" required></label><label>Contraseña<div class="password-input"><input v-model="password" :type="showPassword ? 'text' : 'password'" autocomplete="current-password" required minlength="8"><button type="button" @click="showPassword = !showPassword">{{ showPassword ? 'Ocultar' : 'Ver' }}</button></div></label><button type="button" class="forgot-link" @click="forgotOpen = !forgotOpen">¿Has olvidado tu contraseña?</button><p v-if="error" class="login-error">{{ error }}</p><button type="submit" class="button button--primary" :disabled="busy">{{ busy ? 'Entrando…' : 'Entrar' }} <UIcon name="i-lucide-arrow-right" /></button></form>
        <form v-if="forgotOpen" class="forgot-form" @submit.prevent="requestPassword"><label>Email de recuperación<input v-model="forgotEmail" type="email" autocomplete="email" required></label><button class="button button--ghost button--small" type="submit">Enviar instrucciones</button><p v-if="forgotMessage">{{ forgotMessage }}</p></form>
        <div class="create-account">¿Todavía no tienes cuenta? <NuxtLink :to="registerLink">Crear cuenta</NuxtLink></div>
        <footer><span>Contraseña de la demo</span><code>IopDemo2026!</code></footer>
      </section>
    </div>
  </main>
</template>

<style scoped>
.login-page { min-height: 100vh; display: grid; align-items: center; background: radial-gradient(circle at 20% 10%, rgba(135,147,107,.17), transparent 32rem), linear-gradient(110deg, rgba(7,10,11,.85), #080b0c), url('/images/hero-squad.png') center/cover; padding: 140px 0 80px; }.login-shell { display: grid; grid-template-columns: 1fr minmax(340px, 470px); align-items: center; gap: clamp(50px, 9vw, 140px); }.login-copy h1 { max-width: 700px; margin: 22px 0; font-family: var(--display); font-size: clamp(4rem, 8vw, 7rem); font-weight: 750; letter-spacing: -.04em; line-height: .83; text-transform: uppercase; }.login-copy > p { max-width: 570px; color: #a7afad; font-size: 1rem; line-height: 1.7; }.login-benefits { display: grid; gap: 12px; margin-top: 32px; }.login-benefits span { display: flex; align-items: center; gap: 10px; color: #a7afad; font-size: .75rem; }.login-benefits svg { color: var(--olive-bright); }.login-card { border: 1px solid var(--line-strong); background: rgba(15,21,23,.96); padding: clamp(24px, 4vw, 38px); backdrop-filter: blur(24px); }.login-card header > span { color: var(--olive-bright); font-size: .58rem; font-weight: 750; letter-spacing: .12em; text-transform: uppercase; }.login-card h2 { margin: 9px 0; font-family: var(--display); font-size: 2.7rem; text-transform: uppercase; }.login-card header p { margin: 0; color: #7e8989; font-size: .74rem; }.demo-users { display: grid; grid-template-columns: repeat(3, 1fr); gap: 7px; margin: 25px 0; }.demo-users button { min-height: 76px; display: grid; place-items: center; gap: 7px; border: 1px solid var(--line); background: #0e1416; padding: 9px; color: #aab1af; }.demo-users button:hover { border-color: var(--olive-bright); color: var(--olive-bright); }.demo-users span { display: grid; gap: 3px; }.demo-users strong { font-size: .62rem; }.demo-users small { display: none; }.login-card form { display: grid; gap: 17px; }.login-card label { display: grid; gap: 8px; color: #aeb5b3; font-size: .68rem; font-weight: 650; }.login-card input { width: 100%; min-height: 50px; border: 1px solid var(--line-strong); border-radius: 0; outline: 0; background: #0a0f11; padding: 0 14px; color: var(--paper); }.login-card input:focus { border-color: var(--olive-bright); }.password-input { position: relative; }.password-input button { position: absolute; top: 0; right: 0; height: 50px; border: 0; background: transparent; padding: 0 13px; color: var(--olive-bright); font-size: .62rem; }.login-card form > .button { min-height: 54px; }.login-error { margin: 0; color: #e7a49b; font-size: .7rem; }.login-card footer { display: flex; justify-content: space-between; margin-top: 21px; border-top: 1px solid var(--line); padding-top: 17px; color: #737d7d; font-size: .62rem; }.login-card code { color: var(--olive-bright); }
.login-card > :deep(.brand-logo) { margin-bottom: 24px; }
.forgot-link { justify-self: end; border: 0; background: transparent; padding: 0; color: var(--olive-bright); font-size: .61rem; }.forgot-form { margin-top: 18px; border-top: 1px solid var(--line); padding-top: 18px; }.forgot-form p { margin: 0; color: #aab2b0; font-size: .62rem; line-height: 1.5; }.create-account { margin-top: 20px; color: #899292; font-size: .68rem; text-align: center; }.create-account a { color: var(--olive-bright); font-weight: 750; }
@media (max-width: 900px) { .login-shell { grid-template-columns: 1fr; }.login-copy { display: none; }.login-card { width: min(100%, 520px); margin: auto; } }
@media (max-width: 560px) { .login-page { padding: 112px 0 40px; }.demo-users { grid-template-columns: 1fr; }.demo-users button { min-height: 58px; grid-template-columns: auto 1fr; justify-items: start; text-align: left; }.demo-users small { display: block; color: #667171; font-size: .5rem; } }
</style>
