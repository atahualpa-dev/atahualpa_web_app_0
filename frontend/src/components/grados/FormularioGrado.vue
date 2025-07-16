<template>
  <div class="w-full p-0 min-h-screen flex flex-col">
    <div>
        <SideBarView/>
    </div>
    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] overflow-y-auto flex flex-col items-center">
      <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-white mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Formulario de Paralelos
      </h2>
      <form class="flex flex-col items-start w-full px-4 md:px-6 mt-6 space-y-6" @submit.prevent>
        <section class="w-full bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
          <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Información general</p>
          <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
            <div class="flex flex-col relative">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Curso:</label>
              <input class="base-input text-sm py-2 px-3" type="text" 
              placeholder="Click para buscar cursos" 
              readonly
              :disabled="props.mode === 'update'"
              @click="visibleCursoSearch = true"
              :value="selectedCurso ?  `${selectedCurso.nombre} - ${selectedCurso.subnivel}` : ''" />
              <div class="absolute inset-0 z-10" v-if="visibleCursoSearch">
                <BusquedaCursos 
                  @selected-curso="setSelectedCurso">
                </BusquedaCursos>
              </div>
            </div>
            <div class="flex flex-col relative">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Periodo Lectivo:</label>
              <input class="base-input text-sm py-2 px-3 cursor-not-allowed bg-gray-100" type="text" 
              placeholder="Click para buscar periodos" 
              readonly
              :value="selectedPeriodo ? selectedPeriodo.nombre : ''"/>
            </div>
            <div class="flex flex-col relative">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Jornada:</label>
              <input class="base-input text-sm py-2 px-3" type="text" 
              placeholder="Click para buscar jornadas" 
              readonly 
              @click="visibleJornadaSearch = true"
              :value="selectedJornada ? selectedJornada.nombre : ''"/>
              <div class="absolute inset-0 z-10" v-if="visibleJornadaSearch">
                <BusquedaJornadas 
                  @selected-jornada="setSelectedJornada">
                </BusquedaJornadas>
              </div>
            </div>
            <div class="flex flex-col relative">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Tutor:</label>
              <input class="base-input text-sm py-2 px-3" type="text" 
              placeholder="Click para buscar docentes" 
              readonly 
              @click="visibleDocenteSearch = true"
              :value="selectedDocente ? selectedDocente.primer_nombre + ' ' + selectedDocente.apellido_paterno : ''"/>
              <div class="absolute inset-0 z-10" v-if="visibleDocenteSearch">
                <BusquedaDocentes
                  @selected-docente="setSelectedDocente">
                </BusquedaDocentes>
              </div>
            </div>
            <div class="flex flex-col relative">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Paralelo:</label>
              <input class="base-input text-sm py-2 px-3" type="text" 
              placeholder="Ejl: A, B, etc." maxlength="5" />
            </div>
          </div>
        </section>

        <section class="w-full bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
          <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Estudiantes asignados</p>
          <div class="flex flex-col items-start relative mb-4">
            <label class="text-sm font-medium text-gray-700 mb-1">Agregar estudiante:</label>
            <input class="base-input text-sm py-2 px-3 w-full" type="text" 
            placeholder="Click para buscar estudiantes" 
            readonly
            @click="visibleEstudianteSearch = true"
            :value="selectedEstudiante ? selectedEstudiante.primer_nombre + ' ' + selectedEstudiante.apellido_paterno : ''"/>
            <button class="mt-2 base-button bg-emerald-600 text-white hover:bg-emerald-700 py-1 px-3 text-xs" @click.prevent="addEstudiante(selectedEstudiante)">Agregar</button>
            <div class="absolute inset-0 z-10" v-if="visibleEstudianteSearch">
              <BusquedaEstudiantes 
                @selected-estudiante="setSelectedEstudiante">
              </BusquedaEstudiantes>
            </div>
          </div>
          <div class="overflow-x-auto w-full">
            <table class="table-auto w-full border-collapse border border-gray-300">
              <thead class="bg-gray-100 text-sm">
                <tr>
                  <th class="border border-gray-300 px-4 py-2">Nombre</th>
                  <th class="border border-gray-300 px-4 py-2">Nro cedula</th>
                  <th class="border border-gray-300 px-4 py-2">Correo</th>
                  <th class="border border-gray-300 px-4 py-2">Acciones</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="estudiante in selectedEstudiantes" :key="estudiante.id" class="text-xs text-gray-800">
                  <td class="border border-gray-300 px-4 py-2">{{getFullName(estudiante)}}</td>
                  <td class="border border-gray-300 px-4 py-2">{{ estudiante.cedula }}</td>
                  <td class="border border-gray-300 px-4 py-2">{{ estudiante.correo_electronico }}</td>
                  <td class="border border-gray-300 px-4 py-2">
                    <button class="text-xs text-white bg-red-600 hover:bg-red-700 py-1 px-2 rounded"
                    @click.prevent="removeEstudiante(estudiante.id)">Eliminar</button>
                  </td>
                </tr>
              </tbody>
            </table>
            <p class="text-sm text-gray-600 mt-3" >
              <span class="font-medium">Total de estudiantes:</span> 
              {{ gradoDataForm.nro_estudiantes }}
            </p>
          </div>
        </section>

        <section class="w-full flex justify-end gap-3 px-6 py-3">
          <button class="base-button bg-red-500 text-white hover:bg-red-600 py-1 px-4">Cancelar</button>
          <button class="base-button bg-blue-600 text-white hover:bg-blue-700 py-1 px-4">Guardar</button>
        </section>
      </form>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, computed } from 'vue';
