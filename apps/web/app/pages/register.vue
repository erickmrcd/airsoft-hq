<script setup lang="ts">
const route = useRoute()
const auth = useAuthStore()
const busy = ref(false)
const created = ref(false)
const showPassword = ref(false)
const showRepeatPassword = ref(false)
const generalError = ref('')
const fieldErrors = reactive({
  callsign: '',
  firstName: '',
  lastName: '',
  email: '',
  phone: '',
  password: '',
  repeatPassword: '',
  privacy: '',
})
const form = reactive({
  callsign: '',
  firstName: '',
  lastName: '',
  email: '',
  phone: '',
  password: '',
  repeatPassword: '',
  privacyAccepted: false,
  marketingConsent: false,
})

useSeoMeta({ title: 'Crear cuenta' })

const redirectPath = computed(() => {
  const value = typeof route.query.redirect === 'string' ? route.query.redirect : ''
  return value.startsWith('/') && !value.startsWith('//') ? value : ''
})
const passwordReady = computed(() => form.password.length >= 8)

function validate() {
  Object.assign(fieldErrors, {
    callsign: '',
    firstName: '',
    lastName: '',
    email: '',
    phone: '',
    password: '',
    repeatPassword: '',
    privacy: '',
  })
  if (form.callsign.trim().length < 2)
    fieldErrors.callsign = 'Elige un alias de al menos 2 caracteres.'
  if (form.firstName.trim().length < 2)
    fieldErrors.firstName = 'Indica tu nombre.'
  if (form.lastName.trim().length < 2)
    fieldErrors.lastName = 'Indica tus apellidos.'
  if (!/^\S+@\S+\.\S+$/.test(form.email))
    fieldErrors.email = 'Introduce un email válido.'
  if (!/^\+?[0-9][0-9 ()-]{7,24}$/.test(form.phone))
    fieldErrors.phone = 'Introduce un teléfono válido.'
  if (!passwordReady.value)
    fieldErrors.password = 'Usa al menos 8 caracteres.'
  if (form.repeatPassword !== form.password)
    fieldErrors.repeatPassword = 'Las contraseñas no coinciden.'
  if (!form.privacyAccepted)
    fieldErrors.privacy = 'Debes aceptar la política de privacidad.'
  return Object.values(fieldErrors).every(value => !value)
}

async function submit() {
  generalError.value = ''
  if (!validate())
    return
  busy.value = true
  try {
    await auth.register({
      callsign: form.callsign,
      first_name: form.firstName,
      last_name: form.lastName,
      email: form.email,
      phone: form.phone,
      password: form.password,
      privacy_accepted: true,
      marketing_consent: form.marketingConsent,
    })
    created.value = true
    if (redirectPath.value)
      setTimeout(() => navigateTo(redirectPath.value), 1200)
  }
  catch (reason) {
    const message = apiErrorMessage(reason)
    generalError.value = message
    if (message.toLowerCase().includes('alias'))
      fieldErrors.callsign = message
    if (message.toLowerCase().includes('email'))
      fieldErrors.email = message
  }
  finally {
    busy.value = false
  }
}
</script>

