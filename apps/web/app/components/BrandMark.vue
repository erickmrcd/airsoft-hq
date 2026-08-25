<script setup lang="ts">
withDefaults(defineProps<{ compact?: boolean }>(), { compact: false })
</script>

<template>
  <BrandLogo :size="compact ? 'small' : 'medium'" />
</template>
