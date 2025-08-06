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
          <div>
            <label class="block text-sm font-semibold mb-1">Usuario*</label>
            <div class="flex flex-wrap gap-2 relative">
              <input class="input-form flex-1 mt-2 accent-blue-600 placeholder:text-gray-900" type="text"
              placeholder="Seleccione un usuario"
              readonly
              @click="visibleUsuarioSearch = true"
              :value="selectedUsuario ? selectedUsuario.username : ''">
              <div class="absolute inset-0 z-10" v-if="visibleUsuarioSearch">
                <BusquedaUsuarios
                  @selectedUser="setSelectedUser">
                </BusquedaUsuarios>
              </div>
            </div>
          </div>
          <div>
            <label class="block text-sm font-semibold mb-1">Relación Laboral*</label>
            <div class="flex flex-wrap gap-2 relative">
              <input class="input-form mt-2 accent-blue-600 placeholder:text-gray-900" type="text"
              placeholder="Seleccione la relación laboral"
              readonly
              @click="visibleRelacionLaboralSearch = true"
              :value="selectedRelacionLaboral ? selectedRelacionLaboral.nombre : ''">
              <div class="absolute inset-0 z-10" v-if="visibleRelacionLaboralSearch">
                <BusquedaRelacionesLaborales
                  @selectedRelacion="setSelectedRelacionLaboral">
                </BusquedaRelacionesLaborales>
              </div>
            </div>
          </div>
          <div>
            <label class="block text-sm font-semibold mb-1">Especialidades</label>
            <div class="flex flex-wrap gap-2 relative items-center">
              <input class="input-form flex-1 mt-2 accent-blue-600 placeholder:text-gray-900" type="text"
              placeholder="Seleccione especialidades"
              readonly
              @click="visibleEspecialidadSearch = true"
              :value=" selectedEspecialidad? selectedEspecialidad.nombre : ''">
              <button type="button" class="bg-blue-500 text-white px-2 py-1 rounded" @click="addEspecialidad">Agregar</button>
              <div class="absolute inset-0 z-10" v-if="visibleEspecialidadSearch">
                <BusquedaEspecialidades
                  @selectedEspecialidad="setSelectedEspecialidad">
                </BusquedaEspecialidades>
              </div>
            </div>
            <div class="flex flex-wrap gap-2 mt-2">
              <span v-for="esp in selectedEspecialidades" :key="esp.id" class="bg-blue-100 text-blue-800 px-2 py-1 rounded flex items-center">
                {{ esp.nombre }}
                <button type="button" class="ml-1 text-xl text-red-500" @click="removeEspecialidad(esp.id)">&times;</button>
              </span>
            </div>
          </div>
          <div>
            <label class="block text-sm font-semibold mb-1">Funciones</label>
            <div class="flex flex-wrap gap-2 relative items-center">
              <input class="input-form flex-1 mt-2 accent-blue-600 placeholder:text-gray-900" type="text"
              placeholder="Seleccione funciones"
              readonly
              @click="visibleFuncionSearch = true"
              :value=" selectedFuncion? selectedFuncion.nombre : ''">
              <button type="button" class="bg-blue-500 text-white px-2 py-1 rounded" @click="addFuncion">Agregar</button>
              <div class="absolute inset-0 z-10" v-if="visibleFuncionSearch">
                <BusquedaFunciones
                  @selectedFuncion="setSelectedFuncion">
                </BusquedaFunciones>
              </div>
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
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, watch, ref, onMounted } from 'vue';
import docenteService from '@/services/docentes';
import BusquedaUsuarios from '../usuarios/BusquedaUsuarios.vue';
import BusquedaRelacionesLaborales from '../relaciones/BusquedaRelacionesLaborales.vue';
import BusquedaEspecialidades from '../especialidades/BusquedaEspecialidades.vue';
import BusquedaFunciones from '../funciones/BusquedaFunciones.vue';

const props = defineProps({
  docente: Object,
  mode: {
    type: String,
    default: 'create'
  }
});
const emit = defineEmits(['close', 'saved']);

const form = ref({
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
  usuario: null,
  relacion_laboral: null,
  especialidades:  [],
  funciones: [],
});

const selectedUsuario = ref(null);
const selectedRelacionLaboral = ref(null);
const selectedEspecialidad = ref(null);
const selectedFuncion = ref(null);
const selectedEspecialidades = ref([]);
const selectedFunciones = ref([]);
const mensaje = reactive({ text: '', exito: true });
const errorCedula = ref(false);
const errorPrimerNombre = ref(false);
const errorApellidoPaterno = ref(false);
const errorCorreo = ref(false);
const errorApi = ref('');
const loading = ref(false);
const visibleUsuarioSearch = ref(false);
const visibleRelacionLaboralSearch = ref(false);
const visibleEspecialidadSearch = ref(false);
const visibleFuncionSearch = ref(false);

