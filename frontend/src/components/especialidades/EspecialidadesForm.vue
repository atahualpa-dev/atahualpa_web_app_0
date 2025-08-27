<template>
  <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
      <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
        <h3 class="text-lg font-semibold">{{ especialidad && especialidad.id ? 'Editar Especialidad' : 'Nueva Especialidad' }}</h3>
        <button 
          @click="$emit('close')" 
          class="text-gray-500 text-2xl hover:text-gray-700"
          title="Cerrar"
        >&times;</button>
      </div>
      
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-6 py-2 text-center font-semibold">
        {{ mensaje }}
      </div>
      
      <form class="space-y-4 p-6" @submit.prevent="guardar" @keydown.enter.prevent>
        <div>
          <label class="block text-sm font-medium obligatorio">Nombre</label>
          <input 
            v-model="nombre" 
            required 
            class="base-input w-full" 
            :class="{'border-red-500': errorNombre}" 
            @blur="validarNombre" 
            maxlength="60" 
            aria-label="Nombre de la especialidad" 
          />
          <p v-if="errorNombre" class="text-xs text-red-600 mt-1">El nombre es obligatorio.</p>
        </div>
        
        <div class="flex items-center gap-2">
          <input type="checkbox" v-model="activo" id="activo" />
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
            :disabled="errorNombre || loading || !nombre.trim()" 
            class="base-button py-1 px-3 bg-blue-600 text-white flex items-center gap-2"
            :class="{'opacity-60 cursor-not-allowed': loading}"
          >
            <span v-if="loading" class="loader mr-2"></span>
            {{ especialidad && especialidad.id ? 'Guardar Cambios' : 'Guardar' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue';
import especialidadesService from '@/services/especialidades';

const props = defineProps({ especialidad: Object });
const emit = defineEmits(['close', 'saved', 'confirm-save']); // <-- agrega 'confirm-save'

const nombre = ref('');
const activo = ref(true);
const errorNombre = ref(false);
const errorApi = ref('');
const loading = ref(false);
const mensaje = ref('');
const exito = ref(true);

watch(() => props.especialidad, (e) => {
  if (e) {
    nombre.value = e.nombre || '';
    activo.value = e.activo !== undefined ? e.activo : true;
  } else {
    nombre.value = '';
    activo.value = true;
  }
  errorNombre.value = false;
  errorApi.value = '';
  mensaje.value = '';
  exito.value = true;
}, { immediate: true });

function validarNombre() {
  errorNombre.value = !nombre.value.trim();
}

// Cambia la función guardar para emitir confirm-save si es edición
const guardar = async () => {
  validarNombre();
  if (errorNombre.value) return;
  errorApi.value = '';
  if (props.especialidad && props.especialidad.id) {
    emit('confirm-save', { id: props.especialidad.id, nombre: nombre.value, activo: activo.value });
    return;
  }
  loading.value = true;
  try {
    const data = { nombre: nombre.value, activo: activo.value };
    const res = await especialidadesService.create(data);
    mensaje.value = 'Especialidad creada correctamente.';
    if (!res.success) throw new Error(res.message);
    exito.value = true;
    emit('saved');
    setTimeout(() => {
      mensaje.value = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.message || 'Ocurrió un error al guardar la especialidad.';
    mensaje.value = errorApi.value;
    exito.value = false;
    setTimeout(() => mensaje.value = '', 2500);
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