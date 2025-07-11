<template>
  <div class="w-full min-h-screen flex flex-col ">
    <div>
      <SideBarView />
    </div>

    <main id="content" class="md:ml-[25%] lg:ml-[20%] p-6">
      <h2
        class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-white mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Formulario de Planes de Estudio
      </h2>

      <form class="flex flex-col items-start" >
        <section id="info-general" class="w-full mt-6 bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
          <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Información general</p>
          <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
            <div class="flex flex-col relative">
              <label class="text-sm font-medium text-gray-700 mb-1">Curso: </label>
              <input class="base-input text-sm py-2 px-3" type="text" 
              placeholder="Click para buscar cursos" 
              readonly
              @click="visibleCursoSearch = true"
              :value="selectedCurso ?  `${selectedCurso.nombre} - ${selectedCurso.subnivel}` : ''"/>
              <div class="absolute inset-0 z-10" v-if="visibleCursoSearch">
                <BusquedaCursos 
                  @selected-curso="setSelectedCurso">
                </BusquedaCursos>
              </div>
            </div>
            <div class="flex flex-col">
              <label class="text-sm font-medium text-gray-700 mb-1">Nro. periodos requeridos:</label>
              <input class="base-input text-sm py-2 px-3" type="number" min="0" placeholder="Ej: 4" />
            </div>
            <div class="flex flex-col">
              <label class="text-sm font-medium text-gray-700 mb-1">Periodos de acompañamiento:</label>
              <input class="base-input text-sm py-2 px-3" type="number" min="0" readonly value="1" />
            </div>
            <div class="flex flex-col" v-if="selectedCurso && selectedCurso.subnivel === 'BGU'">
              <label class="text-sm font-medium text-gray-700 mb-1">Periodos para asignaturas optativas:</label>
              <input class="base-input text-sm py-2 px-3" type="number" min="0" />
            </div>
            <div class="flex flex-col" v-else-if="selectedCurso && selectedCurso.subnivel === 'BT'">
              <label class="text-sm font-medium text-gray-700 mb-1">Periodos para bachillerato técnico:</label>
              <input class="base-input text-sm py-2 px-3" type="number" min="0" />
            </div>
          </div>
        </section>
        <section id="detalle-asignaturas" class="w-full mt-6 bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
          <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Detalle de asignaturas</p>
          <div class="grid grid-cols-1 gap-5 md:grid-cols-3">
            <div class="flex flex-col items-start relative">
              <label class="text-sm font-medium text-gray-700 mb-1">Elegir asignatura: </label>
              <input class="base-input w-full text-sm py-2 px-3" type="text"
              placeholder="Click para buscar asignaturas" 
              readonly
              @click="visibleAsignaturaSearch = true"
              :value="selectedAsignatura ? selectedAsignatura.nombre : ''"/>
              <div class="absolute inset-0 z-10 " v-if="visibleAsignaturaSearch">
                <BusquedaAsignaturas 
                  @selected-asignatura="setSelectedAsignatura"
                  >
                </BusquedaAsignaturas>
              </div>
              <button class="text-white bg-emerald-600 hover:bg-emerald-700 rounded-md text-xs p-1 font-medium mt-2"
              @click.prevent="addAsignatura(selectedAsignatura)">Agregar</button>
            </div>

            <table class=" bg-white shadow-xl rounded-lg col-span-2">
              <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
                <tr>
                  <th class="py-1 px-4">Asignatura</th>
                  <th class="py-1 px-4">Nro de horas</th>
                  <th class="py-1 px-4">Acciones</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="asignatura in selectedAsignaturas" class="mt-2" :key="asignatura.id">
                  <td class="py-1 px-3 text-sm text-gray-700">{{ asignatura.nombre }}</td>
                  <td class="py-1 px-3">
                    <input type="number" 
                    min="0"
                    class="border-2 border-gray-300 rounded py-1 px-2 text-sm text-gray-700 outline-none focus:ring-2 focus:ring-sky-700 focus:border-none"
                    v-model="asignatura.nro_horas">
                  </td>
                  <td class="py-1 px-3">
                    <button class="text-white bg-red-600 hover:bg-red-700 rounded-md text-xs p-1 font-medium"
                    @click.prevent="removeAsignatura(asignatura.id)">Eliminar</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <section class="w-full flex flex-wrap justify-end gap-3 mt-6 px-6 py-5">
          <button class="base-button py-1 px-3 bg-red-500 text-white hover:bg-red-600" type="submit">
            Cancelar
          </button>
          <button class="base-button py-1 px-3 bg-blue-600 text-white" type="submit">
            Guardar
          </button>
        </section>
      </form>
    </main>
  </div>
</template>

<script setup>
import SideBarView from '../SideBarView.vue';
import {ref} from 'vue';
const visibleCursoSearch = ref(false);
const visibleAsignaturaSearch = ref(false);
const selectedCurso = ref(null);
const selectedAsignatura = ref(null);
const selectedAsignaturas = ref([]);
import BusquedaCursos from '../cursos/BusquedaCursos.vue';
import BusquedaAsignaturas from '../asignaturas/BusquedaAsignaturas.vue';

const setSelectedCurso = (curso) => {
  visibleCursoSearch.value = false;
  if(!curso ) return;
  selectedCurso.value = curso;
}
const setSelectedAsignatura = (asignatura) => {
  visibleAsignaturaSearch.value = false;
  if(!asignatura ) return;
  selectedAsignatura.value = asignatura;
}

const addAsignatura = (asignatura) =>{
  if(asignatura && !asignaturaAdded(asignatura.id)){
    const a = {
      ...asignatura,
      nro_horas : null
    }
    selectedAsignaturas.value.push(a);
    console.log(selectedAsignaturas.value);
  };
  selectedAsignatura.value = null;
}

const asignaturaAdded = (id) =>{
  return selectedAsignaturas.value.some((a) => a.id === id);
}

const removeAsignatura = (id) => {
  selectedAsignaturas.value = selectedAsignaturas.value.filter((a) => a.id !== id);
}


</script>

<style scoped></style>
