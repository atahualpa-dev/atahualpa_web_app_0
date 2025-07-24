<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg w-full max-w-lg p-8 relative"
         style="max-height: 90vh; display: flex; flex-direction: column;">
      <button
        class="absolute top-4 right-4 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <h2 class="text-xl font-bold mb-6">Nuevo Docente</h2>
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje.text" :class="mensaje.exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="mb-4 px-4 py-2 rounded text-center font-semibold">
        {{ mensaje.text }}
      </div>
      <!-- Contenedor desplazable -->
      <div style="overflow-y: auto; flex: 1;">
        <form @submit.prevent="guardar" class="space-y-4">
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-semibold mb-1">Cédula*</label>
              <input v-model="form.cedula" required class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Categoría</label>
              <select v-model="form.categoria" class="input-form">
                <option disabled value="">Seleccione una categoría</option>
                <option value="A">A</option>
                <option value="B">B</option>
                <option value="C">C</option>
                <option value="D">D</option>
                <option value="E">E</option>
                <option value="F">F</option>
                <option value="G">G</option>
                <option value="H">H</option>
                <option value="I">I</option>
                <option value="CONTRATO">CONTRATO</option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Primer Nombre*</label>
              <input v-model="form.primer_nombre" required class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Segundo Nombre</label>
              <input v-model="form.segundo_nombre" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Apellido Paterno*</label>
              <input v-model="form.apellido_paterno" required class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Apellido Materno</label>
              <input v-model="form.apellido_materno" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Nivel Educación*</label>
              <input v-model="form.nivel_educacion" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Título*</label>
              <input v-model="form.titulo" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Fecha Nacimiento*</label>
              <input v-model="form.fecha_nacimiento" type="date" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Fecha Ingreso Magisterio*</label>
              <input v-model="form.fecha_ingreso_magisterio" type="date" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Fecha Ingreso IE*</label>
              <input v-model="form.fecha_ingreso_ie" type="date" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Dirección*</label>
              <input v-model="form.direccion" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Correo Electrónico*</label>
              <input v-model="form.correo_electronico" type="email" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Teléfono</label>
              <input v-model="form.telefono" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Horario</label>
              <select v-model="form.horario" class="input-form">
                <option disabled value="">Seleccione un horario</option>
                <option value="MATUTINA">MATUTINA</option>
                <option value="VESPERTINA">VESPERTINA</option>
                <option value="AMBOS">AMBOS</option>
              </select>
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
          <div>
            <label class="block text-sm font-semibold mb-1">Usuario*</label>
            <div class="flex flex-wrap gap-2">
              <select v-model="selectedUsuario" class="input-form flex-1" required>
                <option :value="null" disabled>Seleccione un usuario</option>
                <option v-for="usuario in usuarios" :key="usuario.id" :value="usuario">{{ usuario.username }}</option>
              </select>
            </div>
          </div>
          <div>
            <label class="block text-sm font-semibold mb-1">Relación Laboral*</label>
            <div class="flex flex-wrap gap-2">
              <select v-model="selectedRelacionLaboral" class="input-form flex-1" required>
                <option :value="null" disabled>Seleccione una relación laboral</option>
                <option v-for="relacion in relaciones" :key="relacion.id" :value="relacion">{{ relacion.nombre }}</option>
              </select>
            </div>
          </div>
          <!-- Especialidades -->
          <div>
            <label class="block text-sm font-semibold mb-1">Especialidades</label>
            <div class="flex flex-wrap gap-2">
              <select v-model="selectedEspecialidad" class="input-form flex-1">
                <option :value="null" disabled>Selecciona una especialidad</option>
                <option v-for="esp in especialidades" :key="esp.id" :value="esp">{{ esp.nombre }}</option>
              </select>
              <button type="button" class="bg-blue-500 text-white px-2 py-1 rounded" @click="addEspecialidad">Agregar</button>
            </div>
            <div class="flex flex-wrap gap-2 mt-2">
              <span v-for="esp in selectedEspecialidades" :key="esp.id" class="bg-blue-100 text-blue-800 px-2 py-1 rounded flex items-center">
                {{ esp.nombre }}
                <button type="button" class="ml-1 text-xl text-red-500" @click="removeEspecialidad(esp.id)">&times;</button>
              </span>
            </div>
          </div>
          <!-- Funciones -->
          <div>
            <label class="block text-sm font-semibold mb-1">Funciones</label>
            <div class="flex flex-wrap gap-2">
              <select v-model="selectedFuncion" class="input-form flex-1">
                <option :value="null" disabled>Selecciona una función</option>
                <option v-for="fun in funciones" :key="fun.id" :value="fun">{{ fun.nombre }}</option>
              </select>
              <button type="button" class="bg-blue-500 text-white px-2 py-1 rounded" @click="addFuncion">Agregar</button>
            </div>
            <div class="flex flex-wrap gap-2 mt-2">
              <span v-for="fun in selectedFunciones" :key="fun.id" class="bg-blue-100 text-blue-800 px-2 py-1 rounded flex items-center">
                {{ fun.nombre }}
                <button type="button" class="ml-1 text-xl text-red-500" @click="removeFuncion(fun.id)">&times;</button>
              </span>
            </div>
          </div>
          <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>
          <div class="flex justify-end gap-2 mt-6">
            <button type="button" @click="$emit('close')" class="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition">Cancelar</button>
            <button type="submit"
              :disabled="errorCedula || errorPrimerNombre || errorApellidoPaterno || errorCorreo || loading ||
                (!form.id && (!form.cedula.trim() || !form.primer_nombre.trim() || !form.apellido_paterno.trim() || !form.correo_electronico.trim() || !selectedUsuario || !selectedRelacionLaboral))"
              class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition focus:outline focus:ring-2 focus:ring-blue-400 disabled:opacity-60 disabled:cursor-not-allowed flex items-center gap-2">
              <span v-if="loading" class="loader mr-2"></span>
              Guardar
            </button>
          </div>
          <!-- Modal de confirmación para eliminar especialidad -->
          <div v-if="showConfirmRemoveEspecialidad.value" class="fixed inset-0 bg-black bg-opacity-40 z-50 flex items-center justify-center">
            <div class="bg-white rounded-lg shadow-lg p-6 max-w-xs w-full">
              <h4 class="font-semibold mb-2">Confirmar acción</h4>
              <p class="mb-4">¿Estás seguro que deseas quitar la especialidad <b>{{ especialidadToRemove.value?.nombre }}</b> de este docente?</p>
              <div class="flex justify-end gap-2">
                <button class="bg-gray-200 px-3 py-1 rounded" @click="cancelRemoveEspecialidad">Cancelar</button>
                <button class="bg-red-600 text-white px-3 py-1 rounded" @click="confirmRemoveEspecialidad">Quitar</button>
              </div>
            </div>
          </div>
          <!-- Modal de confirmación para eliminar función -->
          <div v-if="showConfirmRemoveFuncion.value" class="fixed inset-0 bg-black bg-opacity-40 z-50 flex items-center justify-center">
            <div class="bg-white rounded-lg shadow-lg p-6 max-w-xs w-full">
              <h4 class="font-semibold mb-2">Confirmar acción</h4>
              <p class="mb-4">¿Estás seguro que deseas quitar la función <b>{{ funcionToRemove.value?.nombre }}</b> de este docente?</p>
              <div class="flex justify-end gap-2">
                <button class="bg-gray-200 px-3 py-1 rounded" @click="cancelRemoveFuncion">Cancelar</button>
                <button class="bg-red-600 text-white px-3 py-1 rounded" @click="confirmRemoveFuncion">Quitar</button>
              </div>
            </div>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, watch, ref, onMounted } from 'vue';
