<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg w-full max-w-lg p-8 relative"
         style="max-height: 90vh; display: flex; flex-direction: column;">
      <button
        class="absolute top-4 right-4 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <h2 class="text-xl font-bold mb-6">{{ form.id ? 'Editar' : 'Nuevo' }} Estudiante</h2>
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="mb-4 px-4 py-2 rounded text-center font-semibold">
        {{ mensaje }}
      </div>
      <div style="overflow-y: auto; flex: 1;">
        <form @submit.prevent="guardar" class="space-y-4">
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-semibold mb-1">Cédula*</label>
              <input v-model="form.cedula" required class="input-form" :class="{'border-red-500': errorCedula}" @blur="validarCedula" maxlength="20" />
              <p v-if="errorCedula" class="text-xs text-red-600 mt-1">La cédula es obligatoria.</p>
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Primer Nombre*</label>
              <input v-model="form.primer_nombre" required class="input-form" :class="{'border-red-500': errorPrimerNombre}" @blur="validarPrimerNombre" maxlength="60" />
              <p v-if="errorPrimerNombre" class="text-xs text-red-600 mt-1">El primer nombre es obligatorio.</p>
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Segundo Nombre</label>
              <input v-model="form.segundo_nombre" class="input-form" maxlength="60" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Apellido Paterno*</label>
              <input v-model="form.apellido_paterno" required class="input-form" :class="{'border-red-500': errorApellidoPaterno}" @blur="validarApellidoPaterno" maxlength="60" />
              <p v-if="errorApellidoPaterno" class="text-xs text-red-600 mt-1">El apellido paterno es obligatorio.</p>
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Apellido Materno</label>
              <input v-model="form.apellido_materno" class="input-form" maxlength="60" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Correo Electrónico*</label>
              <input v-model="form.correo_electronico" type="email" class="input-form" maxlength="100" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Teléfono</label>
              <input v-model="form.telefono" class="input-form" maxlength="20" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Fecha Nacimiento*</label>
              <input v-model="form.fecha_nacimiento" type="date" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Representante*</label>
              <select v-model="form.representante" required class="input-form" :class="{'border-red-500': errorRepresentante}">
                <option disabled value="">Seleccione un representante</option>
                <option v-for="rep in representantes" :key="rep.id" :value="rep.id">
                  {{ rep.primer_nombre }} {{ rep.apellido_paterno }}
                </option>
              </select>
              <p v-if="errorRepresentante" class="text-xs text-red-600 mt-1">El representante es obligatorio.</p>
            </div>
          </div>
          <div class="flex items-center gap-2 mt-2">
            <input
              type="checkbox"
              :checked="form.activo"
              id="activo"
              class="accent-blue-600"
              @change="confirmarActivo($event)"
            />
            <label for="activo" class="text-sm">Activo</label>
          </div>
          <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>
          <div class="flex justify-end gap-2 mt-6">
            <button type="button" @click="$emit('close')" class="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition focus:outline focus:ring-2 focus:ring-red-400">Cancelar</button>
            <button type="submit"
              :disabled="
                errorCedula || errorPrimerNombre || errorApellidoPaterno || errorRepresentante || loading ||
                (!form.id && (!form.cedula.trim() || !form.primer_nombre.trim() || !form.apellido_paterno.trim() || !form.representante))
              "
              class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition focus:outline focus:ring-2 focus:ring-blue-400 disabled:opacity-60 disabled:cursor-not-allowed flex items-center gap-2">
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
import { reactive, watch, ref, onMounted } from 'vue';
import estudianteService from '@/services/estudiantes';
import representantesService from '@/services/representantes';

const props = defineProps({ estudiante: Object });
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  id: null,
  cedula: '',
  primer_nombre: '',
  segundo_nombre: '',
  apellido_paterno: '',
  apellido_materno: '',
  correo_electronico: '',
  telefono: '',
  fecha_nacimiento: '',
  representante: '',
  activo: true,
});

const errorCedula = ref(false);
const errorPrimerNombre = ref(false);
const errorApellidoPaterno = ref(false);
const errorRepresentante = ref(false);
const errorApi = ref('');
const loading = ref(false);
const representantes = ref([]);
const mensaje = ref('');
const exito = ref(true);

onMounted(async () => {
  try {
    const res = await representantesService.list();
    representantes.value = Array.isArray(res.data.results) ? res.data.results : [];
  } catch (e) {
    representantes.value = [];
  }
});

watch(() => props.estudiante, (nuevo) => {
  if (nuevo) {
    Object.assign(form, nuevo);
    // Asegura que form.representante sea el id del representante
    if (nuevo.representante_detalle && nuevo.representante_detalle.id) {
      form.representante = nuevo.representante_detalle.id;
    } else if (nuevo.representante) {
      form.representante = nuevo.representante;
    } else {
      form.representante = '';
    }
  } else {
    form.id = null;
    form.cedula = '';
    form.primer_nombre = '';
    form.segundo_nombre = '';
    form.apellido_paterno = '';
    form.apellido_materno = '';
    form.correo_electronico = '';
    form.telefono = '';
    form.fecha_nacimiento = '';
    form.representante = '';
    form.activo = true;
  }
  errorCedula.value = false;
  errorPrimerNombre.value = false;
  errorApellidoPaterno.value = false;
  errorRepresentante.value = false;
  errorApi.value = '';
  mensaje.value = '';
  exito.value = true;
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
function validarRepresentante() {
  errorRepresentante.value = !form.representante;
}

const guardar = async () => {
  validarCedula();
  validarPrimerNombre();
  validarApellidoPaterno();
  validarRepresentante();
  if (errorCedula.value || errorPrimerNombre.value || errorApellidoPaterno.value || errorRepresentante.value) return;
  loading.value = true;
  errorApi.value = '';
  try {
    if (form.id) {
      await estudianteService.update(form.id, form);
      mensaje.value = 'Estudiante actualizado correctamente.';
    } else {
      await estudianteService.create(form);
      mensaje.value = 'Estudiante creado correctamente.';
    }
    exito.value = true;
    emit('saved');
    setTimeout(() => {
      mensaje.value = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.message || 'Ocurrió un error al guardar el estudiante.';
    mensaje.value = errorApi.value;
    exito.value = false;
    setTimeout(() => mensaje.value = '', 2500);
  } finally {
    loading.value = false;
  }
};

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