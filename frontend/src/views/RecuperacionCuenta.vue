<template>
  <div
    class="flex flex-col items-center bg-white border-2 border-gray-300 rounded-md shadow-2xl shadow-black/40
           px-5 py-3 md:px-10 md:py-8 md:w-2/5 mt-16 md:mt-0"
  >
    <h1 class="base-h1 text-xl md:text-2xl text-center">Recuperar contraseña</h1>

    <p class="info-text base-p text-sm mt-1 lg:mt-2 text-center">
      Escribe tu nombre de usuario y envía la solicitud para recuperar el acceso.
    </p>

    <p class="info-text base-p text-sm mt-1 lg:mt-2 text-center">
      Recibirás un correo con tus credenciales en un plazo de 24 a 48 horas.
    </p>

    <form class="mt-3 md:mt-5 base-flex-col w-full" @submit.prevent="handlePasswordReset">
        <span v-if="!userExists && username.trim()" class="text-red-500 text-xs">Este usuario no existe o está bloqueado</span>
      <input
        v-model="username"
        class="bg-white py-2 px-3 rounded-lg border-2 text-gray-600 border-gray-300 text-lg md:text-base 
               outline-none focus:border-2 focus:border-amber-500 placeholder:text-gray-400 
               transition-all duration-150 ease-in-out"
        type="text"
        maxlength="255"
        required
        placeholder="Nombre de usuario"
      />
      
      <input class="bg-white py-2 px-3 rounded-lg border-2 text-gray-600 border-gray-300 text-lg md:text-base 
               outline-none focus:border-2 focus:border-amber-500 placeholder:text-gray-400 
               transition-all duration-150 ease-in-out"
      v-model="email"
      type="email" 
      required 
      placeholder="Email de recuperación" />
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

    <p
      v-if="message"
      class="base-p mt-3 md:mt-5 font-semibold text-center mx-auto w-2/3"
      :class="{ 'text-amber-600': !isError, 'text-red-600': isError }"
    >
      {{ message }}
    </p>
  </div>
</template>

<script setup>
import {ref, computed, watch} from "vue";
import userService from "../services/userService";

const username = ref('');
const message = ref('');
const userExists = ref(false);
const email = ref('');
const isError = ref(false);

const isSendButtonDisabled = computed(() =>{
  return !userExists.value || !username.value.trim() || !email.value.trim();
})

watch(() => username.value, (newValue) => {
  if (!newValue.trim()) {
    userExists.value = false;
    return;
  }
  setTimeout( async () =>{
    const result = await userService.existsUsername(newValue, null, true);
    userExists.value = result;
  }, 1000);
});

const sendRequest = async () =>{

}


</script>
