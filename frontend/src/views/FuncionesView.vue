<template>
<!-- Vista principal de Funciones, incluye el sidebar y la lista -->
<div class="w-full h-full mx-auto p-0 m-0 justify-center">
<div>
<!-- Sidebar de navegación -->
<SideBarView />
</div>
<main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
<!-- Componente de lista de funciones -->
<FuncionesList />
</main>
</div>
</template>

<script setup>
// Importa el sidebar y la lista de funciones
import SideBarView from '@/components/SideBarView.vue';
import FuncionesList from '@/components/funciones/FuncionesList.vue';
</script>