<template>
    <div class="w-full h-full mx-auto p-0 m-0 justify-center">
        <div>
        <SideBarView />
        </div>
    
        <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto">
            <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Registro de planes de estudio
            </h2>

            <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
                <input class="base-input w-full md:w-2/5 border-2 border-gray-400" 
                maxlength="150"
                type="text"
                placeholder="Buscar planes (eg: curso)"
                v-model="search" />
                <router-link :to="{ name: 'form-planes-estudio', query: { mode: 'create' } }">
                    <button class="base-button py-2 text-sm px-3 hover:scale-100" @click="abrirFormularioNuevo">
                    + Nuevo curso
                    </button>
                </router-link>
                
            </section>
        </main>
    </div>
    
</template>
<script setup>
import SideBarView from '../components/SideBarView.vue';
</script>
<style scoped>

</style>