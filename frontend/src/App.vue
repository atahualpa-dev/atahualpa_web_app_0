<script setup>
  import { useRouter } from 'vue-router'
  const router = useRouter()
  if (!localStorage.getItem('token')) {
    router.push('/login')
  }
</script>
<template class="grid">
  <RouterView />
</template>
<script>
export default {
  name: 'App',
}
</script>
