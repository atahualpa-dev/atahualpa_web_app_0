<template>
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex flex-col ">
            <div class="flex justify-between items-center">
                <h3 class="text-lg font-semibold">Información de perfil</h3>
                <button @click="closeForm" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
            </div>
            
            <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-6 py-2 text-center font-semibold">
            {{ mensaje }}
            </div>
        </div>

        <form class="space-y-4 p-6" @submit.prevent="saveData" @keydown.enter.prevent>
            <div>
                <label class="block text-sm font-medium obligatorio">Usuario</label>
                <input v-model="dataForm.username" class="base-input w-full" maxlength="150" required />
                <span v-if="userExists" class="text-red-500 text-xs">El usuario ya existe</span>
            </div>

            <div>
                <label class="block text-sm font-medium obligatorio">Nombre</label>
                <input v-model="dataForm.first_name" class="base-input w-full" maxlength="150" required />
            </div>

            <div>
                <label class="block text-sm font-medium">Apellido</label>
                <input v-model="dataForm.last_name" class="base-input w-full" maxlength="150" />
            </div>

            <div>
                <label class="block text-sm font-medium obligatorio">Email</label>
                <input v-model="dataForm.email" class="base-input w-full" maxlength="254" required />
                <span v-if="emailExists" class="text-red-500 text-xs">El email ya existe</span>
            </div>

            <div>
                <label class="block text-sm font-medium">Nueva contraseña</label>
                <div class="relative w-full">
                <input 
                v-model="dataForm.password" 
                :type="verContrasena ? 'text' : 'password'" 
                 class="base-input w-full" 
                :disabled="!cambioContrasenaAutorizado"
                maxlength="255" />
                <button type="button" @click.stop.prevent="verContrasena = !verContrasena" class="absolute right-2 top-1/2 transform -translate-y-1/2 w-8 h-8 flex 
                    items-center justify-center hover:bg-gray-200 rounded-full">
                    <img :src="verContrasena ? visibleIco : hiddenIco" alt="icono ver contraseña"
                        class="h-6 md:h-7 object-contain" />
                </button>
            </div>
                <p v-if="!cambioContrasenaAutorizado" class="text-red-500 text-xs mt-1"> No está autorizado para cambiar
                    la contraseña, debe esperar 30 días</p>
                <p class="text-gray-500 text-xs mt-1"><span class="font-semibold">Última vez cambiada:</span> {{
                    dataForm.fecha_contrasena_cambiada ? formatDate(dataForm.fecha_contrasena_cambiada) : 'Nunca' }}</p>
            </div>

            
            <div class="flex justify-end gap-2 pt-4">
                <button type="submit" class="base-button py-1 px-3 bg-blue-600 text-white"
                    :disabled="isSaveButtonDisabled">
                    Guardar cambios
                </button>
            </div>
        </form>
    </div>
</template>

<script setup>
import { ref, onMounted, computed, watch } from 'vue';
import userService from '../services/userService.js';
import visibleIco from '../assets/icons/visible-icon.ico';
import hiddenIco from '../assets/icons/hidden-icon.ico';
import { useUserStore } from '../stores/userStore.js';

const emit = defineEmits(['closeForm']);
const cambioContrasenaAutorizado = ref(false);
const verContrasena = ref(false);
const mensaje = ref('');
const exito = ref(false);
const userGroups = ref([]);
const userStore = useUserStore();

onMounted(async () => {
    const userInfo = await userService.me()
    if (userInfo) {
        cambioContrasenaAutorizado.value = userInfo.cambio_contrasena_autorizado
        dataForm.value.id = userInfo.id
        dataForm.value.username = userInfo.username
        dataForm.value.first_name = userInfo.first_name
        dataForm.value.last_name = userInfo.last_name
        dataForm.value.email = userInfo.email
        dataForm.value.fecha_contrasena_cambiada = userInfo.fecha_contrasena_cambiada
    }
    const groups = await userService.getGroups()
    if (groups) {
        userGroups.value = groups
    }
})


const dataForm = ref({
    id: null,
    username: '',
    password: '',
    first_name: '',
    last_name: '',
    email: '',
    fecha_contrasena_cambiada: '',
});

const userExists = ref(false);
const emailExists = ref(false);

const clearForm = () => {
    dataForm.value = { username: '', password: '', first_name: '', last_name: '', email: '' };
}


async function saveData() {
    if (dataForm.value.password) {
        dataForm.value.fecha_contrasena_cambiada = new Date().toISOString();
    }
    
    const results = await userService.updateUserProfile(dataForm.value?.id, dataForm.value);
    if(results.success){
        cambioContrasenaAutorizado.value = results.data.cambio_contrasena_autorizado
        dataForm.value.fecha_contrasena_cambiada = results.data.fecha_contrasena_cambiada
        verContrasena.value = false
        mensaje.value = 'Perfil actualizado correctamente.'
        exito.value = true
        userStore.setUserDataNew({
                username: results.data.username,
                first_name: results.data.first_name,
                last_name: results.data.last_name,
                email: results.data.email,
                groups: userGroups.value.map(g => g.name)
            })
        setTimeout(() => {
            mensaje.value = ''
            exito.value = false
            closeForm();
        }, 1500);
    }else{
        mensaje.value = 'Error al actualizar el perfil.'
        verContrasena.value = false
        exito.value = false
        setTimeout(() => {
            mensaje.value = ''
            exito.value = false
        }, 1500);
    }
}

watch(() => dataForm.value.username, async (newValue) => {
    if (!newValue.trim()) { userExists.value = false; return; }
    setTimeout(async () => {
        const result = await userService.existsUsername(newValue, dataForm.value?.id);
        userExists.value = result;
    }, 500);
});

watch(() => dataForm.value.email, async (newValue) => {
    if (!newValue.trim()) { emailExists.value = false; return; }
    setTimeout(async () => {
        const result = await userService.existsUserEmail(newValue, dataForm.value?.id);
        emailExists.value = result;
    }, 500);
});

const isSaveButtonDisabled = computed(() => {
    if (userExists.value || emailExists.value) return true;
    const requiredFields = ['username', 'first_name', 'email'];
    return requiredFields.some(field => !dataForm.value[field]);
});

const closeForm = () => {
    clearForm();
    emit('closeForm');
}

const formatDate = (dateString) => {
    const date = new Date(dateString);
    return new Intl.DateTimeFormat('es-ES', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    }).format(date);
};
</script>
