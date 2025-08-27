<template>
  <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
    <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
      <h3 class="text-lg font-semibold">{{ form.id ? 'Editar Relación Laboral' : 'Nueva Relación Laboral' }}</h3>
      <button @click="$emit('close')" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
    </div>
    
    <!-- Mensaje de confirmación -->
    <div v-if="mensaje.text" :class="mensaje.exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-6 py-2 text-center font-semibold">
      {{ mensaje.text }}
    </div>
    
    <form class="space-y-4 p-6" @submit.prevent="guardar" @keydown.enter.prevent>
      <div>
        <label class="block text-sm font-medium obligatorio">Nombre</label>
        <input 
          v-model="form.nombre" 
          required 
          class="base-input w-full" 
          :class="{'border-red-500': errorNombre}" 
          @blur="validarNombre" 
          maxlength="60" 
          aria-label="Nombre de la relación laboral" 
        />
        <p v-if="errorNombre" class="text-xs text-red-600 mt-1">El nombre es obligatorio.</p>
      </div>
      
      <div class="flex items-center gap-2">
        <input type="checkbox" v-model="form.activo" id="activo" />
        <label for="activo" class="text-sm">Activo</label>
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
          :disabled="errorNombre || loading || !form.nombre.trim()" 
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
import relacionesService from '@/services/relaciones';

const props = defineProps({ relacion: Object });
const emit = defineEmits(['close', 'saved', 'confirm-save']);

// Estado reactivo del formulario
const form = reactive({
  id: null,
  nombre: '',
  activo: true,
});

const errorNombre = ref(false);
const errorApi = ref('');
const loading = ref(false);
const mensaje = reactive({ text: '', exito: true });

// Sincroniza el formulario con la relación recibida por props
watch(() => props.relacion, (nuevo) => {
  if (nuevo) Object.assign(form, nuevo);
  else {
    form.id = null;
    form.nombre = '';
    form.activo = true;
  }
  errorNombre.value = false;
  errorApi.value = '';
  mensaje.text = '';
}, { immediate: true });

// Valida que el nombre no esté vacío
function validarNombre() {
  errorNombre.value = !form.nombre.trim();
}

// Envía el formulario a la API (crear o editar)
const guardar = async () => {
  validarNombre();
  if (errorNombre.value) return;
  errorApi.value = '';
  if (form.id) {
    // Edición: pide confirmación al padre
    emit('confirm-save', { id: form.id, nombre: form.nombre, activo: form.activo });
    return;
  }
  loading.value = true;
  try {
    await relacionesService.create({ nombre: form.nombre, activo: form.activo });
    mensaje.text = 'Relación laboral creada correctamente.';
    mensaje.exito = true;
    emit('saved');
    setTimeout(() => {
      mensaje.text = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.message || 'Error al guardar. Intenta nuevamente.';
    mensaje.text = errorApi.value;
    mensaje.exito = false;
    setTimeout(() => mensaje.text = '', 2500);
  } finally {
    loading.value = false;
  }
};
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