<template>
  <div
    class="flex flex-col items-center bg-white border-2 border-gray-300 rounded-md shadow-2xl shadow-black/40
           px-5 py-3 md:px-10 md:py-8 md:w-2/5 mt-16 md:mt-0"
  >
    <h1 class="base-h1 text-xl md:text-2xl text-center">Recuperar cuenta</h1>

    <p class="info-text base-p text-sm mt-1 lg:mt-2 text-center">
      Escribe tu correo asociado a tu cuenta y envía la solicitud para recuperar el acceso.
    </p>

    <p class="info-text base-p text-sm mt-1 lg:mt-2 text-center">
      Recibirás más instrucciones por el mismo medio en un plazo de 24 a 48 horas.
    </p>

    <form class="mt-3 md:mt-5 base-flex-col w-full" @submit.prevent="sendRequest">
        <span v-if="!emailExists && email.trim()" class="text-red-500 text-xs">Este email no existe o está bloqueado</span>
      <input
        v-model="email"
        class="bg-white py-2 px-3 rounded-lg border-2 text-gray-600 border-gray-300 text-lg md:text-base 
               outline-none focus:border-2 focus:border-amber-500 placeholder:text-gray-400 
               transition-all duration-150 ease-in-out"
        type="text"
        maxlength="255"
        required
        placeholder="Ingrese su correo"
      />
      
      <button
        class="base-p text-xl md:text-base mt-3 w-full py-2 px-4 bg-amber-400 hover:bg-amber-500 
               text-white font-medium rounded-lg shadow-md transition-colors duration-200
               focus:outline-none focus:ring-2 focus:ring-amber-400 focus:ring-opacity-75
               disabled:bg-gray-300 disabled:cursor-not-allowed"
        type="submit"
    :disabled="isSendButtonDisabled">
        Enviar solicitud
      </button>
    </form>

    <div v-if="message" 
    class="flex flex-wrap justify-center items-center mt-2 text-sm text-gray-600  p-2 gap-1" 
    :class="success ? 'text-emerald-600' : 'text-red-600'">
      <p>{{ success? "Solicitud enviada exitosamente" : "Error al enviar la solicitud" }}</p>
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
import {ref, computed, watch} from "vue";
import userService from "../services/userService";
import solicitudRecuperacionCuentaService from "../services/solicitudRecuperacionCuentaService";
import CorrectIcon from "../assets/icons/correct-icon.ico"
import ErrorIcon from "../assets/icons/incorrect-icon.ico"

const success = ref(false);
const email = ref('');
const message = ref('');
const emailExists = ref(false);

const isSendButtonDisabled = computed(() =>{
  return !emailExists.value || !email.value.trim();
})

watch(() => email.value, (newValue) => {
  if (!newValue.trim()) {
    emailExists.value = false;
    return;
  }
  setTimeout( async () =>{
    const result = await userService.existsUserEmail(newValue, null, true);
    emailExists.value = result;
  }, 1000);
});

const sendRequest = async () =>{
  const result = await solicitudRecuperacionCuentaService.createSolicitud(email.value);
  email.value = '';
  success.value = result;
  message.value = 'a';
  setTimeout(() => {
    message.value = '';
  }, 2000);
}


</script>
