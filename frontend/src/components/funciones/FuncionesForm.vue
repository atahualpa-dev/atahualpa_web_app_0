<template>
  <div class="modal">
    <form @submit.prevent="guardar">
      <label>Nombre</label>
      <input v-model="form.nombre" required class="input" />
      <label>Activo</label>
      <input type="checkbox" v-model="form.activo" />
      <div class="mt-2">
        <button type="submit" class="btn btn-primary">Guardar</button>
        <button type="button" @click="$emit('close')" class="btn">Cancelar</button>
      </div>
    </form>
  </div>
</template>

<script setup>
import { reactive, watch } from 'vue';
import funcionesService from '@/services/funciones';

const props = defineProps({ funcion: Object });
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  nombre: '',
  activo: true,
});

watch(() => props.funcion, (nuevo) => {
  if (nuevo) Object.assign(form, nuevo);
  else {
    form.nombre = '';
    form.activo = true;
  }
}, { immediate: true });

const guardar = async () => {
  if (props.funcion && props.funcion.id) {
    await funcionesService.update(props.funcion.id, form);
  } else {
    await funcionesService.create(form);
  }
  emit('saved');
  emit('close');
};
</script>