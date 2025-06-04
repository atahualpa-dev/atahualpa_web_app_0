<template>
    <div class="w-full h-full mx-auto m-0 p-0 justify-center">
        <div class="fixed inset-0 bg-black opacity-50 z-20" @click="closeForm" v-if="formularioActivo">
        </div> <!--Overlay-->

        <div id="formulario-usuario"
            class="fixed inset-0 z-30 bg-black bg-opacity-50 flex items-center justify-center p-4"
            v-if="formularioActivo">
            <div 
                class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md
                    max-h-[90vh] overflow-y-auto">
                <div
                    class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
                    <h3 class="text-xl font-bold text-gray-800">Registro de Usuario</h3>
                    <button @click="closeForm" class="text-gray-500 hover:text-gray-700 focus:outline-none text-lg font-bold">
                        X
                    </button>
                </div>

                <form class="space-y-4 p-6">
                    <p class="text-xs text-gray-500 -mt-3 obligatorio">Campos requeridos</p>

                    <div class="space-y-4">
                        <div>
                            <label class="block text-sm font-medium text-gray-700 mb-1">
                                Username <span class="text-red-500">*</span>
                            </label>
                            <input type="text" v-model="dataForm.username" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none 
                        focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all">
                        </div>

                        <div>
                            <label class="block text-sm font-medium text-gray-700 mb-1">
                                Contraseña <span class="text-red-500">*</span>
                            </label>
                            <input type="password" v-model="dataForm.password" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none 
                        focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all">
                        </div>

                        <div>
                            <label class="block text-sm font-medium text-gray-700 mb-1">
                                Nombre <span class="text-red-500">*</span>
                            </label>
                            <input type="text" v-model="dataForm.name" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none 
                        focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all">
                        </div>

                        <div>
                            <label class="block text-sm font-medium text-gray-700 mb-1">
                                Apellido
                            </label>
                            <input type="text" v-model="dataForm.lastname" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none 
                        focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all">
                        </div>

                        <div>
                            <label class="block text-sm font-medium text-gray-700 mb-1">
                                Correo electrónico <span class="text-red-500">*</span>
                            </label>
                            <input type="email" v-model="dataForm.email" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none 
                        focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all">
                        </div>

                        <div class="flex gap-2 flex-wrap">
                            <label class="block text-sm font-medium text-gray-700 mb-1">Usuario activo: </label>
                            <input type="checkbox" v-model="dataForm.active" class="w-5 h-5 text-lg">
                        </div>

                        <div class="pt-4 border-t border-gray-100">
                            <h3 class="text-lg font-semibold text-gray-800 mb-3">Asignación de Roles</h3>

                            <div class="mb-4">
                                <label class="block text-sm font-medium text-gray-700 mb-2">
                                    Seleccione roles
                                </label>
                                <select v-model="selectedGroup" @change="addGroup" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none 
                            focus:ring-2 focus:ring-amber-400 focus:border-transparent transition-all">
                                    <option value="" disabled selected>Seleccione un rol...</option>
                                    <option v-for="group in groups" :key="group.id" :value="group">
                                        {{ group.name }}
                                    </option>
                                </select>
                            </div>

                            <div v-if="selectedGroups.length > 0"
                                class="bg-amber-50 border border-amber-100 rounded-xl p-4">
                                <h4 class="text-sm font-medium text-gray-700 mb-3">Roles asignados:</h4>
                                <ul class="flex flex-wrap gap-2">
                                    <li v-for="group in selectedGroups" :key="group.id" class="relative pl-3 pr-8 py-1.5 bg-white border border-amber-200 
                                rounded-full text-sm text-gray-700 shadow-sm">
                                        {{ group.name }}
                                        <button @click.stop.prevent="removeGroup(group.id)" class="absolute -top-2 -right-2 w-5 h-5 flex items-center justify-center 
                                    bg-red-500 text-white rounded-full hover:bg-red-600 transition-colors
                                    focus:outline-none focus:ring-2 focus:ring-red-300">
                                            x
                                        </button>
                                    </li>
                                </ul>
                            </div>
                        </div>
                    </div>

                    <div
                        class="flex justify-end gap-3 pt-4 sticky bottom-0 bg-white  -mx-6 px-6 border-t border-gray-200">
                        <button type="button" @click="closeForm" class="px-4 py-1.5 border border-gray-300 rounded-lg text-gray-700 hover:bg-gray-50 
                    focus:outline-none focus:ring-2 focus:ring-gray-300 transition-colors">
                            Cancelar
                        </button>
                        <button type="submit" class="px-4 py-1.5 bg-amber-500 text-white rounded-lg hover:bg-amber-600 
                    focus:outline-none focus:ring-2 focus:ring-amber-300 transition-colors">
                            Guardar
                        </button>
                    </div>
                </form>
            </div>
        </div>

        <div>
            <SideBarView />
        </div>

        <div id="content" class="md:fixed inset-0 md:ml-[35%] lg:ml-[20%] p-4">
            <section class="base-flex-col items-center md:mt-2 xl:mt-4 px-5 text-sm">
                <h2 class="base-h2 text-center capitalize p-1 md:p-2
                bg-blanco mx-auto w-4/5 lg:w-3/5 rounded-md border-4 border-b-azul-oscuro">Usuarios y accesos al
                    sistema</h2>
                <div class="w-full mt-5 flex flex-wrap justify-center gap-3 lg:gap-5">
                    <input class="md:w-2/5 base-input border-2 border-gray-400" maxlength="150" type="text"
                        placeholder="Buscar usuarios..." />
                    <button class="base-button hover:scale-100" @click="formularioActivo = true">Nuevo usuario</button>
                </div>

                <div id="listado-usuarios w-full h-full fixed overflow-y-auto"></div>
            </section>
        </div>
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import { useUserStore } from '../stores/userStore.js';
import { ref, onMounted, watch, computed } from 'vue';
import api from '../axios.js';
const userStore = useUserStore();
const formularioActivo = ref(false);
const groups = ref([]);
const dataForm = ref({
    username: '',
    password: '',
    name: '',
    last_name: '',
    email: '',
    is_active: true
});
const selectedGroup = ref(null);
const selectedGroups = ref([]);
const mode = ref('create'); //it could be create or update
onMounted(async () => { //Cargar todos los datos necesarios
    try {
        const response = await api.get('usuarios/groups')
        if (response.data) {
            groups.value = response.data
        }
    } catch (error) {
        console.error('Error al cargar los grupos:', error)
    }
})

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
    formularioActivo.value = false;
    clearForm()
}


</script>
