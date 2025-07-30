<template>
  <div class="relative overflow-x-auto shadow-md sm:rounded-lg" >
    <div class="inline-block min-w-full py-2 align-middle">
      <div class="overflow-y-auto max-h-[80vh]">
        <table class="min-w-full divide-y divide-gray-200 border border-gray-300">
          <thead class="bg-gray-100">
            <tr>
              <th scope="col" class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">#</th>
              <th scope="col" class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Docente</th>
              <th scope="col" class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Nivel</th>
              <th scope="col" class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Asignatura</th>
              <th v-for="grado in grados" :key="grado.id" scope="col" 
                  class="sticky top-0 z-20 bg-gray-200 px-2 py-2 text-center text-xs font-medium
                  text-gray-700 uppercase tracking-wider border hover:cursor-pointer hover:underline"
                  @click="visibleDetalleHorarioPopup = grado.id">
                {{ `${grado.curso.nombre} ${grado.paralelo}` }}
                <div  class="absolute top-full hover:ring-2 ring-azul-oscuro left-1/2 
                -translate-x-1/2 rounded-lg p-2 bg-blanco border border-gray-300
                hover:shadow-md hover:shadow-azul-oscuro hover:text-azul-oscuro transition-all duration-200 ease-in-out
                flex items-center justify-center gap-1 shadow-xl shadow-black/20"
                  v-if="visibleDetalleHorarioPopup && visibleDetalleHorarioPopup === grado.id">
                  <p class="font-semibold text-base md:text-xs mt-1" @click="abrirHorarioPreview(grado.id)">Ver horario semanal</p>  
                  <button class="text-xl md:text-lg font-bold md:absolute hover:text-red-500 top-0 right-1 cursor-pointer"
                    @click.stop="visibleDetalleHorarioPopup = null">&times;</button>
                </div>
              </th>
              <th scope="col" class="sticky top-0 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Total</th>
            </tr>
          </thead>
          <tbody class="bg-white divide-y divide-gray-200">
            <template v-for="(docente, index) in docentesAgrupados" :key="docente.id">
              <tr v-for="(asig, i) in docente.asignaturas" :key="asig.id" 
                  :class="{'bg-gray-100': i % 2 === 0}">
                <td v-if="i === 0" :rowspan="docente.asignaturas.length" 
                    class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border text-center">
                  {{ index + 1 }}
                </td>
                <td v-if="i === 0" :rowspan="docente.asignaturas.length" 
                    class="px-2 py-2 whitespace-nowrap text-sm text-gray-900 border font-bold ">
                  {{ docente.nombre }}
                </td>
                <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-500 border">
                  {{ asig.nivel }}
                </td>
                <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 font-medium border">
                  {{ asig.nombre }}
                </td>
                <td v-for="grado in grados" :key="grado.id" 
                    class="px-2 py-2 whitespace-nowrap text-sm text-gray-900 text-center border"
                    :class="{'font-medium': asig.grados[grado.id] !== ''}">
                  {{ asig.grados[grado.id] || '' }}
                </td>
                <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 font-semibold text-center border">
                  {{ asig.total }}
                </td>
              </tr>
              <tr class="font-bold text-sm py-2" >
                <td class="flex w-full justify-end items-center" :colspan="grados.length + 5">
                  <span class="bg-emerald-500 font-medium text-white rounded-lg px-2 py-0.5 m-1">Total:</span>
                  <span class="font-medium">{{ docente.totalGeneral }}</span>
                </td>
              </tr>
            </template>
          </tbody>
        </table>
      </div>
    </div>
  </div>

  <div v-if="visiblePreviewHorario" class="fixed inset-0 flex items-center justify-center z-50 bg-black bg-opacity-50 ">
    <HorarioGradoPreview
    :gradoData="gradoData"
    @close="visiblePreviewHorario = false"
    :bloquesHorariosData="bloquesHorariosData">
    </HorarioGradoPreview>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import gradoService from '../services/gradoService.js';
import HorarioGradoPreview from './HorarioGradoPreview.vue';
import bloquesHorariosService from '../services/bloquesHorariosService.js';

const grados = ref([]);
const props = defineProps({
  data: { type: Object, required: true },
  periodoLectivo: { type: Object, required: true }
});
const visibleDetalleHorarioPopup = ref(null);
const visiblePreviewHorario = ref(false);
const gradoData = ref(null);
const bloquesHorariosData = ref(null);

const abrirHorarioPreview = (gradoId) =>{
  gradoData.value = props.data.horarios_por_grado[gradoId];
  visiblePreviewHorario.value = true
}

// Preprocesamiento de datos para estructura más simple
const docentesAgrupados = computed(() => {
  if (!props.data.periodos_docentes_por_grado) return [];
  
  return Object.values(props.data.periodos_docentes_por_grado).map(docente => {
    const asignaturas = [];
    let totalGeneralPeriodos = 0
    Object.values(docente.grados).forEach(grado => {
      grado.asignaturas.forEach(asig => {
        const existente = asignaturas.find(a => a.id === asig.asignatura.id);
        const nivel = grado.detalle_grado.curso.subnivel;
        
        if (existente) {
          existente.grados[grado.detalle_grado.id] = asig.total_periodos;
          existente.total += asig.total_periodos;
        } else {
          asignaturas.push({
            id: asig.asignatura.id,
            nombre: asig.asignatura.nombre,
            nivel: nivel,
            grados: { [grado.detalle_grado.id]: asig.total_periodos },
            total: asig.total_periodos
          });
        }
        totalGeneralPeriodos += asig.total_periodos
      });
    });
    
    return {
      id: docente.docente.id,
      nombre: `${docente.docente.primer_nombre} ${docente.docente.apellido_paterno}`,
      asignaturas: asignaturas,
      totalGeneral: totalGeneralPeriodos
    };
  });
});

onMounted(async () => {
  grados.value = await gradoService.getGradosByPeriodoLectivo(props.periodoLectivo.id);
  bloquesHorariosData.value = await bloquesHorariosService.getBloquesHorarios();
});
</script>

<style scoped>
table {
  font-size: 0.75rem;
  min-width: max-content;
}

@media (max-width: 640px) {
  .overflow-x-auto {
    -webkit-overflow-scrolling: touch; 
    overflow-x: auto;
    display: block;
    width: 100vw;
    margin-left: -1rem;
    margin-right: -1rem;
  }
  
  table {
    display: block;
    white-space: nowrap;
  }
  
  th, td {
    min-width: 80px;
  }
}

.border {
  border: 1px solid #e2e8f0;
}

tr:not(:first-child):hover {
  background-color: #f8fafc;
}

@media (max-width: 640px) {
  thead {
    position: sticky;
    top: 0;
    z-index: 10;
  }
}
</style>