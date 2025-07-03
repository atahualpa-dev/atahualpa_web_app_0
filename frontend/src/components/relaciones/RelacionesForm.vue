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
import relacionesService from '@/services/relaciones';

const props = defineProps({ relacion: Object });
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  nombre: '',
  activo: true,
});

watch(() => props.relacion, (nuevo) => {
  if (nuevo) Object.assign(form, nuevo);
  else {
    form.nombre = '';
    form.activo = true;
  }
}, { immediate: true });

const guardar = async () => {
  if (props.relacion && props.relacion.id) {
    await relacionesService.update(props.relacion.id, form);
  } else {
    await relacionesService.create(form);
  }
  emit('saved');
  emit('close');
};
</script>