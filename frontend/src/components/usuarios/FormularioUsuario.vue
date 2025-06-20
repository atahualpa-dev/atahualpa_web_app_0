<template>
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
            <h3 class="text-xl font-bold text-gray-800">
                {{ props.mode === 'create' ? 'Registro de Usuario' : 'Editar Usuario' }}
            </h3>
            <button @click="closeForm" class="text-gray-500 hover:text-gray-700 focus:outline-none text-lg font-bold">×</button>
        </div>
        <form class="space-y-4 p-6" @submit.prevent="saveData" @keydown.enter.prevent>
            <p class="text-xs text-gray-500 -mt-3 obligatorio">Campos requeridos</p>
            <div class="space-y-4">
                <div>
                    <label class="block text-sm">Usuario *</label>
                    <input v-model="dataForm.username" :disabled="props.mode === 'update'" class="border rounded w-full px-2 py-1" required />
                </div>
                <div v-if="props.mode === 'create'">
                    <label class="block text-sm">Contraseña *</label>
                    <input v-model="dataForm.password" type="password" class="border rounded w-full px-2 py-1" required />
                </div>
                <div>
                    <label class="block text-sm">Nombre *</label>
                    <input v-model="dataForm.first_name" class="border rounded w-full px-2 py-1" required />
                </div>
                <div>
                    <label class="block text-sm">Apellido *</label>
                    <input v-model="dataForm.last_name" class="border rounded w-full px-2 py-1" required />
                </div>
                <div>
                    <label class="block text-sm">Email *</label>
                    <input v-model="dataForm.email" type="email" class="border rounded w-full px-2 py-1" required />
                </div>
                <div>
                    <label class="block text-sm">Roles</label>
                    <select v-model="selectedGroup" class="border rounded w-full px-2 py-1">
                        <option :value="null">Selecciona un rol</option>
                        <option v-for="group in groups" :key="group.id" :value="group">
                            {{ group.name }}
                        </option>
                    </select>
                    <div class="flex flex-wrap gap-2 mt-2">
                        <span v-for="group in selectedGroups" :key="group.id" class="bg-blue-100 text-blue-800 px-2 py-1 rounded text-xs flex items-center">
                            {{ group.name }}
                            <button type="button" @click="removeGroup(group.id)" class="ml-1 text-red-500 font-bold">×</button>
                        </span>
                    </div>
                    <button type="button" @click="addGroup" class="mt-2 text-xs bg-blue-500 text-white px-2 py-1 rounded">Agregar rol</button>
                </div>
            </div>
            <div class="flex justify-end gap-2 mt-4">
                <button type="button" @click="closeForm" class="px-3 py-1 rounded bg-gray-200">Cancelar</button>
                <button type="submit" :disabled="isSaveButtonDisabled" class="px-3 py-1 rounded bg-green-500 text-white">
                    {{ props.mode === 'create' ? 'Crear' : 'Guardar' }}
                </button>
            </div>
        </form>
    </div>
</template>

<script setup>
import { ref, onMounted, computed, watch } from 'vue';
import userService from '../../services/userService.js';
import api from '../../axios.js';

const groups = ref([]);
const dataForm = ref({
    username: '',
    password: '',
    first_name: '',
    last_name: '',
    email: '',
    is_active: true,
    groups: []
});
const selectedGroup = ref(null);
const selectedGroups = ref([]);
const userExists = ref(false);

const props = defineProps({ 
    formularioActivo: Boolean,
    mode: {
        type: String,
        default: 'create' 
    },
    usuarioEditar: {
        type: Object,
        default: null
    }
})
const emit = defineEmits(['closeForm', 'formResult']);

onMounted(async () => {
    try {
        const response = await api.get('usuarios/groups')
        if (response.data) {
            groups.value = response.data
        }
        // Si es modo update, rellenar datos
        if (props.mode === 'update' && props.usuarioEditar) {
            dataForm.value = {
                ...props.usuarioEditar,
                password: '', // No mostrar la contraseña
                groups: props.usuarioEditar.groups || []
            }
            // Mapear los IDs de grupos a objetos grupo
            selectedGroups.value = groups.value.filter(g => dataForm.value.groups.includes(g.id))
        }
    } catch (error) {
        console.error('Error al cargar los grupos:', error)
    }
});

async function saveData (){
    const selectedGroupIds = selectedGroups.value.map(group => group.id);
    dataForm.value.groups = selectedGroupIds;

    // Elimina password si está vacío y es edición
    if (props.mode === 'update' && !dataForm.value.password) {
        delete dataForm.value.password;
    }

    let result = false;
    switch (props.mode){
        case 'create':
            result = await userService.createUser(dataForm.value);
            break;
        case 'update':
            result = await userService.updateUser(props.usuarioEditar.id, dataForm.value);
            break;
    }
    if (result){
        emit('formResult', { success: true, message: 'Usuario guardado exitosamente.' });
    } else {
        emit('formResult', { success: false,  message: 'Error al guardar el usuario.' });
    }
    closeForm();
}

watch (() => dataForm.value.username, 
    (newValue) =>{
    if (!newValue || props.mode === 'update') {
        userExists.value = false;
        return;
    }
    setTimeout( async () =>{
        const result = await userService.existsUser(newValue);
        userExists.value = result;
    }, 500);
});

const isSaveButtonDisabled = computed(() => {
    if (userExists.value) {
        return true; 
    }
    const requiredFields = ['username', 'first_name', 'email'];
    if (props.mode === 'create') requiredFields.push('password');
    for (const field of requiredFields) {
        if (!dataForm.value[field]) return true;
    }
    return false;
});

const addGroup = () => {
    if (selectedGroup.value && !groupAdded(selectedGroup.value)) {
        selectedGroups.value.push(selectedGroup.value);
        selectedGroup.value = null;
    };
}

const groupAdded = (group) => {
    return selectedGroups.value.some(g => g.id === group.id);
}

const removeGroup = (id) => {
    selectedGroups.value = selectedGroups.value.filter(group => group.id !== id);
}

const clearForm = () => {
    dataForm.value = {
        username: '',
        password: '',
        first_name: '',
        last_name: '',
        email: '',
        is_active: true,
        groups: []
    }
    selectedGroups.value = []
    selectedGroup.value = null
}

const closeForm = () => {
    clearForm();
    emit('closeForm'); 
}
</script>
