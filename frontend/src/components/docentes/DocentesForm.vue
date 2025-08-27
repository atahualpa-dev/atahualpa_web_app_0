<template>
  <div class="fixed inset-0 bg-gray-900 bg-opacity-50 flex items-center justify-center z-50">
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
      <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
        <h3 class="text-lg font-semibold">{{ props.mode === 'update' ? 'Editar Docente' : 'Nuevo Docente' }}</h3>
        <button @click="$emit('close')" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
      </div>
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje.text" :class="mensaje.exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'"
        class="px-6 py-2 text-center font-semibold">
        {{ mensaje.text }}
      </div>
      <form class="space-y-4 p-6" @submit.prevent="onSubmit" @keydown.enter.prevent>
        <div class="grid grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium obligatorio">Cédula</label>
            <input v-model="form.cedula" required class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium">Categoría</label>
            <select v-model="form.categoria" class="base-input w-full">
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
            <label class="block text-sm font-medium obligatorio">Primer Nombre</label>
            <input v-model="form.primer_nombre" required class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium">Segundo Nombre</label>
            <input v-model="form.segundo_nombre" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium obligatorio">Apellido Paterno</label>
            <input v-model="form.apellido_paterno" required class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium">Apellido Materno</label>
            <input v-model="form.apellido_materno" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium obligatorio">Nivel Educación</label>
            <input v-model="form.nivel_educacion" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium obligatorio">Título</label>
            <input v-model="form.titulo" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium obligatorio">Fecha Nacimiento</label>
            <input v-model="form.fecha_nacimiento" type="date" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium obligatorio">Fecha Ingreso Magisterio</label>
            <input v-model="form.fecha_ingreso_magisterio" type="date" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium obligatorio">Fecha Ingreso IE</label>
            <input v-model="form.fecha_ingreso_ie" type="date" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium obligatorio">Dirección</label>
            <input v-model="form.direccion" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium obligatorio">Correo Electrónico</label>
            <input v-model="form.correo_electronico" type="email" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium">Teléfono</label>
            <input v-model="form.telefono" class="base-input w-full" />
          </div>
          <div>
            <label class="block text-sm font-medium">Horario</label>
            <select v-model="form.horario" class="base-input w-full">
              <option disabled value="">Seleccione un horario</option>
              <option value="MATUTINA">MATUTINA</option>
              <option value="VESPERTINA">VESPERTINA</option>
              <option value="AMBOS">AMBOS</option>
            </select>
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium obligatorio">Usuario</label>
          <div class="flex flex-wrap gap-2 relative">
            <input class="base-input w-full" type="text" placeholder="Seleccione un usuario" readonly
              @click="visibleUsuarioSearch = true" :value="selectedUsuario ? selectedUsuario.username : ''">
            <div class="absolute inset-0 z-10" v-if="visibleUsuarioSearch">
              <BusquedaUsuarios 
              @selectedUser="setSelectedUser"
              @selectedUsersMulti=""
              :mode="'single-selection'"
              @close="visibleUsuarioSearch = false">
              </BusquedaUsuarios>
            </div>
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium obligatorio">Relación Laboral</label>
          <div class="flex flex-wrap gap-2 relative">
            <input class="base-input w-full" type="text" placeholder="Seleccione la relación laboral" readonly
              @click="visibleRelacionLaboralSearch = true"
              :value="selectedRelacionLaboral ? selectedRelacionLaboral.nombre : ''">
            <div class="absolute inset-0 z-10" v-if="visibleRelacionLaboralSearch">
              <BusquedaRelacionesLaborales @selectedRelacion="setSelectedRelacionLaboral">
              </BusquedaRelacionesLaborales>
            </div>
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium">Especialidades</label>
          <div class="flex flex-wrap gap-2 relative items-center">
            <input class="base-input flex-1" type="text" placeholder="Seleccione especialidades" readonly
              @click="visibleEspecialidadSearch = true"
              :value="'Seleccione especialidades'">
            <div class="absolute inset-0 z-10" v-if="visibleEspecialidadSearch">
              <BusquedaEspecialidades 
              @selectedEspecialidad=""
              @selectedEspecialidadesMulti="setSelectedEspecialidadesMulti"
              @close="visibleEspecialidadSearch = false"
              :mode="'multiple-selection'">
              </BusquedaEspecialidades>
            </div>
          </div>
          <div class="flex flex-wrap gap-2 mt-2">
            <span v-for="esp in selectedEspecialidades" :key="esp.id"
              class="bg-blue-100 text-blue-800 px-2 py-1 rounded flex items-center">
              {{ esp.nombre }}
              <button type="button" class="ml-1 text-xl text-red-500"
                @click="removeEspecialidad(esp.id)">&times;</button>
            </span>
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium">Asignaturas</label>
          <div class="flex flex-wrap gap-2 relative items-center">
            <input class="base-input flex-1" type="text" placeholder="Seleccione funciones" readonly
              @click="visibleAsignaturaSearch = true" :value="'Seleccione asignaturas'">
            <div class="absolute inset-0 z-10" v-if="visibleAsignaturaSearch">
              <BusquedaAsignaturas 
              @selectedAsignatura="" 
              @selectedAsignaturasMulti="setSelectedAsignaturasMulti"
              @close="visibleAsignaturaSearch = false"
              :mode="'multiple-selection'">
              </BusquedaAsignaturas>
            </div>
          </div>
          <div class="flex flex-wrap gap-2 mt-2">
            <span v-for="asig in selectedAsignaturas" :key="asig.id"
              class="bg-blue-100 text-blue-800 px-2 py-1 rounded flex items-center">
              {{ asig.nombre }}
              <button type="button" class="ml-1 text-xl text-red-500" @click="removeAsignatura(asig.id)">&times;</button>
            </span>
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium">Funciones</label>
          <div class="flex flex-wrap gap-2 relative items-center">
            <input class="base-input flex-1" type="text" placeholder="Seleccione funciones" readonly
              @click="visibleFuncionSearch = true" :value="'Seleccione funciones'">
            <div class="absolute inset-0 z-10" v-if="visibleFuncionSearch">
              <BusquedaFunciones 
              @selectedFuncion=""
              @selectedFuncionesMulti="setSelectedFuncionesMulti"
              @close="visibleFuncionSearch = false"
              :mode="'multiple-selection'">
              </BusquedaFunciones>
            </div>
          </div>
          <div class="flex flex-wrap gap-2 mt-2">
            <span v-for="fun in selectedFunciones" :key="fun.id"
              class="bg-blue-100 text-blue-800 px-2 py-1 rounded flex items-center">
              {{ fun.nombre }}
              <button type="button" class="ml-1 text-xl text-red-500" @click="removeFuncion(fun.id)">&times;</button>
            </span>
          </div>
        </div>

        <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>

        <div class="flex justify-end gap-2 pt-4">
          <button type="button" class="base-button py-1 px-3 bg-red-500 text-white hover:bg-red-600"
            @click="$emit('close')">Cancelar</button>
          <button type="submit"
            :disabled="errorCedula || errorPrimerNombre || errorApellidoPaterno || errorCorreo || loading ||
              (!form.id && (!form.cedula.trim() || !form.primer_nombre.trim() || !form.apellido_paterno.trim() || !form.correo_electronico.trim() || !selectedUsuario || !selectedRelacionLaboral))"
            class="base-button py-1 px-3 bg-blue-600 text-white flex items-center gap-2"
            :class="{ 'opacity-60 cursor-not-allowed': loading }">
            <span v-if="loading" class="loader mr-2"></span>
            {{ props.mode === 'update' ? 'Guardar Cambios' : 'Guardar' }}
          </button>
        </div>
      </form>
    </div>
     <!-- Modal de confirmación -->
    <Teleport to="body">
      <div v-if="showConfirmation" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-[9999]">
        <VentanaConfirmacion
          :message="confirmationMessage"
          confirmText="Guardar"
          cancelText="Cancelar"
          @response="handleConfirmationResponse"
        />
      </div>
    </Teleport>
  </div>

