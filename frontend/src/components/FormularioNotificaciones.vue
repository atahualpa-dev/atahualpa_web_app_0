<template>
    <div class="bg-white rounded-xl shadow-xl w-full max-w-3xl max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
            <h3 class="text-lg font-semibold text-gray-800 flex items-center gap-2">
                Formulario de Notificación
            </h3>
            <button @click="closeForm" class="text-gray-500 hover:text-gray-700 transition-colors">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                </svg>
            </button>
        </div>
        <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-6 py-2 text-center font-semibold">
            {{ mensaje }}
        </div>
        <form class="space-y-4 p-6" @submit.prevent="handleSubmit" @keydown.enter.prevent>
            <section class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div class="flex flex-col gap-4">
                    <div class="flex flex-col gap-1">
                        <label class="text-sm font-medium text-gray-700 flex items-center gap-1 obligatorio">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                            </svg>
                            Tipo de notificación
                        </label>
                        <div class="relative">
                            <select class="base-input py-2 pl-9 pr-3 w-full " v-model="notificationForm.tipo" required :disabled="props.notificacionData.id">
                                <option value="INTERNO" selected>Interno</option>
                                <option value="EXTERNO">Externo</option>
                            </select>
                            <div class="absolute inset-y-0 left-0 pl-3 flex items-center">
                                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
                                </svg>
                            </div>
                        </div>
                    </div>

                    <div class="flex flex-col gap-1">
                        <label class="text-sm font-medium text-gray-700 flex items-center gap-1">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                            </svg>
                            Remitente
                        </label>
                        <div class="inline-flex items-center gap-2 bg-blue-50 px-3 py-2 rounded-lg border border-blue-100">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5.121 17.804A13.937 13.937 0 0112 16c2.5 0 4.847.655 6.879 1.804M15 10a3 3 0 11-6 0 3 3 0 016 0zm6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                            </svg>
                            <input class="font-medium text-gray-800 text-sm bg-blue-50 disabled:cursor-not-allowed outline-none" readonly  v-model="remitente" />
                        </div>
                    </div>

                    <div class="flex flex-col gap-1">
                        <label class="text-sm font-medium text-gray-700 flex items-center gap-1 obligatorio">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
                            </svg>
                            Destinatarios
                        </label>
                        <div class="flex flex-col gap-2">
                            <div class="relative flex-grow">
                                <input type="text" 
                                class="relative base-input py-2 pl-9 pr-3 w-full rounded-lg" 
                                readonly
                                placeholder="Buscar usuarios..."
                                @click="visibleUsuarioSearch = true"
                                :value="(selectedDestinatario && notificationForm.tipo === 'INTERNO' ? selectedDestinatario.username : '') || 
                                (selectedDestinatario && notificationForm.tipo === 'EXTERNO' ? selectedDestinatario : '')"/>
                                <div class="absolute inset-y-0 left-0 pl-3 flex items-center">
                                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                                    </svg>
                                </div>
                                <div class="absolute inset-0 z-10" v-if="visibleUsuarioSearch && notificationForm.tipo === 'INTERNO' && !props.notificacionData.id">
                                    <BusquedaUsuarios @selected-user="setSelectedDestinatario" />
                                </div>
                                <div class="absolute inset-0 z-10" v-if="visibleUsuarioSearch && notificationForm.tipo === 'EXTERNO' && !props.notificacionData.id">
                                    <BusquedaEmails @selectedEmail="setSelectedDestinatario" />
                                </div>
                            </div>
                            <button class="flex items-center gap-1 self-start text-white bg-blue-600 py-1 px-3 rounded-lg text-xs font-medium hover:bg-blue-700 transition-colors"
                            v-if="!props.notificacionData.id"
                            @click.prevent="addSelectedDestinatario">
                                <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                                </svg>
                                Agregar
                            </button>
                        </div>
                        <div class="mt-2 flex flex-wrap gap-2">
                            <span class="inline-flex items-center gap-1 bg-gray-100 px-2 py-1 rounded-full text-xs font-medium"
                            v-for="(user, index) in selectedDestinatariosInternos" :key="index" v-if="notificationForm.tipo === 'INTERNO'">                            
                                <span>{{ user.username }}</span>
                                <button class="text-gray-500 hover:text-red-500" @click.prevent="removeDestinatarioInterno(user.email)" v-if="!props.notificacionData.id">
                                    <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                                    </svg>
                                </button>
                            </span>

                            <span class="inline-flex items-center gap-1 bg-gray-100 px-2 py-1 rounded-full text-xs font-medium"
                            v-for="(email, index) in selectedDestinatariosExternos" :key="index" v-if="notificationForm.tipo === 'EXTERNO'">                            
                                <span>{{ email }}</span>
                                <button class="text-gray-500 hover:text-red-500" @click.prevent="removeDestinatarioExterno(email)" v-if="!props.notificacionData.id">
                                    <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                                    </svg>
                                </button>
                            </span>
                        </div>
                    </div>
                </div>

                <div class="flex flex-col gap-4">
                    <div class="flex flex-col gap-1">
                        <label class="text-sm font-medium text-gray-700 flex items-center gap-1 obligatorio">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                            </svg>
                            Asunto
                        </label>
                        <div class="relative">
                            <input type="text" class="base-input py-2 pl-9 pr-3 w-full rounded-lg" placeholder="Ingrese el asunto" required v-model="notificationForm.asunto" :readonly="props.notificacionData.id"/>
                            <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                                </svg>
                            </div>
                        </div>
                    </div>

                    <div class="flex flex-col gap-1">
                        <label class="text-sm font-medium text-gray-700 flex items-center gap-1 obligatorio">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
                            </svg>
                            Mensaje
                        </label>
                        <div class="relative">
                            <textarea class="base-input py-2 pl-9 pr-3 w-full h-32 rounded-lg" placeholder="Escriba su mensaje aquí..." required maxlength="600" v-model="notificationForm.mensaje" :readonly="props.notificacionData.id"></textarea>
                            <div class="absolute top-2 left-0 pl-3">
                                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z" />
                                </svg>
                            </div>
                        </div>
                        <div class="text-right text-xs text-gray-500">{{notificationForm.mensaje.length}}/600 caracteres</div>
                    </div>

                    <div class="flex flex-col gap-1" v-if="!props.notificacionData.id">
                        <label class="text-sm font-medium text-gray-700 flex items-center gap-1">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13" />
                            </svg>
                            Adjuntar archivo
                        </label>
                        <div class="relative">
                            <input type="file" class="base-input py-2 pl-9 pr-3 w-full rounded-lg file:mr-4 file:py-1 file:px-2 file:border-0 file:text-sm file:font-semibold file:bg-blue-100 file:text-blue-700 file:rounded-lg hover:file:bg-blue-50 hover:cursor-pointer" @change="notificationForm.archivo = $event.target.files[0]" />
                            <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
                                </svg>
                            </div>
                        </div>
                    </div>
                    
                    <!--descargar archivo -->
                    <div class="flex flex-col gap-1"
                    v-if="props.notificacionData.archivo_url">
                        <label class="text-sm font-medium text-gray-700 flex items-center gap-1">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13" />
                            </svg>
                            Descargar archivo adjunto
                        </label>
                        <div class="relative">
                            <p class="text-sm font-medium mt-1 text-gray-700 hover:text-gray-800 rounded-xl bg-gray-200 py-1 px-1.5 text-center hover:underline hover:cursor-pointer"
                            id="download-link"
                            @click="descargarArchivo">
                                {{ props.notificacionData.archivo_url }}
                            </p>
                        </div>
                    </div>
                </div>
            </section>

            <!-- Botones de acción -->
            <div class="flex justify-end gap-3 pt-4 border-t border-gray-200"  v-if="!props.notificacionData.id">
                <button type="button" @click="closeForm" class="flex items-center gap-1 px-4 py-2 border border-gray-300 bg-red-500 rounded-lg text-sm font-medium text-white hover:bg-red-600 transition-colors">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                    </svg>
                    Cancelar
                </button>
                <button type="submit" class="flex items-center gap-1 px-4 py-2 bg-blue-600 rounded-lg text-sm font-medium text-white hover:bg-blue-700 transition-colors"
                :disabled="isSaveButtonDisabled"
                :class="{'bg-gray-400 hover:bg-gray-500 cursor-not-allowed': isSaveButtonDisabled}">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
                    </svg>
                    Enviar Notificación
                </button>
            </div>
        </form> 
    </div>
