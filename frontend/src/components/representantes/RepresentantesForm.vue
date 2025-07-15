<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg w-full max-w-lg p-8 relative"
         style="max-height: 90vh; display: flex; flex-direction: column;">
      <button
        class="absolute top-4 right-4 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <h2 class="text-xl font-bold mb-6">{{ form.id ? 'Editar' : 'Nuevo' }} Representante</h2>
      <div v-if="mensaje.text" :class="mensaje.exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="mb-4 px-4 py-2 rounded text-center font-semibold">
        {{ mensaje.text }}
      </div>
      <div style="overflow-y: auto; flex: 1;">
        <form @submit.prevent="guardar" class="space-y-4">
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-semibold mb-1">Cédula*</label>
              <input v-model="form.cedula" required class="input-form" />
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
              <label class="block text-sm font-semibold mb-1">Dirección</label>
              <input v-model="form.direccion" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Correo Electrónico</label>
              <input v-model="form.correo_electronico" type="email" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Teléfono</label>
              <input v-model="form.telefono" class="input-form" />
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
          <div class="flex justify-end gap-2 mt-6">
            <button type="button" @click="$emit('close')" class="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition">Cancelar</button>
            <button type="submit" class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition">Guardar</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, watch } from 'vue';
import representantesService from '@/services/representantes';

const props = defineProps({ representante: Object });
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  id: null,
  cedula: '',
  primer_nombre: '',
  segundo_nombre: '',
  apellido_paterno: '',
  apellido_materno: '',
  direccion: '',
  correo_electronico: '',
  telefono: '',
  activo: true,
});

const mensaje = reactive({ text: '', exito: true });

watch(() => props.representante, (nuevo) => {
  if (nuevo) Object.assign(form, nuevo);
  else {
    form.id = null;
    form.cedula = '';
    form.primer_nombre = '';
    form.segundo_nombre = '';
    form.apellido_paterno = '';
    form.apellido_materno = '';
    form.direccion = '';
    form.correo_electronico = '';
    form.telefono = '';
    form.activo = true;
  }
}, { immediate: true });

const guardar = async () => {
  try {
    if (form.id) {
      await representantesService.update(form.id, form);
      mensaje.text = 'Representante actualizado correctamente.';
    } else {
      await representantesService.create(form);
      mensaje.text = 'Representante creado correctamente.';
    }
    mensaje.exito = true;
    emit('saved');
    setTimeout(() => {
      mensaje.text = '';
      emit('close');
    }, 1200);
  } catch (e) {
    mensaje.text = 'Ocurrió un error al guardar el representante.';
    mensaje.exito = false;
    setTimeout(() => mensaje.text = '', 2500);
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
</script>

<style scoped>
.input-form {
  @apply w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-200 transition;
}
</style>