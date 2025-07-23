<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg w-full max-w-lg p-8 relative"
         style="max-height: 90vh; display: flex; flex-direction: column;">
      <button
        class="absolute top-4 right-4 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <h2 class="text-xl font-bold mb-6">{{ especialidad && especialidad.id ? 'Editar' : 'Nueva' }} Especialidad</h2>
      <form @submit.prevent="guardar" class="space-y-4">
        <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="mb-2 px-4 py-2 rounded text-center font-semibold">
          {{ mensaje }}
        </div>
        <div>
          <label class="block font-semibold">Nombre*</label>
          <input v-model="nombre" required maxlength="60" class="w-full border rounded px-2 py-1" :class="{'border-red-500': errorNombre}" @blur="validarNombre" />
          <p v-if="errorNombre" class="text-xs text-red-600 mt-1">El nombre es obligatorio.</p>
        </div>
        <div class="flex items-center gap-2 mt-2">
          <input type="checkbox" v-model="activo" class="accent-blue-600" id="activo" />
          <label for="activo" class="text-sm">Activo</label>
        </div>
        <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>
        <div class="flex gap-2 justify-end mt-6">
          <button type="button" @click="$emit('close')" class="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition">Cancelar</button>
          <button type="submit"
            :disabled="errorNombre || loading || (!nombre.trim())"
            class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition focus:outline focus:ring-2 focus:ring-blue-400 disabled:opacity-60 disabled:cursor-not-allowed flex items-center gap-2">
            <span v-if="loading" class="loader mr-2"></span>
            Guardar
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
const emit = defineEmits(['close', 'saved']);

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

const guardar = async () => {
  validarNombre();
  if (errorNombre.value) return;
  loading.value = true;
  errorApi.value = '';
  try {
    const data = { nombre: nombre.value, activo: activo.value };
    let res;
    if (props.especialidad && props.especialidad.id) {
      res = await especialidadesService.update(props.especialidad.id, data);
      mensaje.value = 'Especialidad actualizada correctamente.';
    } else {
      res = await especialidadesService.create(data);
      mensaje.value = 'Especialidad creada correctamente.';
    }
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
