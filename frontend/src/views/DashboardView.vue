<template>
    <div class="w-full h-full mx-auto m-0 p-0  justify-center">
        <div>
            <SideBarView/>
        </div>
        <div id="content" class="relative md:fixed inset-0 md:ml-[35%] lg:ml-[20%] p-4">
            <h1 class="base-h2 text-center md:mt-5 xl:mt-8">Bienvenido,{{userStore.username}} </h1>
        </div>
    </div>
</template>
<script setup>
    import SideBarView from '../components/SideBarView.vue';
    import { useUserStore } from '../stores/userStore.js';
    const userStore = useUserStore();

</script>