import docenteService from '@/services/docentes';
import userService from '@/services/userService';
import relacionesService from '@/services/relaciones';
import especialidadesService from '@/services/especialidades';
import funcionesService from '@/services/funciones';
// import api from '@/axios';

const props = defineProps({
  docente: Object,
  mode: {
    type: String,
    default: 'create'
  }
});
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  cedula: '',
  categoria: '',
  primer_nombre: '',
  segundo_nombre: '',
  apellido_paterno: '',
  apellido_materno: '',
  nivel_educacion: '',
  titulo: '',
  fecha_nacimiento: '',
  fecha_ingreso_magisterio: '',
  fecha_ingreso_ie: '',
  direccion: '',
  correo_electronico: '',
  telefono: '',
  horario: '',
  activo: true,
  usuario_id: null,
  relacion_laboral_id: null,
  usuario: null,
  relacion_laboral: null,
  docentes_especialidades: [],
  docentes_funciones: [],
});

const usuarios = ref([]);
const relaciones = ref([]);
const especialidades = ref([]);
const funciones = ref([]);
const selectedUsuario = ref(null);
const selectedRelacionLaboral = ref(null);
const selectedEspecialidad = ref(null);
const selectedFuncion = ref(null);
const selectedEspecialidades = ref([]);
const selectedFunciones = ref([]);
const showConfirmRemoveEspecialidad = ref(false);
const showConfirmRemoveFuncion = ref(false);
const especialidadToRemove = ref(null);
const funcionToRemove = ref(null);
const mensaje = reactive({ text: '', exito: true });
const errorCedula = ref(false);
const errorPrimerNombre = ref(false);
const errorApellidoPaterno = ref(false);
const errorCorreo = ref(false);
// Eliminados: errorUsuario y errorRelacionLaboral
const errorApi = ref('');
const loading = ref(false);

