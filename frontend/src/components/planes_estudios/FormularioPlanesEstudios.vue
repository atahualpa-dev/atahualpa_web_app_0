<template>
  <div class="w-full min-h-screen flex flex-col ">
    <div>
      <SideBarView />
    </div>

    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] overflow-y-auto flex flex-col items-center">
      <h2
        class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-white mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Formulario de Planes de Estudio
      </h2>

      <form class="flex flex-col items-start w-full px-4 md:px-6"  @submit.prevent="showConfirmationView" @keydown.enter.prevent>
        <!-- Mensaje de confirmación -->
        <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="mb-4 px-4 py-2 rounded text-center font-semibold w-full">
          {{ mensaje }}
        </div>
        <section id="info-general" class="w-full mt-6 bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
          <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Información general</p>
          <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
            <div class="flex flex-col relative">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Curso: </label>
              <input class="base-input text-sm py-2 px-3 disabled:cursor-not-allowed disabled:bg-gray-200" type="text" 
              placeholder="Click para buscar cursos" 
              readonly
              :disabled="props.mode === 'update'"
              @click="visibleCursoSearch = true"
              :value="selectedCurso ?  `${selectedCurso.nombre} - ${selectedCurso.subnivel}` : ''"/>
              <div class="absolute inset-0 z-10" v-if="visibleCursoSearch">
                <BusquedaCursos 
                  @selected-curso="setSelectedCurso"
                  :extraFilters="{ exclude_with_plan: true }">
                </BusquedaCursos>
              </div>
            </div>
            <div class="flex flex-col">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Nro. periodos requeridos:</label>
              <span class="text-xs text-red-500 font-medium" 
                v-if="dataFormPlanEstudio.periodos_pedagogicos_requeridos &&
                  !verifyNumberField(dataFormPlanEstudio.periodos_pedagogicos_requeridos)"
                >(Nro no válido)
              </span>
              <input class="base-input text-sm py-2 px-3" type="number" min="0"  placeholder="Ej: 4" v-model="dataFormPlanEstudio.periodos_pedagogicos_requeridos" />
            </div>
            <div class="flex flex-col" v-if="selectedCurso && selectedCurso.subnivel === 'BGU'">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Periodos para asignaturas optativas:</label>
              <span class="text-xs text-red-500 font-medium" 
                v-if="dataFormPlanEstudio.periodos_asignaturas_optativas&&
                  !verifyNumberField(dataFormPlanEstudio.periodos_asignaturas_optativas)"
                >(Nro no válido)
              </span>
              <input class="base-input text-sm py-2 px-3" type="number" min="0"  v-model="dataFormPlanEstudio.periodos_asignaturas_optativas"/>
            </div>
            <div class="flex flex-col" v-else-if="selectedCurso && selectedCurso.subnivel === 'BT'">
              <label class="text-sm font-medium text-gray-700 mb-1 obligatorio">Periodos para bachillerato técnico:</label>
              <span class="text-xs text-red-500 font-medium" 
                v-if="dataFormPlanEstudio.periodos_bachillerato_tecnico &&
                  !verifyNumberField(dataFormPlanEstudio.periodos_bachillerato_tecnico)"
                >(Nro no válido)
              </span>
              <input class="base-input text-sm py-2 px-3" type="number" min="0" v-model="dataFormPlanEstudio.periodos_bachillerato_tecnico" />
            </div>
          </div>
        </section>
        <section id="detalle-asignaturas" class="w-full mt-6 bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
          <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Detalle de asignaturas</p>
          <div class="grid grid-cols-1 gap-5 md:grid-cols-3">
            <div class="flex flex-col items-start relative">
              <label class="text-sm font-medium text-gray-700 mb-1">Elegir asignatura: </label>
              <input class="base-input w-full text-sm py-2 px-3 disabled:cursor-not-allowed disabled:bg-gray-200" type="text"
              placeholder="Click para buscar asignaturas" 
              readonly
              @click="visibleAsignaturaSearch = true"
              :value="selectedAsignatura ? selectedAsignatura.nombre : ''"
              :disabled="!selectedCurso"/>
              <div class="absolute inset-0 z-10 " v-if="visibleAsignaturaSearch">
                <BusquedaAsignaturas 
                  @selected-asignatura="setSelectedAsignatura"
                  :extra-filters="asignaturaExtraFilters">
                </BusquedaAsignaturas>
              </div>
              <button class="text-white bg-emerald-600 hover:bg-emerald-700 rounded-md text-xs p-1 font-medium mt-2"
              @click.prevent="addAsignatura(selectedAsignatura)">Agregar</button>
            </div>
            <div class="col-span-1 md:col-span-2 flex flex-col items-center gap-2">
              <span class="text-xs font-medium text-red-500" v-if="selectedAsignaturas.length > 0 && !verifySelectedAsignaturas()">Datos de tabla inválidos/incompletos</span>
              <span class="text-xs text-red-500 font-medium"  
                v-if="dataFormPlanEstudio.periodos_pedagogicos_requeridos && !verifyPeriodos()"
                >Error de consistencia de horas
              </span>
              <table class=" bg-white shadow-xl rounded-lg w-full">
                <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
                  <tr>
                    <th class="py-1 px-4">Asignatura</th>
                    <th class="py-1 px-4">Nro de horas</th>
                    <th class="py-1 px-4">Acciones</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="asignatura in selectedAsignaturas" class="mt-2 block md:table-row mb-2 md:mb-0 align-top" :key="asignatura.id">
                    <td class="py-2 px-3 text-sm text-gray-700" data-label="Asignatura">{{ asignatura.nombre }}</td>
                    <td class="py-2 px-3 text-sm text-gray-700" data-label="Nro de horas">
                      <input type="number" 
                      min="0"
                      class="border-2 border-gray-300 rounded py-1 w-full px-2 text-sm text-gray-700 outline-none focus:ring focus:ring-sky-700 focus:border-none"
                      v-model="asignatura.nro_horas">
                    </td>
                    <td class="py-2 px-3 text-sm text-gray-700" data-label="Acciones">
                      <button class="text-white bg-red-600 hover:bg-red-700 rounded-md text-xs p-1 font-medium"
                      @click.prevent="removeAsignatura(asignatura.id)">Eliminar</button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </section>

        <section class="w-full flex flex-wrap justify-end gap-3 mt-6 px-6 py-5">
          <button class="base-button py-1 px-3 bg-red-500 text-white hover:bg-red-600" type="submit" @click.prevent = "closeForm">
            Cancelar
          </button>
          <button class="base-button py-1 px-3 bg-blue-600 text-white" type="submit" :disabled="isSaveButtonDisabled">
            {{ props.mode === 'update' ? 'Guardar Cambios' : 'Crear Plan' }}
          </button>
        </section>
      </form>
    </main>
    <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
        <VentanaConfirmacion
          :message="confirmationMessage"
          @response="handleConfirmationResponse"/>
    </div>
    <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
      <Notificacion :message="notificationMessage" :type="notificationType" @close-notification="visibleNotification = false" />
    </div>
  </div>
