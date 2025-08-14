<template>
  <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-md max-h-[90vh] overflow-y-auto">
    <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
      <h3 class="text-lg font-semibold">
        {{ props.mode === 'update' ? 'Editar Curso' : 'Crear Curso' }}
      </h3>
      <button @click="closeForm" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
    </div>

    <form class="space-y-4 p-6" @submit.prevent="showConfirmationView" @keydown.enter.prevent>
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="mb-4 px-4 py-2 rounded text-center font-semibold">
        {{ mensaje }}
      </div>
      <div>
        <label class="block text-sm font-medium obligatorio">Nombre</label>
        <input class="base-input w-full" v-model="dataForm.nombre" maxlength="60" required />
        <span v-if="nombreExists" class="text-red-500 text-xs">Este nombre ya existe</span>
      </div>

      <div>
        <label class="block text-sm font-medium">Subnivel</label>
        <select class="base-input w-full" v-model="dataForm.subnivel">
          <option disabled value="">Ninguno</option>
          <option value="EGB">EGB</option>
          <option value="BGU">BGU</option>
          <option value="BT">BT</option>
        </select>
      </div>
      
      <div class="flex justify-end gap-2 pt-4">
        <button type="button" class="base-button py-1 px-3 bg-red-500 text-white hover:bg-red-600" @click="closeForm">
          Cancelar
        </button>
        <button type="submit" class="base-button py-1 px-3 bg-blue-600 text-white" :disabled="isSaveButtonDisabled">
          {{ props.mode === 'update' ? 'Guardar Cambios' : 'Crear Curso' }}
        </button>
      </div>
    </form>

    <Teleport to="body">
      <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-[10002]">
        <VentanaConfirmacion
          :message="confirmationMessage"
          @response="handleConfirmationResponse">
        </VentanaConfirmacion>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, watch, computed, onMounted } from 'vue';
import cursoService from '../../services/cursoService';
import VentanaConfirmacion from '../VentanaConfirmacion.vue';

const props = defineProps({
  mode: {
    type: String,
    default: 'create',
    required: true,
  },
  visibleForm: Boolean,
  cursoData: {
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
  subnivel: '',
  activo: true,
});

const nombreExists = ref(false);
const visibleConfirmationView = ref(false);
const confirmationMessage = ref('');
const mensaje = ref('');
const exito = ref(true);

onMounted(() => {
  if (props.cursoData && props.mode === 'update') {
    dataForm.value = {
      nombre: props.cursoData.nombre,
      subnivel: props.cursoData.subnivel,
      activo: props.cursoData.activo,
    };
  }
  mensaje.value = '';
  exito.value = true;
});

const clearForm = () => {
  dataForm.value = {
    nombre: '',
    subnivel: '',
    activo: true,
  };
  confirmationMessage.value = '';
  mensaje.value = '';
  exito.value = true;
};

watch(() => dataForm.value.nombre, (newValue) => {
  if (!newValue.trim()) {
    nombreExists.value = false;
    return;
  }
  setTimeout(async () => {
    const result = await cursoService.existsCurso(newValue, props.cursoData?.id);
    nombreExists.value = result;
  }, 900);
});

const isSaveButtonDisabled = computed(() => {
  return (
    nombreExists.value ||
    !dataForm.value.nombre || !dataForm.value.subnivel
  );
});

const showConfirmationView = () => {
  confirmationMessage.value =
    props.mode === 'create' ? '¿Desea crear el curso?' : '¿Desea guardar los cambios?';
  visibleConfirmationView.value = true;
};

const handleConfirmationResponse = (response) => {
  visibleConfirmationView.value = false;
  if (response === false) return;
  saveData();
};

const saveData = async () => {
  let result = false;
  try {
    switch (props.mode) {
      case 'create':
        result = await cursoService.createCurso(dataForm.value);
        mensaje.value = 'Curso creado correctamente.';
        break;
      case 'update':
        result = await cursoService.updateCurso(props.cursoData.id, dataForm.value);
        mensaje.value = 'Curso actualizado correctamente.';
        break;
    }
    exito.value = true;
    const shouldReload = result === true ? true : false;
    emit('success', result);
    if (shouldReload) emit('shouldReload', shouldReload);
    setTimeout(() => {
      mensaje.value = '';
      closeForm(shouldReload, result);
    }, 1200);
  } catch (e) {
    mensaje.value = e?.message || 'Ocurrió un error al guardar el curso.';
    exito.value = false;
    setTimeout(() => mensaje.value = '', 2500);
  }
};
</script>

<style scoped>
</style>
