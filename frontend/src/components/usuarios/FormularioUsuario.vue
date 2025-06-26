<template>
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
            <h3 class="text-lg font-semibold">{{ props.mode === 'update' ? 'Editar Usuario' : 'Nuevo Usuario' }}</h3>
            <button @click="closeForm" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
        </div>
        <form class="space-y-4 p-6" @submit.prevent="saveData" @keydown.enter.prevent>
            <div>
                <label class="block text-sm font-medium obligatorio">Usuario</label>
                <input v-model="dataForm.username"  class="base-input w-full" maxlength="150" required />
                <span v-if="userExists" class="text-red-500 text-xs">El usuario ya existe</span>
            </div>
            <div v-if="props.mode === 'create'">
                <label class="block text-sm font-medium obligatorio">Contraseña</label>
                <input v-model="dataForm.password" type="password" class="base-input w-full" maxlength="128" required />
            </div>
            <div v-else>
                <label class="block text-sm font-medium obligatorio">Contraseña (dejar vacío para no cambiar)</label>
                <input v-model="dataForm.password" type="password" class="base-input w-full" maxlength="128" />
            </div>
            <div>
                <label class="block text-sm font-medium obligatorio">Nombres</label>
                <input v-model="dataForm.first_name" class="base-input w-full" maxlength="150" required />
            </div>
            <div>
                <label class="block text-sm font-medium">Apellidos</label>
                <input v-model="dataForm.last_name" class="base-input w-full" maxlength="150" />
            </div>
            <div>
                <label class="block text-sm font-medium obligatorio">Email</label>
                <input v-model="dataForm.email" class="base-input w-full" maxlength="254" required />
                <span v-if="emailExists" class="text-red-500 text-xs">El email ya existe</span>
            </div>
            <div>
                <label class="block text-sm font-medium">Roles</label>
                <div class="flex flex-wrap gap-2">
                    <select v-model="selectedGroup" class="base-input flex-1">
                        <option :value="null" disabled>Selecciona un rol</option>
                        <option v-for="group in groups" :key="group.id" :value="group">{{ group.name }}</option>
                    </select>
                    <button type="button" class="bg-blue-500 text-white px-2 py-1 rounded" @click="addGroup">Agregar</button>
                </div>
                <div class="flex flex-wrap gap-2 mt-2">
                    <span v-for="group in selectedGroups" :key="group.id" class="bg-blue-100 text-blue-800 px-2 py-1 rounded flex items-center">
                        {{ group.name }}
                        <button type="button" class="ml-1 text-xl  text-red-500" @click="removeGroup(group.id)">&times;</button>
                    </span>
                </div>
            </div>
            <div class="flex items-center gap-2">
                <input type="checkbox" v-model="dataForm.is_active" id="activo" />
                <label for="activo" class="text-sm">Activo</label>
            </div>
            <div class="flex justify-end gap-2 pt-4">
                <button type="button" class="base-button py-1 px-3 bg-red-500 text-white hover:bg-red-600" @click="closeForm">Cancelar</button>
                <button type="submit" class="base-button py-1 px-3 bg-blue-600 text-white" :disabled="isSaveButtonDisabled">
                    {{ props.mode === 'update' ? 'Guardar Cambios' : 'Crear Usuario' }}
                </button>
            </div>
        </form>

        <!-- Modal de confirmación para eliminar rol -->
        <div v-if="showConfirmRemove" class="fixed inset-0 bg-black bg-opacity-40 z-50 flex items-center justify-center">
            <div class="bg-white rounded-lg shadow-lg p-6 max-w-xs w-full">
                <h4 class="font-semibold mb-2">Confirmar acción</h4>
                <p class="mb-4">¿Estás seguro que deseas quitar el rol <b>{{ groupToRemove?.name }}</b> de este usuario?</p>
                <div class="flex justify-end gap-2">
                    <button class="bg-gray-200 px-3 py-1 rounded" @click="cancelRemoveGroup">Cancelar</button>
                    <button class="bg-red-600 text-white px-3 py-1 rounded" @click="confirmRemoveGroup">Quitar</button>
                </div>
            </div>
        </div>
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
const emailExists = ref(false);

// Modal de confirmación para quitar rol
const showConfirmRemove = ref(false)
const groupToRemove = ref(null)

const props = defineProps({ 
    formularioActivo: Boolean,
    mode: {
        type: String,
        default: 'create' 
    },
    usuario: {
        type: Object,
        default: null
    }
})
const emit = defineEmits(['closeForm', 'formResult']);

// Cargar grupos al montar
onMounted(async () => {
    try {
        const response = await api.get('usuarios/groups')
        if (response.data) {
            groups.value = response.data
        }
    } catch (error) {
        console.error('Error al cargar los grupos:', error)
    }
});

// --- Mueve clearForm aquí ---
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

// Observa cambios en usuario y mode para rellenar el formulario
watch(
    [() => props.usuario, () => props.mode, () => groups.value],
    ([nuevoUsuario, modo]) => {
        if (modo === 'update' && nuevoUsuario) {
            dataForm.value = {
                username: nuevoUsuario.username || '',
                password: '',
                first_name: nuevoUsuario.first_name || '',
                last_name: nuevoUsuario.last_name || '',
                email: nuevoUsuario.email || '',
                is_active: nuevoUsuario.is_active ?? true,
                groups: nuevoUsuario.groups ? [...nuevoUsuario.groups] : []
            }
            // Mapear los IDs de grupos a objetos grupo
            selectedGroups.value = groups.value.filter(g => dataForm.value.groups.includes(g.id))
        } else if (modo === 'create') {
            clearForm();
        }
    },
    { immediate: true }
);

async function saveData (){
    const selectedGroupIds = selectedGroups.value.map(group => group.id);
    dataForm.value.groups = selectedGroupIds;

    // Elimina password si está vacío y es edición
    if (props.mode === 'update' && !dataForm.value.password) {
        delete dataForm.value.password;
    }

    let result = false;
    try {
        if (props.mode === 'create') {
            await api.post('usuarios/', dataForm.value);
            result = true;
        } else if (props.mode === 'update' && props.usuario) {
            await api.put(`usuarios/${props.usuario.id}/`, dataForm.value);
            result = true;
        }
    } catch (e) {
        result = false;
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
    if (!newValue.trim()) {
        userExists.value = false;
        return;
    }
    setTimeout( async () =>{
        const result = await userService.existsUsername(newValue, props.usuario?.id);
        userExists.value = result;
    }, 900);
});

watch(()=> dataForm.value.email ,
    (newValue) => {
    if (!newValue.trim()) {
        emailExists.value = false;
        return;
    }
    setTimeout( async () =>{
        const result = await userService.existsUserEmail(newValue, props.usuario?.id);
        emailExists.value = result;
    }, 900);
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
    const group = selectedGroups.value.find(g => g.id === id)
    groupToRemove.value = group
    showConfirmRemove.value = true
}

const cancelRemoveGroup = () => {
    showConfirmRemove.value = false
    groupToRemove.value = null
}

const confirmRemoveGroup = () => {
    if (groupToRemove.value) {
        selectedGroups.value = selectedGroups.value.filter(group => group.id !== groupToRemove.value.id)
    }
    showConfirmRemove.value = false
    groupToRemove.value = null
}

const closeForm = () => {
    clearForm();
    emit('closeForm'); 
}
</script>
