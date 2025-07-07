<template>
  <div id="notificacion" 
    class="bg-white z-40 px-4 py-3 absolute right-3 top-3 text-sm text-gray-800 shadow-lg rounded-md transition-all duration-200 ease-in-out border-l-4"
    :class="borderClass">
    <span class="text-sm text-gray-600">{{ props.message }}</span>
    <button class="mt-1 bg-gray-300 px-2 py-1 rounded text-gray-600 font-medium hover:text-gray-800 focus:outline-none"
      @click="emit('closeNotification')">
      Ok
    </button>
  </div>
</template>

<script setup>
import { onMounted, computed } from 'vue';

const props = defineProps({
  message: String,
  type: {
    type: String,
    default: "info"
  }
});

const emit = defineEmits(['closeNotification']);

const borderClass = computed(() => {
  switch (props.type) {
    case 'info':
      return 'border-l-blue-500';
    case 'success':
      return 'border-l-green-500';
    case 'warning':
      return 'border-l-amber-500';
    case 'error':
      return 'border-l-red-500';
    default:
      return 'border-l-blue-500';
  }
});

const close = () => {
  setTimeout(() => {
    emit('closeNotification');
  }, 4500);
};

onMounted(() => {
  close();
});
</script>

<style scoped>

</style>