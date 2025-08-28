<template>
  <div class="fixed inset-0 bg-gray-900 bg-opacity-50 flex items-center justify-center z-50">
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
      <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
        <h3 class="text-lg font-semibold">{{ form.id ? 'Editar Representante' : 'Nuevo Representante' }}</h3>
        <button @click="$emit('close')" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
      </div>
      
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje.text" :class="mensaje.exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-6 py-2 text-center font-semibold">
        {{ mensaje.text }}
      </div>
      
      <form class="space-y-4 p-6" @submit.prevent="onSubmit" @keydown.enter.prevent>
        <div class="grid grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium obligatorio">Cédula</label>
            <input 
              v-model="form.cedula" 
              required 
              class="base-input w-full" 
              :class="{'border-red-500': errorCedula}" 
              @blur="validarCedula" 
              maxlength="20" 
            />
            <p v-if="errorCedula" class="text-xs text-red-600 mt-1">La cédula es obligatoria.</p>
          </div>
          
          <div>
            <label class="block text-sm font-medium obligatorio">Primer Nombre</label>
            <input 
              v-model="form.primer_nombre" 
              required 
              class="base-input w-full" 
              :class="{'border-red-500': errorPrimerNombre}" 
              @blur="validarPrimerNombre" 
              maxlength="60" 
            />
            <p v-if="errorPrimerNombre" class="text-xs text-red-600 mt-1">El primer nombre es obligatorio.</p>
          </div>
          
          <div>
            <label class="block text-sm font-medium">Segundo Nombre</label>
            <input 
              v-model="form.segundo_nombre" 
              class="base-input w-full" 
              maxlength="60" 
            />
          </div>
          
          <div>
            <label class="block text-sm font-medium obligatorio">Apellido Paterno</label>
            <input 
              v-model="form.apellido_paterno" 
              required 
              class="base-input w-full" 
              :class="{'border-red-500': errorApellidoPaterno}" 
              @blur="validarApellidoPaterno" 
              maxlength="60" 
            />
            <p v-if="errorApellidoPaterno" class="text-xs text-red-600 mt-1">El apellido paterno es obligatorio.</p>
          </div>
          
          <div>
            <label class="block text-sm font-medium">Apellido Materno</label>
            <input 
              v-model="form.apellido_materno" 
              class="base-input w-full" 
              maxlength="60" 
            />
          </div>
          
          <div>
            <label class="block text-sm font-medium obligatorio">Dirección</label>
            <input 
              v-model="form.direccion" 
              required
              class="base-input w-full" 
            />
          </div>
          
          <div>
            <label class="block text-sm font-medium obligatorio">Correo Electrónico</label>
            <input 
              v-model="form.correo_electronico" 
              type="email" 
              required
              class="base-input w-full" 
            />
          </div>
          
          <div>
            <label class="block text-sm font-medium">Teléfono</label>
            <input 
              v-model="form.telefono" 
              class="base-input w-full" 
              maxlength="20" 
            />
          </div>
        </div>

        <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>

        <div class="flex justify-end gap-2 pt-4">
          <button 
            type="button" 
            class="base-button py-1 px-3 bg-red-500 text-white hover:bg-red-600" 
            @click="$emit('close')"
          >
            Cancelar
          </button>
          <button 
            type="submit"
            :disabled="errorCedula || errorPrimerNombre || errorApellidoPaterno || loading ||
              (!form.id && (!form.cedula.trim() || !form.primer_nombre.trim() || !form.apellido_paterno.trim()))"
            class="base-button py-1 px-3 bg-blue-600 text-white flex items-center gap-2"
            :class="{'opacity-60 cursor-not-allowed': loading}"
          >
            <span v-if="loading" class="loader mr-2"></span>
            {{ form.id ? 'Guardar Cambios' : 'Guardar' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive, watch, ref } from 'vue';
import representantesService from '@/services/representantes';
import VentanaConfirmacion from '../VentanaConfirmacion.vue';


const props = defineProps({ representante: Object });
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  id: null,
  cedula: '',
  primer_nombre: '',
  segundo_nombre: '',
  apellido_paterno: '',
  apellido_materno: '',
  direccion: '',
  correo_electronico: '',
  telefono: '',
  activo: true,
});

const errorCedula = ref(false);
const errorPrimerNombre = ref(false);
const errorApellidoPaterno = ref(false);
const errorApi = ref('');
const loading = ref(false);
const mensaje = reactive({ text: '', exito: true });

watch(() => props.representante, (nuevo) => {
  if (nuevo) {
    Object.assign(form, nuevo);
  } else {
    form.id = null;
    form.cedula = '';
    form.primer_nombre = '';
    form.segundo_nombre = '';
    form.apellido_paterno = '';
    form.apellido_materno = '';
    form.direccion = '';
    form.correo_electronico = '';
    form.telefono = '';
    form.activo = true;
  }
  errorCedula.value = false;
  errorPrimerNombre.value = false;
  errorApellidoPaterno.value = false;
  errorApi.value = '';
  mensaje.text = '';
}, { immediate: true });

function validarCedula() {
  errorCedula.value = !form.cedula.trim();
}

function validarPrimerNombre() {
  errorPrimerNombre.value = !form.primer_nombre.trim();
}

function validarApellidoPaterno() {
  errorApellidoPaterno.value = !form.apellido_paterno.trim();
}

const guardar = async () => {
  validarCedula();
  validarPrimerNombre();
  validarApellidoPaterno();

  if (errorCedula.value || errorPrimerNombre.value || errorApellidoPaterno.value) return;

  loading.value = true;
  errorApi.value = '';
  mensaje.text = '';
  mensaje.exito = true;
  try {
    if (form.id) {
      await representantesService.update(form.id, { ...form });
      mensaje.text = 'Representante actualizado correctamente.';
    } else {
      await representantesService.create({ ...form });
      mensaje.text = 'Representante creado correctamente.';
    }
    mensaje.exito = true;
    emit('saved', { success: true, message: mensaje.text });
    setTimeout(() => {
      mensaje.text = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.message || 'Ocurrió un error al guardar el representante.';
    mensaje.text = errorApi.value;
    mensaje.exito = false;
    emit('saved', { success: false, message: mensaje.text });
    setTimeout(() => mensaje.text = '', 2500);
  } finally {
    loading.value = false;
  }
};
function onSubmit() {
  validarCedula();
  validarPrimerNombre();
  validarApellidoPaterno();

  if (errorCedula.value || errorPrimerNombre.value || errorApellidoPaterno.value) return;

  if (form.id) {
    // Edición: pide confirmación al padre
    emit('confirm-save', { ...form });
  } else {
    // Nuevo: guarda directo
    guardar();
  }
}
</script>

<style scoped>
.loader {
  border: 2px solid #f3f3f3;
  border-top: 2px solid #3498db;
  border-radius: 50%;
  width: 16px;
  height: 16px;
  animation: spin 1s linear infinite;
  display: inline-block;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>