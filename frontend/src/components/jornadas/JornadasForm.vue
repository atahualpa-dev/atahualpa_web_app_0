<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg w-full max-w-lg p-8 relative"
      style="max-height: 90vh; display: flex; flex-direction: column;">
      <button class="absolute top-4 right-4 text-gray-400 hover:text-gray-600 text-xl" @click="$emit('close')"
        title="Cerrar">×</button>
      <h2 class="text-xl font-bold mb-6">{{ props.jornada && props.jornada.id ? 'Editar' : 'Nueva' }} Jornada</h2>
      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'"
          class="mb-2 px-4 py-2 rounded text-center font-semibold">
          {{ mensaje }}
        </div>
        <div>
          <label class="block font-semibold">Nombre*</label>
          <input v-model="nombre" required maxlength="60" class="w-full border rounded px-2 py-1"
            :class="{ 'border-red-500': errorNombre }" @blur="validarNombre" />
          <p v-if="errorNombre" class="text-xs text-red-600 mt-1">El nombre es obligatorio.</p>
        </div>
        <div>
          <label class="block font-semibold">Hora de inicio*</label>
          <input v-model="hora_inicio" type="time" required class="w-full border rounded px-2 py-1"
            :class="{ 'border-red-500': errorHoraInicio }" @blur="validarHoraInicio" />
          <p v-if="errorHoraInicio" class="text-xs text-red-600 mt-1">La hora de inicio es obligatoria.</p>
        </div>
        <div>
          <label class="block font-semibold">Hora de finalización*</label>
          <input v-model="hora_finalizacion" type="time" required class="w-full border rounded px-2 py-1"
            :class="{ 'border-red-500': errorHoraFinalizacion }" @blur="validarHoraFinalizacion" />
          <p v-if="errorHoraFinalizacion" class="text-xs text-red-600 mt-1">La hora de finalización es obligatoria.</p>
        </div>
        <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>
        <div class="flex gap-2 justify-end mt-6">
          <button type="button" @click="$emit('close')"
            class="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition">Cancelar</button>
          <button type="submit"
            :disabled="errorNombre || errorHoraInicio || errorHoraFinalizacion || loading || (!nombre.trim() || !hora_inicio.trim() || !hora_finalizacion.trim())"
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
import jornadaService from '@/services/jornadaService';

const props = defineProps({
  jornada: {
    type: Object,
    default: null
  }
});
const emit = defineEmits(['saved', 'close']);

const nombre = ref('');
const hora_inicio = ref('');
const hora_finalizacion = ref('');
const activo = ref(true);
const errorNombre = ref(false);
const errorHoraInicio = ref(false);
const errorHoraFinalizacion = ref(false);
const errorApi = ref('');
const loading = ref(false);
const mensaje = ref('');
const exito = ref(true);

watch(() => props.jornada, (j) => {
  if (j) {
    nombre.value = j.nombre || '';
    hora_inicio.value = j.hora_inicio || '';
    hora_finalizacion.value = j.hora_finalizacion || '';
    activo.value = j.activo !== undefined ? j.activo : true;
  } else {
    nombre.value = '';
    hora_inicio.value = '';
    hora_finalizacion.value = '';
    activo.value = true;
  }
  errorNombre.value = false;
  errorHoraInicio.value = false;
  errorHoraFinalizacion.value = false;
  errorApi.value = '';
  mensaje.value = '';
  exito.value = true;
}, { immediate: true });

function validarNombre() {
  errorNombre.value = !nombre.value.trim();
}
function validarHoraInicio() {
  errorHoraInicio.value = !hora_inicio.value.trim();
}
function validarHoraFinalizacion() {
  errorHoraFinalizacion.value = !hora_finalizacion.value.trim();
}

const handleSubmit = async () => {
  validarNombre();
  validarHoraInicio();
  validarHoraFinalizacion();
  if (errorNombre.value || errorHoraInicio.value || errorHoraFinalizacion.value) return;
  loading.value = true;
  errorApi.value = '';
  try {
    const data = {
      nombre: nombre.value,
      hora_inicio: hora_inicio.value,
      hora_finalizacion: hora_finalizacion.value,
      activo: activo.value
    };
    if (props.jornada && props.jornada.id) {
      await jornadaService.updateJornada(props.jornada.id, data);
      mensaje.value = 'Jornada actualizada correctamente.';
    } else {
      await jornadaService.createJornada(data);
      mensaje.value = 'Jornada creada correctamente.';
    }
    exito.value = true;
    emit('saved');
    setTimeout(() => {
      mensaje.value = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.message || 'Ocurrió un error al guardar la jornada.';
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
  0% {
    transform: rotate(0deg);
  }

  100% {
    transform: rotate(360deg);
  }
}
</style>
