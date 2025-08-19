<template>
    <div class="w-full h-full mx-auto p-0 justify-center">
        <div>
            <SideBarView/>
        </div>
        <main id="content" class="fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto z-10">
            <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Notificaciones
            </h2>

            <nav class="bg-white w-full mt-4 md:mt-7 max-w-5xl rounded-xl shadow-md border border-gray-200 flex flex-wrap justify-between py-2 px-4">
                <button class="flex items-center gap-2 border-2 border-gray rounded-md px-3 py-1.5 text-sm font-medium text-gray-700 border-b-4
                hover:bg-gray-50 hover:border-amber-400 transition-all duration-200 ease">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                    </svg>
                    Nuevo
                </button>
                <ul class="flex gap-3">
                    <li>
                        <button class="flex items-center gap-2 border-2 border-gray rounded-md px-3 py-1.5 text-sm font-medium text-gray-700 border-b-4
                        hover:bg-gray-50 hover:border-amber-400 transition-all duration-200 ease">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                            </svg>
                            Enviados
                        </button>
                    </li>
                    <li>
                        <button class="flex items-center gap-2 border-2 border-gray rounded-md px-3 py-1.5 text-sm font-medium text-gray-700 border-b-4
                        hover:bg-gray-50 hover:border-amber-400 transition-all duration-200 ease">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4" />
                            </svg>
                            Recibidos
                        </button>
                    </li>
                </ul>
            </nav>
        </main>
    </div>

    <div class="fixed inset-0 z-20 flex items-center justify-center bg-gray-900 bg-opacity-50">
        <FormularioNotificaciones />
    </div>

</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import FormularioNotificaciones from '../components/FormularioNotificaciones.vue';
</script>

<style scoped>
svg {
    transition: all 0.2s ease;
}
button:hover svg {
    transform: scale(1.1);
    stroke: #f59e0b;
}
</style>