<template>
  <main class="register-page">
    <div class="container register-shell">
      <section class="register-intro">
        <span class="eyebrow">Comunidad IOP</span>
        <h1>Tu próxima partida empieza aquí.</h1>
        <p>Crea tu perfil de jugador para apuntarte, guardar tus réplicas y tener toda la información del campo a mano.</p>
        <ul>
          <li><UIcon name="i-lucide-check" />Alta inmediata y gratuita</li>
          <li><UIcon name="i-lucide-check" />Solo pedimos los datos necesarios</li>
          <li><UIcon name="i-lucide-check" />Pago siempre en el campo</li>
        </ul>
      </section>

      <section v-if="created" class="register-card success-card" aria-live="polite">
        <span class="success-icon"><UIcon name="i-lucide-check" /></span>
        <span class="eyebrow">Cuenta creada</span>
        <h2>Bienvenido, {{ auth.user?.callsign || auth.user?.alias }}</h2>
        <p v-if="redirectPath">Tu sesión ya está iniciada. Volvemos a tu inscripción.</p>
        <p v-else>Tu perfil está listo. Puedes completar el equipamiento ahora o hacerlo más adelante.</p>
        <NuxtLink v-if="redirectPath" :to="redirectPath" class="button button--primary">Continuar inscripción <UIcon name="i-lucide-arrow-right" /></NuxtLink>
        <div v-else class="onboarding-actions">
          <NuxtLink to="/account/replicas" class="button button--primary">Añadir mi réplica</NuxtLink>
          <NuxtLink to="/account" class="button button--ghost">Ir a mi cuenta</NuxtLink>
          <NuxtLink to="/eventos">Ahora no, ver partidas</NuxtLink>
        </div>
      </section>

      <section v-else class="register-card">
        <header>
          <span>Paso único</span>
          <h2>Crear cuenta</h2>
          <p v-if="redirectPath">Al terminar volverás automáticamente a la inscripción.</p>
          <p v-else>Te llevará menos de un minuto.</p>
        </header>
        <form novalidate @submit.prevent="submit">
          <label class="field field--full">Alias / callsign
            <input v-model="form.callsign" name="callsign" autocomplete="nickname" maxlength="80" placeholder="Ej. Viper" :aria-invalid="Boolean(fieldErrors.callsign)">
            <small>Así te verá el resto de jugadores.</small>
            <em v-if="fieldErrors.callsign">{{ fieldErrors.callsign }}</em>
          </label>
          <label class="field">Nombre
            <input v-model="form.firstName" name="firstName" autocomplete="given-name" placeholder="Tu nombre" :aria-invalid="Boolean(fieldErrors.firstName)">
            <em v-if="fieldErrors.firstName">{{ fieldErrors.firstName }}</em>
          </label>
          <label class="field">Apellidos
            <input v-model="form.lastName" name="lastName" autocomplete="family-name" placeholder="Tus apellidos" :aria-invalid="Boolean(fieldErrors.lastName)">
            <em v-if="fieldErrors.lastName">{{ fieldErrors.lastName }}</em>
          </label>
          <label class="field field--full">Email
            <input v-model="form.email" name="email" type="email" autocomplete="email" inputmode="email" placeholder="tu@email.com" :aria-invalid="Boolean(fieldErrors.email)">
            <em v-if="fieldErrors.email">{{ fieldErrors.email }}</em>
          </label>
          <label class="field field--full">Teléfono
            <input v-model="form.phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="+34 600 000 000" :aria-invalid="Boolean(fieldErrors.phone)">
            <em v-if="fieldErrors.phone">{{ fieldErrors.phone }}</em>
          </label>
          <label class="field">Contraseña
            <span class="password-field"><input v-model="form.password" name="password" :type="showPassword ? 'text' : 'password'" autocomplete="new-password" :aria-invalid="Boolean(fieldErrors.password)"><button type="button" @click="showPassword = !showPassword">{{ showPassword ? 'Ocultar' : 'Ver' }}</button></span>
            <small :class="{ ready: passwordReady }"><UIcon name="i-lucide-check" />Mínimo 8 caracteres</small>
            <em v-if="fieldErrors.password">{{ fieldErrors.password }}</em>
          </label>
          <label class="field">Repetir contraseña
            <span class="password-field"><input v-model="form.repeatPassword" name="repeatPassword" :type="showRepeatPassword ? 'text' : 'password'" autocomplete="new-password" :aria-invalid="Boolean(fieldErrors.repeatPassword)"><button type="button" @click="showRepeatPassword = !showRepeatPassword">{{ showRepeatPassword ? 'Ocultar' : 'Ver' }}</button></span>
            <em v-if="fieldErrors.repeatPassword">{{ fieldErrors.repeatPassword }}</em>
          </label>
          <div class="consents field--full">
            <label><input v-model="form.privacyAccepted" name="privacy" type="checkbox"><span>Acepto la <NuxtLink to="/privacidad">política de privacidad</NuxtLink>. <b>Obligatorio</b></span></label>
            <em v-if="fieldErrors.privacy">{{ fieldErrors.privacy }}</em>
            <label><input v-model="form.marketingConsent" name="marketing" type="checkbox"><span>Quiero recibir novedades y próximas partidas. Opcional.</span></label>
          </div>
          <p v-if="generalError" class="form-error field--full" role="alert">{{ generalError }}</p>
          <button type="submit" class="button button--primary field--full" :disabled="busy">{{ busy ? 'Creando cuenta…' : 'Crear mi cuenta' }} <UIcon name="i-lucide-arrow-right" /></button>
        </form>
        <footer>¿Ya tienes cuenta? <NuxtLink :to="{ path: '/login', query: redirectPath ? { redirect: redirectPath } : {} }">Iniciar sesión</NuxtLink></footer>
      </section>
    </div>
  </main>
</template>