onMounted(async () => {
  try {
    const usuariosRes = await userService.list();
    usuarios.value = Array.isArray(usuariosRes.data.results) ? usuariosRes.data.results : [];

    const relacionesRes = await relacionesService.list();
    relaciones.value = Array.isArray(relacionesRes.data.results) ? relacionesRes.data.results : [];

    const especialidadesRes = await especialidadesService.list();
    especialidades.value = Array.isArray(especialidadesRes.data.results) ? especialidadesRes.data.results : [];

    const funcionesRes = await funcionesService.list();
    funciones.value = Array.isArray(funcionesRes.data.results) ? funcionesRes.data.results : [];
  } catch (e) {
    usuarios.value = [];
    relaciones.value = [];
    especialidades.value = [];
    funciones.value = [];
  }
});

watch(
  [() => props.docente, () => props.mode, () => usuarios.value, () => relaciones.value, () => especialidades.value, () => funciones.value],
  ([nuevo, modo, usuariosList, relacionesList, especialidadesList, funcionesList]) => {
    if (modo === 'update' && nuevo) {
      Object.assign(form, nuevo);
      // Usuario
      const usuarioId = nuevo.usuario?.id || nuevo.usuario || '';
      selectedUsuario.value = usuariosList.find(u => u.id === usuarioId) || null;
      // Relación laboral
      const relacionId = nuevo.relacion_laboral?.id || nuevo.relacion_laboral || '';
      selectedRelacionLaboral.value = relacionesList.find(r => r.id === relacionId) || null;
      // Mapear especialidades y funciones a objetos completos (como selectedGroups en usuarios)
      let espIds = Array.isArray(nuevo.especialidades) ? nuevo.especialidades : (nuevo.docentes_especialidades || []);
      let funIds = Array.isArray(nuevo.funciones) ? nuevo.funciones : (nuevo.docentes_funciones || []);
      selectedEspecialidades.value = especialidadesList.filter(e => espIds.includes(e.id));
      selectedFunciones.value = funcionesList.filter(f => funIds.includes(f.id));
    } else {
      Object.keys(form).forEach(k => {
        form[k] = (typeof form[k] === 'boolean') ? true : '';
      });
      form.usuario_id = null;
      form.relacion_laboral_id = null;
      selectedUsuario.value = null;
      selectedRelacionLaboral.value = null;
      selectedEspecialidades.value = [];
      selectedFunciones.value = [];
    }
    errorCedula.value = false;
    errorPrimerNombre.value = false;
    errorApellidoPaterno.value = false;
    errorCorreo.value = false;
    errorApi.value = '';
  },
  { immediate: true }
);

