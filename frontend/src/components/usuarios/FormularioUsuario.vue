<template>
    
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
            <h3 class="text-xl font-bold text-gray-800">Registro de Usuario</h3>
            <button @click="closeForm" class="text-gray-500 hover:text-gray-700 focus:outline-none text-lg font-bold">
                X
            </button>
        </div>

        <form class="space-y-4 p-6" @submit.prevent="saveData" @keydown.enter.prevent>
            <p class="text-xs text-gray-500 -mt-3 obligatorio">Campos requeridos</p>

            <div class="space-y-4">
                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">
                        Username <span class="text-red-500">*</span> 
                        <span v-show="userExists" class="text-gray-500 text-sm"> (Usuario ya existe)</span>
                    </label>
                    <input type="text" required v-model="dataForm.username"
                        class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all" />
                </div>

                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">
                        Contraseña <span class="text-red-500">*</span>
                    </label>
                    <input type="password" required v-model="dataForm.password"
                        class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all" />
                </div>

                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">
                        Nombre <span class="text-red-500">*</span>
                    </label>
                    <input type="text" required v-model="dataForm.first_name"
                        class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all" />
                </div>

                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">
                        Apellido
                    </label>
                    <input type="text" v-model="dataForm.last_name"
                        class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all" />
                </div>

                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">
                        Correo electrónico <span class="text-red-500">*</span>
                    </label>
                    <input type="email" required v-model="dataForm.email"
                        class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all" />
                </div>

                <div class="flex gap-2 flex-wrap">
                    <label class="block text-sm font-medium text-gray-700 mb-1">Usuario activo:
                    </label>
                    <input type="checkbox" v-model="dataForm.is_active" class="w-5 h-5 text-lg" />
                </div>

                <div class="pt-4 border-t border-gray-100">
                    <h3 class="text-lg font-semibold text-gray-800 mb-3">
                        Asignación de Roles
                    </h3>

                    <div class="mb-4">
                        <label class="block text-sm font-medium text-gray-700 mb-2">
                            Seleccione roles
                        </label>
                        <select v-model="selectedGroup" @change="addGroup"
                            class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all">
                            <option value="" disabled selected>Seleccione un rol...</option>
                            <option v-for="group in groups" :key="group.id" :value="group">
                                {{ group.name }}
                            </option>
                        </select>
                    </div>

                    <div v-if="selectedGroups.length > 0" class="bg-amber-50 border border-amber-100 rounded-xl p-4">
                        <h4 class="text-sm font-medium text-gray-700 mb-3">
                            Roles asignados:
                        </h4>
                        <ul class="flex flex-wrap gap-2">
                            <li v-for="group in selectedGroups" :key="group.id"
                                class="relative pl-3 pr-8 py-1.5 bg-white border border-amber-200 rounded-full text-sm text-gray-700 shadow-sm">
                                {{ group.name }}
                                <button @click.stop.prevent="removeGroup(group.id)"
                                    class="absolute -top-2 -right-2 w-5 h-5 flex items-center justify-center bg-red-500 text-white rounded-full hover:bg-red-600 transition-colors focus:outline-none focus:ring-2 focus:ring-red-300">
                                    x
                                </button>
                            </li>
                        </ul>
                    </div>
                </div>
            </div>

            <div class="flex justify-end gap-3 pt-4 sticky bottom-0 bg-white -mx-6 px-6 border-t border-gray-200">
                <button type="button" @click="closeForm" class="px-4 py-1.5 border border-gray-300 rounded-lg text-gray-700 hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-gray-300 transition-colors">
                    Cancelar
                </button>
                <button type="submit"
                    :disabled="isSaveButtonDisabled"
                     class="px-4 py-1.5 bg-amber-500 text-white rounded-lg
                      hover:bg-amber-600 focus:outline-none focus:ring-2 focus:ring-amber-300 
                      transition-colors" 
                    :class="{ 'opacity-50 cursor-not-allowed': isSaveButtonDisabled }"
                    @click.prevent="saveData">
                    Guardar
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
    is_active: false,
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
    }
})
const emit = defineEmits(['closeForm', 'formResult']);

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

async function saveData (){
    const selectedGroupIds = selectedGroups.value.map(group => group.id);
    dataForm.value.groups = selectedGroupIds;
    let result = false;
    switch (props.mode){
        case 'create':
            result = await userService.createUser(dataForm.value);
            break;
        case 'update':
            //Pendiente de implementar
            break;
    }
    if (result){
        emit('formResult', { success: true, color:'green', message: 'Usuario guardado exitosamente.' });
    } else {
        emit('formResult', { success: false, color:'red', message: 'Error al guardar el usuario.' });
    }
    closeForm();
}

watch (() => dataForm.value.username, 
    (newValue) =>{
    if (!newValue) {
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
    const requiredFields = ['username', 'password', 'first_name', 'email'];
    for (const field of requiredFields) {
        if (!dataForm.value[field]) {
            return true; 
        }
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
    return selectedGroups.value.includes(group);
}

const removeGroup = (id) => {
    selectedGroups.value = selectedGroups.value.filter(group => group.id !== id);
}

const clearForm = () => {
    dataForm.value = {
        username: '',
        password: '',
        name: '',
        last_name: '',
        email: '',
        is_active: true
    }
    selectedGroups.value = []
    selectedGroup.value = null
}

const closeForm = () => {
    clearForm();
    emit('closeForm'); 
}
</script>