<style scoped>
.register-page { min-height: 100vh; display: grid; align-items: center; background: radial-gradient(circle at 20% 10%, rgba(135,147,107,.17), transparent 32rem), linear-gradient(110deg, rgba(7,10,11,.88), #080b0c), url('/images/hero-squad.png') center/cover; padding: 132px 0 70px; }
.register-shell { display: grid; grid-template-columns: minmax(280px, .8fr) minmax(520px, 680px); align-items: center; gap: clamp(42px, 7vw, 110px); }
.register-intro h1 { max-width: 620px; margin: 22px 0; font-family: var(--display); font-size: clamp(3.8rem, 7vw, 7rem); font-weight: 750; letter-spacing: -.045em; line-height: .83; text-transform: uppercase; }
.register-intro p { max-width: 550px; color: #a7afad; line-height: 1.7; }
.register-intro ul { display: grid; gap: 12px; margin: 30px 0 0; padding: 0; list-style: none; color: #a7afad; font-size: .72rem; }
.register-intro li { display: flex; align-items: center; gap: 9px; }.register-intro li svg { color: var(--olive-bright); }
.register-card { border: 1px solid var(--line-strong); background: rgba(15,21,23,.97); padding: clamp(24px, 4vw, 38px); backdrop-filter: blur(24px); }
.register-card header > span { color: var(--olive-bright); font-size: .58rem; font-weight: 750; letter-spacing: .12em; text-transform: uppercase; }
.register-card h2 { margin: 9px 0; font-family: var(--display); font-size: clamp(2.4rem, 5vw, 3.2rem); line-height: .95; text-transform: uppercase; }
.register-card header p,.success-card > p { margin: 0; color: #7e8989; font-size: .74rem; line-height: 1.55; }
form { display: grid; grid-template-columns: 1fr 1fr; gap: 16px 14px; margin-top: 25px; }.field { display: grid; align-content: start; gap: 7px; color: #aeb5b3; font-size: .68rem; font-weight: 650; }.field--full { grid-column: 1 / -1; }
.field input:not([type='checkbox']) { width: 100%; min-height: 50px; border: 1px solid var(--line-strong); border-radius: 0; outline: 0; background: #0a0f11; padding: 0 14px; color: var(--paper); }.field input:focus { border-color: var(--olive-bright); }.field input[aria-invalid='true'] { border-color: #b96b63; }
.field small { display: flex; align-items: center; gap: 5px; color: #687373; font-size: .56rem; font-weight: 500; }.field small svg { color: #566060; }.field small.ready,.field small.ready svg { color: var(--olive-bright); }.field em,.consents em { color: #e7a49b; font-size: .58rem; font-style: normal; font-weight: 500; }
.password-field { position: relative; display: block; }.password-field button { position: absolute; top: 0; right: 0; min-width: 52px; height: 50px; border: 0; background: transparent; color: var(--olive-bright); font-size: .6rem; }.password-field input { padding-right: 58px !important; }
.consents { display: grid; gap: 10px; border-top: 1px solid var(--line); padding-top: 16px; }.consents label { display: grid; grid-template-columns: 22px 1fr; align-items: start; gap: 9px; color: #899292; font-size: .62rem; line-height: 1.45; }.consents input { width: 18px; height: 18px; accent-color: var(--olive-bright); }.consents a,.register-card footer a { color: var(--olive-bright); }.consents b { font-weight: 700; color: #bbc2c0; }
form > .button { min-height: 55px; }.form-error { margin: 0; color: #e7a49b; font-size: .66rem; }.register-card footer { margin-top: 21px; border-top: 1px solid var(--line); padding-top: 17px; color: #737d7d; font-size: .64rem; text-align: center; }
.success-card { display: grid; justify-items: start; gap: 15px; }.success-card h2 { margin: 3px 0; }.success-icon { display: grid; width: 58px; height: 58px; place-items: center; border: 1px solid rgba(167,182,138,.5); background: rgba(135,147,107,.13); color: var(--olive-bright); font-size: 1.5rem; }.success-card > .button { width: 100%; margin-top: 8px; }.onboarding-actions { display: grid; width: 100%; gap: 9px; margin-top: 8px; }.onboarding-actions > a:last-child { padding: 8px; color: #7f8989; font-size: .62rem; text-align: center; }
@media (max-width: 980px) { .register-shell { grid-template-columns: 1fr; }.register-intro { display: none; }.register-card { width: min(100%, 680px); margin: auto; } }
@media (max-width: 560px) { .register-page { align-items: start; padding: 104px 0 34px; }.register-shell { width: 100%; }.register-card { border-right: 0; border-left: 0; padding: 25px 20px; } form { grid-template-columns: 1fr; gap: 15px; }.field--full { grid-column: auto; }.register-card h2 { font-size: 2.45rem; } }
</style>
