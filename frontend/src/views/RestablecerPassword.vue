<template>
  <div
    class="flex flex-col items-center bg-white border-2 border-gray-300 rounded-md shadow-2xl shadow-black/40
           px-5 py-3 md:px-10 md:py-8 md:w-2/5 mt-16 md:mt-0"
  >
    <h1 class="base-h1 text-xl md:text-2xl text-center">Restablecer contraseña</h1>
    <p class="info-text base-p text-sm mt-2 text-center text-gray-600">
      Ingresa una nueva contraseña para tu cuenta
    </p>

    <form class="mt-4 base-flex-col w-full" @submit.prevent="handleReset">
      <div class="relative w-full">
        <input
          v-model="password"
          :type="verPassword ? 'text' : 'password'"
          class="input-style pr-10"
          placeholder="Nueva contraseña"
          required
        />
        <button type="button"
                class="icon-button"
                @click="verPassword = !verPassword">
          <img :src="verPassword ? visibleIco : hiddenIco" alt="ver" class="h-6 md:h-7" />
        </button>
      </div>
      <div class="relative w-full mt-3">
        <input
          v-model="confirmPassword"
          :type="verConfirm ? 'text' : 'password'"
          class="input-style pr-10"
          placeholder="Confirmar contraseña"
          required
        />
        <button type="button"
                class="icon-button"
                @click="verConfirm = !verConfirm">
          <img :src="verConfirm ? visibleIco : hiddenIco" alt="ver" class="h-6 md:h-7" />
        </button>
      </div>
      <p v-if="passwordsNoCoinciden" class="text-red-600 text-sm mt-2 text-center">
        Las contraseñas no coinciden.
      </p>
      <button
        type="submit"
        :disabled="isSubmitDisabled"
        class="base-p text-xl md:text-base mt-4 w-full py-2 px-4 bg-amber-400 hover:bg-amber-500 
               text-white font-medium rounded-lg shadow-md transition-colors duration-200
               focus:outline-none focus:ring-2 focus:ring-amber-400 focus:ring-opacity-75
               disabled:bg-gray-300 disabled:cursor-not-allowed"
      >
        Confirmar nueva contraseña
      </button>
    </form>

    <div v-if="message" 
    class="flex flex-wrap justify-center items-center mt-2 text-sm text-gray-600  p-2 gap-1" 
    :class="success ? 'text-emerald-600' : 'text-red-600'">
      <p>{{ success? "Cambio de contraseña exitoso" : "Error al cambiar contraseña" }}</p>
      <img :src="success ? CorrectIcon : ErrorIcon" alt="resultado de la solicitud" class="h-7 md:h-8 object-contain" />
    </div>

    <p class="text-gray-600 text-sm mt-3">
        ¿Regresar a login?
        <router-link to="/login">
            <span class="text-sky-600 font-medium underline">Haga click aquí</span>
        </router-link>
    </p>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import visibleIco from '../assets/icons/visible-icon.ico'
import hiddenIco from '../assets/icons/hidden-icon.ico'
import CorrectIcon from "../assets/icons/correct-icon.ico"
import ErrorIcon from "../assets/icons/incorrect-icon.ico"
import solicitudRecuperacionCuentaService from '../services/solicitudRecuperacionCuentaService'

const password = ref('')
const confirmPassword = ref('')
const verPassword = ref(false)
const verConfirm = ref(false)

const message = ref('')
const success = ref(false)

const route = useRoute()
const token = ref('')

onMounted(() =>{
    token.value = route.query.token
})

const passwordsNoCoinciden = computed(() => {
  return password.value && confirmPassword.value && password.value !== confirmPassword.value
})

const isSubmitDisabled = computed(() => {
  return !password.value || !confirmPassword.value || passwordsNoCoinciden.value
})

const handleReset = async () => {
  if (isSubmitDisabled.value || !token) return
  const result = await solicitudRecuperacionCuentaService.resetPassword(token.value, password.value)
  success.value = result
  password.value = ''
  confirmPassword.value = ''
  message.value = 'a'
  setTimeout(() => (message.value = ''), 3000)
}
</script>

<style scoped>
.input-style {
  @apply bg-white py-2 px-3 rounded-lg border-2 text-gray-600
    border-gray-300 text-lg md:text-base outline-none focus:border-2 focus:border-amber-500
    placeholder:text-gray-400 transition-all duration-150 ease-in-out w-full;
}

.icon-button {
  @apply absolute right-2 top-1/2 transform -translate-y-1/2 w-8 h-8 flex 
         items-center justify-center hover:bg-gray-200 rounded-full;
}
</style>