import SideBarView from '../SideBarView.vue';
import BusquedaCursos from '../cursos/BusquedaCursos.vue';
import BusquedaDocentes from '../docentes/BusquedaDocentes.vue';  
import BusquedaJornadas from '../jornadas/BusquedaJornadas.vue';
import BusquedaEstudiantes from '../estudiantes/BusquedaEstudiantes.vue';

const visibleCursoSearch = ref(false);
const visibleDocenteSearch = ref(false);
const visibleJornadaSearch = ref(false);
const visibleEstudianteSearch = ref(false);
const selectedCurso = ref(null);
const selectedPeriodo = ref(null);
const selectedDocente = ref(null)
const selectedJornada = ref(null);
const selectedEstudiante = ref(null);
const selectedEstudiantes = ref([]);

const gradoDataForm = ref({
  curso: null,
  periodo_lectivo: null,
  jornada: null,
  docente: null,
  paralelo: '',
  activo: true,
  nro_estudiantes: 0
});

watch(() => selectedEstudiantes.value, (newEstudiantes) => {
  gradoDataForm.value.nro_estudiantes = newEstudiantes.length;
}, {deep: true});

const setSelectedCurso = (curso) => {
  selectedCurso.value = curso;
  visibleCursoSearch.value = false;
};

const setSelectedPeriodo = () => {
  const periodo = localStorage.getItem('periodoLectivo')
  selectedPeriodo.value =JSON.parse(periodo).currentPeriodo;
};
const setSelectedDocente = (docente) => {
  selectedDocente.value = docente;
  visibleDocenteSearch.value = false;
};

const setSelectedJornada = (jornada) => {
  selectedJornada.value = jornada;
  visibleJornadaSearch.value = false;
};
const setSelectedEstudiante = (estudiante) => {
  selectedEstudiante.value = estudiante;
  visibleEstudianteSearch.value = false;
};

const addEstudiante = () => {
  if (selectedEstudiante.value && !estudianteAdded(selectedEstudiante.value.id)) {
    selectedEstudiantes.value.push(selectedEstudiante.value);
    selectedEstudiante.value = null; 
  }
};

const estudianteAdded = (id) => {
  return selectedEstudiantes.value.some(e => e.id === id);
}

const removeEstudiante = (id) => {
  selectedEstudiantes.value = selectedEstudiantes.value.filter(e => e.id !== id);
};

const getFullName = (estudiante) => {
  return `${estudiante.primer_nombre? estudiante.primer_nombre: ''} 
  ${estudiante.apellido_paterno? estudiante.apellido_paterno: ''}
  ${estudiante.segundo_nombre? estudiante.segundo_nombre: ''}
  ${estudiante.apellido_materno? estudiante.apellido_materno: ''}`.trim();
}; 

const props = defineProps({
  grado: {
    type: Object,
    default: null,
    required: false
  },
  mode: {
    type: String,
    default: 'create',
    required:false
  }
});

onMounted ( () =>{
  setSelectedPeriodo();
})
</script>

<style scoped>
table {
  font-size: 14px;
}
</style>
