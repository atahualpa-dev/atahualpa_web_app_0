<template>
  <div class="fixed inset-0 bg-gray-900 bg-opacity-50 flex items-center justify-center z-50">
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
      <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
        <h3 class="text-lg font-semibold">{{ form.id ? 'Editar Estudiante' : 'Nuevo Estudiante' }}</h3>
        <button @click="$emit('close')" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
      </div>
      
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-6 py-2 text-center font-semibold">
        {{ mensaje }}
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
            <label class="block text-sm font-medium">Correo Electrónico</label>
            <input 
              v-model="form.correo_electronico" 
              type="email" 
              class="base-input w-full" 
              maxlength="100" 
              autocomplete="off"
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
          
          <div>
            <label class="block text-sm font-medium obligatorio">Fecha Nacimiento</label>
            <input 
              v-model="form.fecha_nacimiento" 
              type="date" 
              class="base-input w-full" 
            />
          </div>

          <div>
            <label class="block text-sm font-medium obligatorio">Representante</label>
            <div class="relative">
              <input 
                type="text" 
                class="base-input w-full placeholder:text-gray-800"
                placeholder="Seleccione el representante del estudiante"
                readonly
                @click="visibleRepresentanteSearch = true"
                :value="selectedRepresentante ? `${selectedRepresentante.primer_nombre} ${selectedRepresentante.apellido_paterno}` : ''"
              />
              <div v-if="visibleRepresentanteSearch" class="absolute inset-0 z-10">
                <BusquedaRepresentantes @selectedRepresentante="setSelectedRepresentante" />
              </div>
            </div>
            <p v-if="errorRepresentante" class="text-xs text-red-600 mt-1">El representante es obligatorio.</p>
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
            :disabled="errorCedula || errorPrimerNombre || errorApellidoPaterno || errorRepresentante || loading ||
              (!form.id && (!form.cedula.trim() || !form.primer_nombre.trim() || !form.apellido_paterno.trim() || !form.representante))"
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
import { reactive, ref, onMounted } from 'vue';
import estudianteService from '@/services/estudiantes';
import BusquedaRepresentantes from '../representantes/BusquedaRepresentantes.vue';
import VentanaConfirmacion from '../VentanaConfirmacion.vue';

const props = defineProps({ estudiante: Object });
const emit = defineEmits(['close', 'saved', 'confirm-save']);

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
const mensaje = ref('');
const exito = ref(true);
const visibleRepresentanteSearch = ref(false);
const selectedRepresentante = ref(null);

onMounted(async () => {
  if (props.estudiante) {
    form.id = props.estudiante.id;
    form.cedula = props.estudiante.cedula;
    form.primer_nombre = props.estudiante.primer_nombre;
    form.segundo_nombre = props.estudiante.segundo_nombre;
    form.apellido_paterno = props.estudiante.apellido_paterno;
    form.apellido_materno = props.estudiante.apellido_materno;
    form.correo_electronico = props.estudiante.correo_electronico;
    form.telefono = props.estudiante.telefono;
    form.fecha_nacimiento = props.estudiante.fecha_nacimiento;
    form.activo = props.estudiante.activo;
    form.representante = props.estudiante.representante_detalle?.id;
    selectedRepresentante.value = props.estudiante.representante_detalle || null;
  }
});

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
  loading.value = true;
  errorApi.value = '';
  mensaje.value = '';
  exito.value = true;
  try {
    // Prepara el payload
    const payload = { ...form };
    // Si el backend espera solo el id del representante:
    payload.representante = form.representante;
    // Llama al servicio
    await estudianteService.create(payload);
    mensaje.value = 'Estudiante creado correctamente.';
    exito.value = true;
    emit('saved', { success: true, message: mensaje.value });
    setTimeout(() => {
      mensaje.value = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.message || 'Ocurrió un error al guardar el estudiante.';
    mensaje.value = errorApi.value;
    exito.value = false;
    emit('saved', { success: false, message: mensaje.value });
    setTimeout(() => mensaje.value = '', 2500);
  } finally {
    loading.value = false;
  }
};

const setSelectedRepresentante = (representante) => {
  visibleRepresentanteSearch.value = false;
  if (!representante) {
    selectedRepresentante.value = null;
    form.representante = null;
    return;
  }
  form.representante = representante.id;
  selectedRepresentante.value = representante;
};

// Cambia aquí: solo emite confirm-save si es edición, si es nuevo guarda directo
function onSubmit() {
  validarCedula();
  validarPrimerNombre();
  validarApellidoPaterno();
  validarRepresentante();
  if (errorCedula.value || errorPrimerNombre.value || errorApellidoPaterno.value || errorRepresentante.value) return;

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