onMounted(async () => {
  if (props.docente){
    form.value.apellido_materno = props.docente.apellido_materno;
    form.value.apellido_paterno = props.docente.apellido_paterno;
    form.value.primer_nombre = props.docente.primer_nombre;
    form.value.segundo_nombre = props.docente.segundo_nombre;
    form.value.cedula = props.docente.cedula;
    form.value.categoria = props.docente.categoria;
    form.value.correo_electronico = props.docente.correo_electronico;
    form.value.direccion = props.docente.direccion;
    form.value.fecha_ingreso_ie = props.docente.fecha_ingreso_ie;
    form.value.fecha_ingreso_magisterio = props.docente.fecha_ingreso_magisterio;
    form.value.fecha_nacimiento = props.docente.fecha_nacimiento;
    form.value.horario = props.docente.horario;
    form.value.nivel_educacion = props.docente.nivel_educacion;
    form.value.titulo = props.docente.titulo;
    form.value.telefono = props.docente.telefono;
    form.value.activo = props.docente.activo;

    selectedEspecialidades.value = props.docente.especialidades_detalle;
    selectedFunciones.value = props.docente.funciones_detalle;
    selectedRelacionLaboral.value = props.docente.relacion_laboral_detalle;
    selectedUsuario.value = props.docente.usuario_detalle;
  }  
});


function validarCedula() {
  errorCedula.value = !form.value.cedula?.trim();
}
function validarPrimerNombre() {
  errorPrimerNombre.value = !form.value.primer_nombre?.trim();
}
function validarApellidoPaterno() {
  errorApellidoPaterno.value = !form.value.apellido_paterno?.trim();
}
function validarCorreo() {
  errorCorreo.value = !form.value.correo_electronico?.trim();
}


const guardar = async () =>{
  validarCedula();
  validarPrimerNombre();
  validarApellidoPaterno();
  validarCorreo();
  if (errorCedula.value || errorPrimerNombre.value 
  || errorApellidoPaterno.value 
  || errorCorreo.value
  || !selectedRelacionLaboral.value
  || !selectedUsuario.value) return;
  loading.value = true;
  errorApi.value = '';

  form.value.usuario = selectedUsuario.value.id;
  form.value.relacion_laboral = selectedRelacionLaboral.value.id;
  form.value.funciones = selectedFunciones.value.map(f => f.id);
  form.value.especialidades = selectedEspecialidades.value.map(e => e.id);
  try{
    switch(props.mode){
      case 'create':
        await docenteService.create(form.value);
        mensaje.text = 'Docente creado correctamente.';
        break;
      case 'update':
        await docenteService.update(props.docente.id, form.value);
        mensaje.text = 'Docente actualizado correctamente.';
        break;
    }
    mensaje.exito = true;
    emit('saved');
    setTimeout(() => {
      mensaje.text = '';
      emit('close');
    }, 1200);
  }catch(e){
    errorApi.value = e?.message || 'Ocurrió un error al guardar el docente.';
    mensaje.text = errorApi.value;
    mensaje.exito = false;
    setTimeout(() => mensaje.text = '', 2500);
  }finally {
    loading.value = false;
  }
}

const addEspecialidad = () => {
  if (selectedEspecialidad.value && !especialidadAgregada(selectedEspecialidad.value)) {
    selectedEspecialidades.value.push(selectedEspecialidad.value);
    selectedEspecialidad.value = null;
    console.log(selectedEspecialidades.value);
  }
};
const especialidadAgregada = (esp) => {
  return selectedEspecialidades.value.some(e => e.id === esp.id);
};
const removeEspecialidad = (id) => {
  selectedEspecialidades.value = selectedEspecialidades.value.filter(e => e.id !== id);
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
  selectedFunciones.value = selectedFunciones.value.filter(f => f.id !== id);
};

const setSelectedUser = (user) =>{
  visibleUsuarioSearch.value = false;
  if(!user) {
    selectedUsuario.value = null;
    return
  };
  selectedUsuario.value = user;
}

const setSelectedRelacionLaboral = (relacion) => {
  visibleRelacionLaboralSearch.value = false;
  if(!relacion) {
    selectedRelacionLaboral.value = null;
    return
  };
  selectedRelacionLaboral.value = relacion;
}

const setSelectedEspecialidad = (especialidad) => {
  visibleEspecialidadSearch.value = false;
  if(!especialidad){
    selectedEspecialidad.value = null
    return;
  };
  selectedEspecialidad.value = especialidad;
}
const setSelectedFuncion = (funcion) => {
  visibleFuncionSearch.value = false;
  if(!funcion) {
    selectedFuncion.value = null;
    return
  };
  selectedFuncion.value = funcion;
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