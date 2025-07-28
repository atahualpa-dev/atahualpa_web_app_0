<template>
  <!-- Modal de formulario para crear/editar relación laboral -->
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg w-full max-w-md p-8 relative"
         style="max-height: 90vh; display: flex; flex-direction: column;">
      <!-- Botón cerrar (esquina superior derecha) -->
      <button
        class="absolute top-4 right-4 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <!-- Título dinámico según modo -->
      <h2 class="text-xl font-bold mb-6">{{ form.id ? 'Editar' : 'Nueva' }} Relación Laboral</h2>
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje.text" :class="mensaje.exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="mb-4 px-4 py-2 rounded text-center font-semibold">
        {{ mensaje.text }}
      </div>
      <div style="overflow-y: auto; flex: 1;">
        <form @submit.prevent="guardar" class="space-y-4">
          <!-- Campo nombre con validación visual -->
          <div>
            <label class="block text-sm font-semibold mb-1">Nombre*</label>
            <input v-model="form.nombre" required class="input-form" :class="{'border-red-500': errorNombre}" @blur="validarNombre" maxlength="60" aria-label="Nombre de la relación laboral" />
            <p v-if="errorNombre" class="text-xs text-red-600 mt-1">El nombre es obligatorio.</p>
          </div>
          <!-- Checkbox de estado activo -->
          <div class="flex items-center gap-2 mt-2">
            <input
              type="checkbox"
              :checked="form.activo"
              id="activo"
              class="accent-blue-600"
              @change="confirmarActivo($event)"
              aria-label="Activo"
            />
            <label for="activo" class="text-sm">Activo</label>
          </div>
          <!-- Mensaje de error de la API -->
          <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>
          <!-- Botones de acción -->
          <div class="flex justify-end gap-2 mt-6">
            <button type="button" @click="$emit('close')" class="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition focus:outline focus:ring-2 focus:ring-red-400">Cancelar</button>
            <button type="submit" :disabled="errorNombre || loading || !form.nombre.trim()" class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition focus:outline focus:ring-2 focus:ring-blue-400 disabled:opacity-60 disabled:cursor-not-allowed flex items-center gap-2">
              <span v-if="loading" class="loader mr-2"></span>
              Guardar
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
// Importaciones de Vue y servicio de relaciones
import { reactive, watch, ref } from 'vue';
import relacionesService from '@/services/relaciones';

// Props y eventos del componente
const props = defineProps({ relacion: Object });
const emit = defineEmits(['close', 'saved']);

// Estado reactivo del formulario
const form = reactive({
  id: null,
  nombre: '',
  activo: true,
});
const errorNombre = ref(false); // Error de validación del nombre
const errorApi = ref(''); // Error de la API
const loading = ref(false); // Estado de carga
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
  loading.value = true;
  errorApi.value = '';
  try {
    if (form.id) {
      await relacionesService.update(form.id, form);
      mensaje.text = 'Relación laboral actualizada correctamente.';
    } else {
      await relacionesService.create(form);
      mensaje.text = 'Relación laboral creada correctamente.';
    }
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

// Confirma el cambio de estado activo/inactivo
function confirmarActivo(event) {
  // Si se va a desmarcar (inhabilitar)
  if (form.activo && !event.target.checked) {
    if (confirm('¿Está seguro de inhabilitar este registro?')) {
      form.activo = false;
    } else {
      // Si cancela, deja el checkbox marcado
      event.target.checked = true;
    }
  } else {
    form.activo = event.target.checked;
  }
}
</script>

<style scoped>
.input-form {
  @apply w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-200 transition;
}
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