function validarCedula() {
  errorCedula.value = !form.cedula.trim();
}
function validarPrimerNombre() {
  errorPrimerNombre.value = !form.primer_nombre.trim();
}
function validarApellidoPaterno() {
  errorApellidoPaterno.value = !form.apellido_paterno.trim();
}
function validarCorreo() {
  errorCorreo.value = !form.correo_electronico.trim();
}
// Eliminadas funciones de validación de usuario y relación laboral

const guardar = async () => {
  validarCedula();
  validarPrimerNombre();
  validarApellidoPaterno();
  validarCorreo();
  if (errorCedula.value || errorPrimerNombre.value || errorApellidoPaterno.value || errorCorreo.value) return;
  loading.value = true;
  errorApi.value = '';
  // Prepara los datos para enviar arrays de IDs en especialidades y funciones
  const dataToSend = {
    ...form,
    usuario: selectedUsuario.value ? selectedUsuario.value.id : null,
    relacion_laboral: selectedRelacionLaboral.value ? selectedRelacionLaboral.value.id : null,
    especialidades: selectedEspecialidades.value.map(e => e.id),
    funciones: selectedFunciones.value.map(f => f.id),
    docentes_especialidades: undefined,
    docentes_funciones: undefined,
  };
  try {
    if (props.docente && props.docente.id) {
      await docenteService.update(props.docente.id, dataToSend);
      mensaje.text = 'Docente actualizado correctamente.';
    } else {
      await docenteService.create(dataToSend);
      mensaje.text = 'Docente creado correctamente.';
    }
    mensaje.exito = true;
    emit('saved');
    setTimeout(() => {
      mensaje.text = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.message || 'Ocurrió un error al guardar el docente.';
    mensaje.text = errorApi.value;
    mensaje.exito = false;
    setTimeout(() => mensaje.text = '', 2500);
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
// --- Métodos para especialidades y funciones ---
const addEspecialidad = () => {
  if (selectedEspecialidad.value && !especialidadAgregada(selectedEspecialidad.value)) {
    selectedEspecialidades.value.push(selectedEspecialidad.value);
    selectedEspecialidad.value = null;
  }
};
const especialidadAgregada = (esp) => {
  return selectedEspecialidades.value.some(e => e.id === esp.id);
};
const removeEspecialidad = (id) => {
  const esp = selectedEspecialidades.value.find(e => e.id === id);
  especialidadToRemove.value = esp;
  showConfirmRemoveEspecialidad.value = true;
};
const cancelRemoveEspecialidad = () => {
  showConfirmRemoveEspecialidad.value = false;
  especialidadToRemove.value = null;
};
const confirmRemoveEspecialidad = () => {
  if (especialidadToRemove.value) {
    selectedEspecialidades.value = selectedEspecialidades.value.filter(e => e.id !== especialidadToRemove.value.id);
  }
  showConfirmRemoveEspecialidad.value = false;
  especialidadToRemove.value = null;
};
const addFuncion = () => {
  if (selectedFuncion.value && !funcionAgregada(selectedFuncion.value)) {
    selectedFunciones.value.push(selectedFuncion.value);
    selectedFuncion.value = null;
  }
};
const funcionAgregada = (fun) => {
  return selectedFunciones.value.some(f => f.id === fun.id);
};
const removeFuncion = (id) => {
  const fun = selectedFunciones.value.find(f => f.id === id);
  funcionToRemove.value = fun;
  showConfirmRemoveFuncion.value = true;
};
const cancelRemoveFuncion = () => {
  showConfirmRemoveFuncion.value = false;
  funcionToRemove.value = null;
};
const confirmRemoveFuncion = () => {
  if (funcionToRemove.value) {
    selectedFunciones.value = selectedFunciones.value.filter(f => f.id !== funcionToRemove.value.id);
  }
  showConfirmRemoveFuncion.value = false;
  funcionToRemove.value = null;
};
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