</template>

<script setup>
import SideBarView from '../SideBarView.vue';
import {ref, computed, onMounted} from 'vue';
const visibleCursoSearch = ref(false);
const visibleAsignaturaSearch = ref(false);
const visibleConfirmationView = ref(false);
const confirmationMessage = ref('');
const selectedCurso = ref(null);
const selectedAsignatura = ref(null);
const selectedAsignaturas = ref([]);
const notificationMessage = ref('');
const notificationType = ref('');
const visibleNotification = ref(false);
import BusquedaCursos from '../cursos/BusquedaCursos.vue';
import BusquedaAsignaturas from '../asignaturas/BusquedaAsignaturas.vue';
import VentanaConfirmacion from '../VentanaConfirmacion.vue';
import planEstudioService from '../../services/planEstudioService';
import detallePlanEstudioService from '../../services/detallePlanEstudioService';
import Notificacion from '../Notificacion.vue';
import router from '../../router/index';

const mensaje = ref('');
const exito = ref(true);

const props = defineProps({
  mode: {
    type: String,
    default: 'create',
  },
  id: {
    type: Number,
    default: null,
    required: false,
  },
});

onMounted(async () =>{
  if(props.mode === 'update'){
    const plan = await planEstudioService.getPlanEstudioById(props.id);
    setSelectedCurso(plan.curso_detalle);
    dataFormPlanEstudio.value = {
      curso: plan.curso_detalle.id,
      periodos_pedagogicos_requeridos: plan.periodos_pedagogicos_requeridos,
      periodos_acompanamiento: plan.periodos_acompanamiento,
      periodos_asignaturas_optativas: plan.periodos_asignaturas_optativas,
      periodos_bachillerato_tecnico: plan.periodos_bachillerato_tecnico,
    }
    selectedAsignaturas.value = plan.plan_estudio_detalle.map(detalle => ({
      id: detalle.asignatura.id,
      nombre: detalle.asignatura.nombre,
      nro_horas: detalle.nro_periodos,
      es_optativa: detalle.asignatura.es_optativa,
      es_tecnica: detalle.asignatura.es_tecnica,
    }));
  }
  mensaje.value = '';
  exito.value = true;
});