</template>

<script setup>
import {ref, computed, watch, onMounted} from 'vue';
import BusquedaUsuarios from './usuarios/BusquedaUsuarios.vue';
import BusquedaEmails from './BusquedaEmails.vue';
import { usePeriodoLectivoStore } from '../stores/periodoLectivoStore';
import notificacionesService from '../services/notificacionesService';

const emit = defineEmits(['close']);
const props = defineProps({
    notificacionData:{type:Object, required:false, default:null},
});
const selectedDestinatariosInternos = ref([]);
const selectedDestinatariosExternos = ref([]);
const selectedDestinatario = ref(null);
const visibleUsuarioSearch = ref(false);
const periodoStore = usePeriodoLectivoStore();
const mensaje = ref('');
const exito = ref(false);
const remitente = ref('Tú');

const notificationForm = ref({
    id: null,
    tipo: 'INTERNO',
    destinatarios_internos: [],
    destinatarios_externos: [],
    asunto: '',
    mensaje: '',
    archivo: null,
    archivo_url: '',
    periodo_lectivo: null
});

const isSaveButtonDisabled = computed(() => {
    return !notificationForm.value.asunto || 
    !notificationForm.value.mensaje ||
    !notificationForm.value.tipo ||
    (notificationForm.value.tipo === 'EXTERNO' && notificationForm.value.destinatarios_externos.length === 0) ||
    (notificationForm.value.tipo === 'INTERNO' && notificationForm.value.destinatarios_internos.length === 0) ||
    (notificationForm.value.archivo && notificationForm.value.archivo.size > 10 * 1024 * 1024); // 10MB máximo
});

