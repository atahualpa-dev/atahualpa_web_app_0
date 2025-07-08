<template>
    <div class=" bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
            <h3 class="text-lg font-semibold">{{ props.mode === 'update' ? 'Editar Periodo Lectivo' : 'Crear Periodo Lectivo' }}</h3>
            <button @click="closeForm" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
        </div>
        <form class="space-y-4 p-6" @submit.prevent="showConfirmationView" @keydown.enter.prevent>
            <div>
                <label class="block text-sm font-medium obligatorio">Nombre</label>
                <input  class="base-input w-full" v-model="dataForm.nombre" maxlength="60" required />
                <span v-if="nombreExists" class="text-red-500 text-xs" >Este nombre ya existe</span>
            </div>
            <div>
                <label class="block text-sm font-medium obligatorio">Fecha de inicio</label>
                <input  class="base-input w-full" v-model="dataForm.inicio" type="date" required />
            </div>
            <div>
                <label class="block text-sm font-medium obligatorio">Fecha de finalización</label>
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
            <VerificadorContrasena
            @authenticationResult="handleConfirmPasswordResponse">
            </VerificadorContrasena>
        </div>
        <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
            <Notificacion
            :message="notificationMessage"
            :type="notificationType"
            @close-notification="visibleNotification = false">
            </Notificacion>
        </div>
    </div>
    
</template>
<script setup>
import {ref, watch, computed, onMounted} from 'vue'
import periodoLectivoService from '../../services/periodoLectivoService';
import VentanaConfirmacion from '../VentanaConfirmacion.vue';
import VerificadorContrasena from '../VerificadorContrasena.vue';
import Notificacion from '../Notificacion.vue';
const visibleConfirmationView = ref(false);
const visibleConfirmPassword = ref(false);
const nombreExists = ref(false);
const visibleNotification = ref (false);
const notificationMessage = ref('');
const notificationType = ref('');

const confirmationMessage = ref('');

const props = defineProps({
    mode:{
        type: String,
        default: 'create',
        required: true
    },
    visibleForm: Boolean,
    periodoLectivoData: {
        type:Object,
        default: null,
        required:false
    }
});

const emit = defineEmits(['success', 'shouldReload']);
const closeForm = (shouldReload, success) =>{
    clearForm();
    emit('success', success);
    if (shouldReload === true){
        emit('shouldReload', shouldReload);
    }
}

const dataForm = ref({
    nombre: '',
    inicio: '',
    finalizacion: '',
    eliminado: false,
    en_curso: false
});

onMounted( () =>{
    if(props.periodoLectivoData && props.mode === 'update') {
        dataForm.value.nombre = props.periodoLectivoData.nombre;
        dataForm.value.inicio = props.periodoLectivoData.inicio;
        dataForm.value.finalizacion = props.periodoLectivoData.finalizacion;
        dataForm.value.eliminado = props.periodoLectivoData.eliminado;
        dataForm.value.en_curso = props.periodoLectivoData.en_curso;
    }
})

const clearForm = () => {
    dataForm.value = {
        nombre: '',
        inicio: '',
        finalizacion: '',
        eliminado: false,
        en_curso: true
    };
    confirmationMessage.value = '';
}

watch(() => dataForm.value.nombre,
    (newValue) =>{
        if(!newValue.trim()){
            nombreExists.value = false;
            return
        }
        setTimeout(async () => {
            const result = await periodoLectivoService.existsPeriodoLectivo(newValue, props.periodoLectivoData?.id);
            nombreExists.value = result;
        },900)
    }
);

const isSaveButtonDisabled = computed(() =>{
    if (nombreExists.value) return true;
    return !dataForm.value.nombre || !dataForm.value.inicio || !dataForm.value.finalizacion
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
    if (response === false) return;
    openConfirmPasswordDialog();
}

const openConfirmPasswordDialog = () => {
    visibleConfirmPassword.value = true
}

const handleConfirmPasswordResponse = (response) => {
    visibleConfirmPassword.value = false;
    if (response === false) {
        visibleNotification.value = true;
        notificationMessage.value = 'Error de contraseña';
        notificationType.value = 'error';
        return;
    };
    saveData();
}

const saveData = async () =>{
    let result = false;
    switch (props.mode){
        case 'create':
            result = await periodoLectivoService.createPeriodoLectivo(dataForm.value);
            break;
        case 'update':
            result = await periodoLectivoService.updatePeriodoLectivo(props.periodoLectivoData.id, dataForm.value);
            break;
    }
    const shouldReload = result === true ? true : false;
    closeForm(shouldReload, result);
}

</script>
<style scoped>

</style>