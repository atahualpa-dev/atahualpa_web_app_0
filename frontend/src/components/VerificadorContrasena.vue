<template>
    <div class="relative bg-blanco rounded-lg shadow-lg p-6 max-w-xs w-full">
        <button @click="closeForm"
        class="absolute right-3 top-2 font-medium md:text-2xl text-3xl text-gray-600">
            &times;</button>
        <h4 class="font-semibold mb-2">Ingrese su contraseña y presione Enter para confirmar la acción</h4>
        <form @submit.prevent @keydown.enter.prevent="confirmPassword">
            <input v-model="password" type="password" class="base-input w-full mt-2">
        </form>
    </div>
</template>
<script setup>
import {ref} from 'vue'
import authService from '../services/auth.js';
const emit = defineEmits(['authenticationResult']);
const password = ref('');

const confirmPassword = async () =>{
    if(!password.value.trim()) return;
    const result = await authService.confirmPassword(password.value);
    emit('authenticationResult', result);
}

const closeForm = () => {
    emit('authenticationResult', false);
}

</script>
<style scoped>

</style>