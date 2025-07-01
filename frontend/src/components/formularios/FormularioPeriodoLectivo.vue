<template>
    <div class=" bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
            <h3 class="text-lg font-semibold">{{ props.mode === 'update' ? 'Editar Periodo Lectivo' : 'Crear Periodo Lectivo' }}</h3>
            <button @click="closeForm" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
        </div>
        <form class="space-y-4 p-6" @submit.prevent="showConfirmationView" @keydown.enter.prevent>
            <div>
                <label class="block text-sm font-medium obligatorio">Nombre</label>
                <input  class="base-input w-full" v-model="dataForm.name" maxlength="150" required />
            </div>
            <div>
                <label class="block text-sm font-medium obligatorio">Fecha de inicio</label>
                <input  class="base-input w-full" v-model="dataForm.inicio" type="date" required />
            </div>
            <div>
                <label class="block text-sm font-medium obligatorio">Fecha de inicio</label>
                <input  class="base-input w-full" v-model="dataForm.finalizacion" type="date" required />
            </div>
            <div class="flex justify-end gap-2 pt-4">
                <button type="button" class="base-button py-1 px-3 bg-red-500 text-white hover:bg-red-600"  @click="closeForm">Cancelar</button>
                <button type="submit" class="base-button py-1 px-3 bg-blue-600 text-white" :disabled="isSaveButtonDisabled">
                    {{ props.mode === 'update' ? 'Guardar Cambios' : 'Iniciar Periodo' }}
                </button>
            </div>
        </form>

        <div v-if="visibleConfirmationView"  class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <VentanaConfirmacion 
            :message="confirmationMessage" 
            @response="handleConfirmationResponse">
            </VentanaConfirmacion>
        </div>
        <div v-if="visibleConfirmPassword" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <VerificadorContrasena>

            </VerificadorContrasena>
        </div>
    </div>
    
</template>
<script setup>
import {ref, computed} from 'vue'
import periodoLectivoService from '../../services/periodoLectivoService';
import VentanaConfirmacion from '../VentanaConfirmacion.vue';
import VerificadorContrasena from '../VerificadorContrasena.vue';
const visibleConfirmationView = ref(false);
const visibleConfirmPassword = ref(false);

const confirmationMessage = ref('');

const props = defineProps({
    mode:{
        type: String,
        default: 'create',
        required: true
    },
    visibleForm: Boolean
});

const emit = defineEmits(['closeForm']);
const closeForm = () =>{
    clearForm();
    emit('closeForm');
}

const dataForm = ref({
    nombre: '',
    inicio: '',
    finalizacion: '',
    eliminado: false,
    en_curso: true
});

const clearForm = () => {
    dataForm.value = {
        name: '',
        inicio: '',
        finalizacion: '',
        eliminado: false,
        en_curso: true
    };
    confirmationMessage.value = '';
    props.mode = 'create';
}

const isSaveButtonDisabled = computed(() =>{
    return !dataForm.value.name || !dataForm.value.inicio || !dataForm.value.finalizacion
});

const showConfirmationView = () =>{
    switch (props.mode){
        case 'create':
            confirmationMessage.value = '¿Desea crear e iniciar el periodo lectivo?';
            break;
        case 'update':
            confirmationMessage.value = '¿Desea guardar los cambios?';
            break;
    }
    visibleConfirmationView.value = true;
}

const handleConfirmationResponse = (response) => {
    visibleConfirmationView.value = false;
    if (!response) return;
    openConfirmPasswordDialog();
}

const openConfirmPasswordDialog = () => {
    visibleConfirmPassword.value = true
}

</script>
<style scoped>

</style>