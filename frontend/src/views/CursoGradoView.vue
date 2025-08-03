<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center bg-white-200">
    <div class="md:fixed w-full"
     :class="currentView === 'grados'? 'z-30': 'z-50'">
      <SideBarView />
    </div>

    <div
      id="content"
      class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center gap-5 z-10"
    >
      <nav class="bg-white w-full max-w-5xl rounded-xl shadow-md border border-gray-200">
        <ul class="flex gap-4 px-4 py-2">
          <li>
            <button
              :class="[
                'px-4 py-2 text-sm border-2 border-b-4 rounded-md font-medium transition-all duration-200',
                currentView === 'cursos'
                  ? ' border-b-amber-400 shadow-md'
                  : 'text-gray-700 hover:border-amber-400'
              ]"
              @click="currentView = 'cursos'"
            >
              Cursos
            </button>
          </li>
          <li>
            <button
              :class="[
                'px-4 py-2 text-sm border-2 border-b-4 rounded-md font-medium transition-all duration-200',
                currentView === 'grados'
                  ? ' border-b-amber-400 shadow-md'
                  : 'text-gray-700 hover:border-amber-400'
              ]"
              @click="currentView = 'grados'"
            >
              Paralelos
            </button>
          </li>
        </ul>
      </nav>

      <section class="w-full">
        <CursosView v-if="currentView === 'cursos'" />
        <GradosView v-if="currentView === 'grados'" />
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import CursosView from './CursosView.vue';
import GradosView from './GradosView.vue';

const currentView = ref('cursos');
</script>

<style scoped>
</style>
