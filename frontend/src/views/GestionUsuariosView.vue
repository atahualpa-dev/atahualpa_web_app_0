<template>
    <div class="w-full h-full mx-auto m-0 p-0 justify-center">
        <div>
            <SideBarView/>
        </div>
        <div id="content" class="relative md:fixed inset-0 md:ml-[35%] lg:ml-[20%] p-4">
            <section class="base-flex-col items-center md:mt-3 xl:mt-6 px-5 text-sm">
                <h2 class="base-h2 text-center capitalize p-1 md:p-2
                bg-blanco mx-auto w-4/5 lg:w-3/5 rounded-md border-4 border-b-azul-oscuro">Usuarios y accesos al sistema</h2>
                <div class="w-full mt-5 flex flex-wrap justify-center gap-3 lg:gap-5">
                    <input class="md:w-2/5 base-input border-2 border-gray-400" maxlength="150" type="text" placeholder="Buscar usuarios..." />
                    <button class="base-button hover:scale-100">Nuevo usuario</button>
                </div>
                <div id="listado-usuarios">
                    
                </div>
            </section>
        </div>
    </div>
</template>
<script setup>
    import SideBarView from '../components/SideBarView.vue';
    import { useUserStore } from '../stores/userStore.js';
    const userStore = useUserStore();
</script>