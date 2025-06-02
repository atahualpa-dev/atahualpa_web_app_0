<template>
    <div class="w-full h-full mx-auto m-0 p-0 grid grid-cols-1 md:grid-cols-2">
        <div id="sidebar">
            <SideBarView/>
        </div>
        <div id="content" class="">
            <h1>Hello, I'm the Dashboard</h1>
        </div>
    </div>
</template>
<script setup>
    import SideBarView from '../components/SideBarView.vue'
</script>