const closeForm = () => {
    router.push({name: 'planes'});
};

const dataFormPlanEstudio = ref({
  curso: null,
  periodos_pedagogicos_requeridos: null,
  periodos_acompanamiento: 1,
  periodos_asignaturas_optativas: 0,  
  periodos_bachillerato_tecnico: 0,
  activo: true,
});

const asignaturaExtraFilters = ref({
  exclude_optativas: false,
  exclude_tecnicas: false,
});

const setSelectedCurso = (curso) => {
  visibleCursoSearch.value = false;
  visibleAsignaturaSearch.value = false;
  if(!curso ) return;
  dataFormPlanEstudio.value.curso = curso.id;
  selectedCurso.value = curso;

  switch (curso.subnivel) {
    case 'BGU':
      asignaturaExtraFilters.value.exclude_optativas = false;
      asignaturaExtraFilters.value.exclude_tecnicas = true;
      break;
    case 'BT':
      asignaturaExtraFilters.value.exclude_optativas = true;
      asignaturaExtraFilters.value.exclude_tecnicas = false;
      break;
    default:
      asignaturaExtraFilters.value.exclude_optativas = true;
      asignaturaExtraFilters.value.exclude_tecnicas = true;
      break;
  }
  selectedAsignaturas.value = [];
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
  };
  selectedAsignatura.value = null;
}

const asignaturaAdded = (id) =>{
  return selectedAsignaturas.value.some((a) => a.id === id);
}

const removeAsignatura = (id) => {
  selectedAsignaturas.value = selectedAsignaturas.value.filter((a) => a.id !== id);
}

const verifySelectedAsignaturas = () =>{
  let result = !selectedAsignaturas.value.some(
    asignatura => !asignatura.nro_horas 
    || !verifyNumberField(asignatura.nro_horas)
  );
  return result;
}

const verifyPeriodos = () =>{
  const periodos_pedagogicos_requeridos = dataFormPlanEstudio.value.periodos_pedagogicos_requeridos;
  const periodos_bachillerato_tecnico = dataFormPlanEstudio.value.periodos_bachillerato_tecnico;
  const periodos_asignaturas_optativas = dataFormPlanEstudio.value.periodos_asignaturas_optativas;
  const subnivel = selectedCurso.value ? selectedCurso.value.subnivel : null;
  let total = 0;
  let totalPeriodosBachillerato = 0;
  let totalPeriodosOptativas = 0;

  selectedAsignaturas.value.forEach((asignatura) => {
    total += asignatura.nro_horas;
    if (asignatura.es_tecnica) {
      totalPeriodosBachillerato += asignatura.nro_horas;
    } else if (asignatura.es_optativa) {
      totalPeriodosOptativas += asignatura.nro_horas;
    }
  });
  return total === periodos_pedagogicos_requeridos &&
    ((subnivel === 'BT' && totalPeriodosBachillerato === periodos_bachillerato_tecnico) ||
    (subnivel === 'BGU' && totalPeriodosOptativas === periodos_asignaturas_optativas) ||
    (subnivel === 'EGB'));
}

const verifyNumberField = (value) => {
  if (!value) return false;
  if(value <= 0) return false;
  return value % 1 === 0;
}

