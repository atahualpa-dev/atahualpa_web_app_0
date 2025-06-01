<script setup>
  import { useRouter } from 'vue-router'
  const router = useRouter()
  router.push('/login')
</script>
<template>
  <RouterView/>
</template>
<script>
  export default {
    name: 'App',
  }
</script>

