<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center">
    <div class="md:fixed">
      <SideBarView />
    </div>

    <div id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center gap-4 md:gap-8">
      <CursosView/>
      <hr class="w-full border-gray-300 border-2" />
      <GradosView/> 
    </div>
    
  </div>
</template>

<script setup>
  import SideBarView from '../components/SideBarView.vue';
  import CursosView from './CursosView.vue';
  import GradosView from './GradosView.vue';
</script>

<style scoped>
</style>