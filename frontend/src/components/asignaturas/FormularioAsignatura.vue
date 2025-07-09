<template>
  <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
    <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
      <h3 class="text-lg font-semibold">
        {{ props.mode === 'update' ? 'Editar Asignatura' : 'Crear Asignatura' }}
      </h3>
      <button @click="closeForm" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
    </div>

    <form class="space-y-4 p-6" @submit.prevent="showConfirmationView" @keydown.enter.prevent>
      <div>
        <label class="block text-sm font-medium obligatorio">Nombre</label>
        <input class="base-input w-full" v-model="dataForm.nombre" maxlength="60" required />
        <span v-if="nombreExists" class="text-red-500 text-xs">Este nombre ya existe</span>
      </div>

      <div>
        <label class="block text-sm font-medium">¿Es Optativa?</label>
        <input type="checkbox" v-model="dataForm.es_optativa" />
      </div>

      <div>
        <label class="block text-sm font-medium">¿Es Acompañamiento?</label>
        <input type="checkbox" v-model="dataForm.es_acompanamiento" />
      </div>

      <div>
        <label class="block text-sm font-medium">¿Activo?</label>
        <input type="checkbox" v-model="dataForm.activo" />
      </div>

      <div class="flex justify-end gap-2 pt-4">
        <button type="button" class="base-button py-1 px-3 bg-red-500 text-white hover:bg-red-600" @click="closeForm">
          Cancelar
        </button>
        <button type="submit" class="base-button py-1 px-3 bg-blue-600 text-white" :disabled="isSaveButtonDisabled">
          {{ props.mode === 'update' ? 'Guardar Cambios' : 'Crear Asignatura' }}
        </button>
      </div>
    </form>

    <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <VentanaConfirmacion
        :message="confirmationMessage"
        @response="handleConfirmationResponse">
      </VentanaConfirmacion>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, computed, onMounted } from 'vue';
import asignaturaService from '../../services/asignaturaService';
import VentanaConfirmacion from '../VentanaConfirmacion.vue';

const props = defineProps({
  mode: {
    type: String,
    default: 'create',
    required: true,
  },
  visibleForm: Boolean,
  asignaturaData: {
    type: Object,
    default: null,
    required: false,
  },
});

const emit = defineEmits(['success', 'shouldReload']);

const closeForm = (shouldReload, success) => {
  clearForm();
  emit('success', success);
  if (shouldReload === true) {
    emit('shouldReload', shouldReload);
  }
};

const dataForm = ref({
  nombre: '',
  es_optativa: false,
  es_acompanamiento: false,
  activo: true,
});

const nombreExists = ref(false);
const visibleConfirmationView = ref(false);
const confirmationMessage = ref('');

onMounted(() => {
  if (props.asignaturaData && props.mode === 'update') {
    dataForm.value = {
      nombre: props.asignaturaData.nombre,
      es_optativa: props.asignaturaData.es_optativa,
      es_acompanamiento: props.asignaturaData.es_acompanamiento,
      activo: props.asignaturaData.activo,
    };
  }
});

const clearForm = () => {
  dataForm.value = {
    nombre: '',
    es_optativa: false,
    es_acompanamiento: false,
    activo: true,
  };
  confirmationMessage.value = '';
};

watch(() => dataForm.value.nombre, (newValue) => {
  if (!newValue.trim()) {
    nombreExists.value = false;
    return;
  }
  setTimeout(async () => {
    const result = await asignaturaService.existsAsignatura(newValue, props.asignaturaData?.id);
    nombreExists.value = result;
  }, 900);
});

const isSaveButtonDisabled = computed(() => {
  return (
    nombreExists.value ||
    !dataForm.value.nombre
  );
});

const showConfirmationView = () => {
  confirmationMessage.value =
    props.mode === 'create' ? '¿Desea crear la asignatura?' : '¿Desea guardar los cambios?';
  visibleConfirmationView.value = true;
};

const handleConfirmationResponse = (response) => {
  visibleConfirmationView.value = false;
  if (response === false) return;
  saveData();
};

const saveData = async () => {
  let result = false;
  switch (props.mode) {
    case 'create':
      result = await asignaturaService.createAsignatura(dataForm.value);
      break;
    case 'update':
      result = await asignaturaService.updateAsignatura(props.asignaturaData.id, dataForm.value);
      break;
  }
  const shouldReload = result === true ? true : false;
  closeForm(shouldReload, result);
};
</script>

<style scoped>
</style>
