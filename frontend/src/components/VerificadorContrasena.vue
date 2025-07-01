<template>
    <div class="bg-blanco rounded-lg shadow-lg p-6 max-w-xs w-full">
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

</script>
<style scoped>

</style>