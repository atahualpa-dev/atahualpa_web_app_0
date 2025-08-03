<template>
    <div class="w-full h-full mx-auto p-0 m-0 justify-center">
        <div>
            <SideBarView />
        </div>
        <main id="content"
            class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center z-10">
            <RelacionesList />
        </main>
    </div>
</template>

<script setup>
import SideBarView from '@/components/SideBarView.vue';
import RelacionesList from '@/components/relaciones/RelacionesList.vue';
</script>