</template>

<script setup>
import { reactive, watch, ref, onMounted } from 'vue';
import docenteService from '@/services/docentes';
import BusquedaUsuarios from '../usuarios/BusquedaUsuarios.vue';
import BusquedaRelacionesLaborales from '../relaciones/BusquedaRelacionesLaborales.vue';
import BusquedaEspecialidades from '../especialidades/BusquedaEspecialidades.vue';
import BusquedaFunciones from '../funciones/BusquedaFunciones.vue';
import BusquedaAsignaturas from '../asignaturas/BusquedaAsignaturas.vue';
import VentanaConfirmacion from '../VentanaConfirmacion.vue';


const props = defineProps({
  docente: Object,
  mode: {
    type: String,
    default: 'create'
  }
});
const emit = defineEmits(['close', 'saved']);

const form = ref({
  id: null, // <-- agrega esto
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
  especialidades: [],
  funciones: [],
  asignaturas:[],
});

const selectedUsuario = ref(null);
const selectedRelacionLaboral = ref(null);

const selectedEspecialidades = ref([]);
const selectedFunciones = ref([]);
const selectedAsignaturas = ref([]);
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
const visibleAsignaturaSearch = ref(false);

onMounted(async () => {
  if (props.docente) {
    form.value.id = props.docente.id; // <-- agrega esto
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
    selectedAsignaturas.value = props.docente.asignaturas_detalle;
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

const guardar = async () => {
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
  form.value.asignaturas = selectedAsignaturas.value.map(a => a.id);
  try {
    switch (props.mode) {
      case 'create':
        await docenteService.create(form.value);
        mensaje.text = 'Docente creado correctamente.';
        mensaje.exito = true;
        emit('saved', { success: true, message: mensaje.text });
        break;
      case 'update':
        await docenteService.update(props.docente.id, form.value);
        mensaje.text = 'Docente actualizado correctamente.';
        mensaje.exito = true;
        emit('saved', { success: true, message: mensaje.text });
        break;
    }
    setTimeout(() => {
      mensaje.text = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.message || 'Ocurrió un error al guardar el docente.';
    mensaje.text = errorApi.value;
    mensaje.exito = false;
    emit('saved', { success: false, message: mensaje.text });
    setTimeout(() => mensaje.text = '', 2500);
  } finally {
    loading.value = false;
  }
}


const setSelectedEspecialidadesMulti = (especialidades) => {
  if (!especialidades) return
  especialidades.forEach(esp => {
    addEspecialidad(esp);
  })
}

const addEspecialidad = (especialidad) => {
  if (especialidad && !especialidadAgregada(especialidad)) {
    selectedEspecialidades.value.push(especialidad);
  }
};
const especialidadAgregada = (esp) => {
  return selectedEspecialidades.value.some(e => e.id === esp.id);
};
const removeEspecialidad = (id) => {
  selectedEspecialidades.value = selectedEspecialidades.value.filter(e => e.id !== id);
};

const setSelectedFuncionesMulti = (funciones) => {
  if (!funciones) return
  funciones.forEach(fun => {
    addFuncion(fun);
  })
}
const addFuncion = (funcion) => {
  if (funcion && !funcionAgregada(funcion)) {
    selectedFunciones.value.push(funcion);
  }
};
const funcionAgregada = (fun) => {
  return selectedFunciones.value.some(f => f.id === fun.id);
};
const removeFuncion = (id) => {
  selectedFunciones.value = selectedFunciones.value.filter(f => f.id !== id);
};

const setSelectedAsignaturasMulti = (asignaturas) => {
  if (!asignaturas) {
    return
  };
  asignaturas.forEach(asignatura => {
    addAsignatura(asignatura);
  })
}

const addAsignatura = (asignatura) => {
  if (asignatura && !asignaturaAgregada(asignatura)) {
    selectedAsignaturas.value.push(asignatura);
  }
};
const asignaturaAgregada = (asig) => {
  return selectedAsignaturas.value.some(a => a.id === asig.id);
};
const removeAsignatura = (id) => {
  selectedAsignaturas.value = selectedAsignaturas.value.filter(a => a.id !== id);
}

const setSelectedUser = (user) => {
  visibleUsuarioSearch.value = false;
  if (!user) {
    selectedUsuario.value = null;
    return
  };
  selectedUsuario.value = user;
}

const setSelectedRelacionLaboral = (relacion) => {
  visibleRelacionLaboralSearch.value = false;
  if (!relacion) {
    selectedRelacionLaboral.value = null;
    return
  };
  selectedRelacionLaboral.value = relacion;
}
function onSubmit() {
  validarCedula();
  validarPrimerNombre();
  validarApellidoPaterno();
  validarCorreo();

  if (errorCedula.value || errorPrimerNombre.value || errorApellidoPaterno.value || errorCorreo.value) return;

  // Prepara el payload limpio
  const cleanPayload = {
    ...form.value,
    usuario: selectedUsuario.value ? selectedUsuario.value.id : null,
    relacion_laboral: selectedRelacionLaboral.value ? selectedRelacionLaboral.value.id : null,
    funciones: selectedFunciones.value.map(f => f.id),
    especialidades: selectedEspecialidades.value.map(e => e.id),
    asignaturas: selectedAsignaturas.value.map(a => a.id),
  };

  if (props.mode === 'update') {
    emit('confirm-save', cleanPayload);
  } else {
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
  0% {
    transform: rotate(0deg);
  }

  100% {
    transform: rotate(360deg);
  }
}
</style>