const isSaveButtonDisabled = computed(() => {
  const periodos_pedagogicos_requeridos = dataFormPlanEstudio.value.periodos_pedagogicos_requeridos;
  const periodos_bachillerato_tecnico = dataFormPlanEstudio.value.periodos_bachillerato_tecnico;
  const periodos_asignaturas_optativas = dataFormPlanEstudio.value.periodos_asignaturas_optativas;
  const subnivel = selectedCurso.value ? selectedCurso.value.subnivel : null;

  return (
    !selectedCurso.value ||
    selectedAsignaturas.value.length === 0 ||
    !verifyNumberField(periodos_pedagogicos_requeridos) ||
    (subnivel === 'BT' && (!verifyNumberField(periodos_bachillerato_tecnico))) ||
    (subnivel === 'BGU' && ( !verifyNumberField(periodos_asignaturas_optativas))) ||
    !verifySelectedAsignaturas() ||
    !verifyPeriodos()
  );
});

const showConfirmationView = () => {
  confirmationMessage.value =
    props.mode === 'create' ? '¿Desea crear el plan de estudio?' : '¿Desea guardar los cambios?';
  visibleConfirmationView.value = true;
};

const handleConfirmationResponse = (response) => {
  visibleConfirmationView.value = false;
  if (response === false) return;
  saveData();
};

const handleNotification = (result) => {
  visibleNotification.value = true;
  if (result) {
    notificationType.value = 'success';
    notificationMessage.value =  'Datos guardados correctamente';
  } else if(result === false) {
    notificationType.value = 'error';
    notificationMessage.value = 'Error al guardar los datos';
  }else{
    visibleNotification.value = false;
  }
}

const saveData = async () =>{
  let planEstudioResult = null;
  let detallePlanEstudioResult = false;
  try {
    switch (props.mode) {
      case 'create':
        planEstudioResult = await planEstudioService.createPlanEstudio(dataFormPlanEstudio.value);
        if (!planEstudioResult.success) throw new Error(planEstudioResult.message || 'Error al crear el plan de estudio.');
        detallePlanEstudioResult = await saveDetallesPlanEstudio(planEstudioResult);
        mensaje.value = 'Plan de estudio creado correctamente.';
        break;
      case 'update':
        if (!props.id) throw new Error('ID de plan de estudio no válido.');
        planEstudioResult = await planEstudioService.updatePlanEstudio(props.id, dataFormPlanEstudio.value);
        if (!planEstudioResult.success) throw new Error(planEstudioResult.message || 'Error al actualizar el plan de estudio.');
        await detallePlanEstudioService.deleteDetallesByPlan(props.id);
        detallePlanEstudioResult = await saveDetallesPlanEstudio(planEstudioResult);
        mensaje.value = 'Plan de estudio actualizado correctamente.';
        break;
    }
    exito.value = true;
    handleNotification(planEstudioResult && detallePlanEstudioResult);
    setTimeout(() => {
      mensaje.value = '';
      closeForm();
    }, 1200);
  } catch (e) {
    mensaje.value = e?.message || 'Ocurrió un error al guardar el plan de estudio.';
    exito.value = false;
    setTimeout(() => mensaje.value = '', 2500);
  }
}

const saveDetallesPlanEstudio = async (planEstudioResult) =>{
  if (selectedAsignaturas.value.length === 0) return false;
  try{
    const detalles = selectedAsignaturas.value.map(asignatura => ({
      plan_estudio: planEstudioResult.plan.id,
      asignatura: asignatura.id,
      nro_periodos: asignatura.nro_horas,
    }));
    detalles.forEach(async detalle => {
      await detallePlanEstudioService.createDetallePlanEstudio(detalle);
    });
    return true;
  }catch (error) {
    console.error("Error al guardar detalles del plan de estudio:", error);
    return false;
  }
}

</script>

<style scoped>
@media (max-width: 1024px) {
  table, tbody, td, tr {
    display: block;
  }
  td {
    padding: 8px 4px;
  }
  td[data-label]::before {
    content: attr(data-label);
    font-weight: bold;
    display: block;
    margin-bottom: 0.25rem;
  }
  th {
    display: none;
  }
}
</style>