watch(selectedDestinatariosInternos, (newValue) => {
    notificationForm.value.destinatarios_internos = newValue.map(user => user.id);
}, { deep: true });

watch(selectedDestinatariosExternos, (newValue) => {
    notificationForm.value.destinatarios_externos = newValue;
}, { deep: true });

const setSelectedDestinatario = (item) =>{
    visibleUsuarioSearch.value = false;
    if (!item){
        selectedDestinatario.value = null;
        return;
    }
    selectedDestinatario.value = item;
    console.log('Selected User:', selectedDestinatario.value);
}

const addSelectedDestinatario = () =>{
    const value = selectedDestinatario.value;
    if(value){
        switch(notificationForm.value.tipo){
            case 'INTERNO':
                if (!destinatarioAdded(value)) {
                    selectedDestinatariosInternos.value.push(value);
                }
                break;
            case 'EXTERNO':
                if (!destinatarioAdded(value)) {
                    selectedDestinatariosExternos.value.push(value);
                }
                break;
        }
    }
}

const destinatarioAdded = (destinatario) =>{
    switch (notificationForm.value.tipo) {
        case 'INTERNO':
            return selectedDestinatariosInternos.value.some(d => d.email === destinatario.email); //objeto completo de usuario
        case 'EXTERNO':
            return selectedDestinatariosExternos.value.includes(destinatario); //email directo
    }
}

const removeDestinatarioInterno = (email) => {
    selectedDestinatariosInternos.value = selectedDestinatariosInternos.value.filter(d => d.email !== email);
};
const removeDestinatarioExterno = (email) => {
    selectedDestinatariosExternos.value = selectedDestinatariosExternos.value.filter(d => d !== email);
};
watch( () => notificationForm.value.tipo, (newTipo) => { //limpiar al cambiar tipo de notificación
    selectedDestinatario.value = null;
    if (props.notificacionData.id) return //no borrar en vista previa
    selectedDestinatariosInternos.value = [];
    selectedDestinatariosExternos.value = [];
    notificationForm.value.destinatarios_internos = [];
    notificationForm.value.destinatarios_externos = [];
});

onMounted(async () =>{
    if(props.notificacionData && props.notificacionData.id){
        console.log('Cargando datos de notificación:', props.notificacionData);
        notificationForm.value.id = props.notificacionData.id;
        notificationForm.value.tipo = props.notificacionData.tipo.toUpperCase();
        notificationForm.value.asunto = props.notificacionData.asunto;
        notificationForm.value.mensaje = props.notificacionData.mensaje;
        remitente.value = props.notificacionData.remitente_detalle.username || 'Tú';
        switch(notificationForm.value.tipo){
            case 'INTERNO':
                props.notificacionData.detalle_destinatarios_internos.forEach(destinatario => {
                    selectedDestinatariosInternos.value.push(destinatario);
                });
                break;
            case 'EXTERNO':
                props.notificacionData.detalle_destinatarios_externos.forEach(destinatario => {
                    selectedDestinatariosExternos.value.push(destinatario.correo);
                });
                break;
        }
    }   
    
    await periodoStore.setCurrentPeriodo()
    notificationForm.value.periodo_lectivo = periodoStore.currentPeriodo.id;
    
})

const handleSubmit = async () =>{
    console.log(notificationForm.value);
    const result = await notificacionesService.createNotificacion(notificationForm.value);
    if (result) {
        exito.value = true;
        mensaje.value = 'Notificación enviada correctamente.';
    } else {
        exito.value = false;
        mensaje.value = 'Error al enviar la notificación.';
    }
    setTimeout(() => {
        mensaje.value = '';
        exito.value = false;
        emit('close');
    }, 1500);
}

const descargarArchivo = async () => {
    const result = await notificacionesService.getArchivo(props.notificacionData.archivo_url);
    if (result) {
        mensaje.value = 'Archivo descargado correctamente';
        exito.value = true
    }else{
        mensaje.value = 'Error al descargar el archivo';
        exito.value = false
    }
    setTimeout(() => {
        mensaje.value = '';
    }, 3000);
    
};

const clearForm = () => {
    notificationForm.value = {
        id: null,
        tipo: 'INTERNO',
        destinatarios_internos: [],
        destinatarios_externos: [],
        asunto: '',
        mensaje: '',
        archivo: null,
        archivo_url: '',
        periodo_lectivo: null
    };
    selectedDestinatariosInternos.value = [];
    selectedDestinatariosExternos.value = [];
    selectedDestinatario.value = null;
};
const closeForm = () => {
    clearForm();
    emit('close');
};

</script>

<style scoped>
</style>