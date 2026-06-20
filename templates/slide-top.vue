<template>
  <header class="fudan-header" aria-label="Fudan University slide header">
    <img class="fudan-logo" src="/fudan-logo.png" alt="Fudan University" />
    <div class="fudan-rule" />
  </header>
</template>

<style scoped>
.fudan-header {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3.25rem;
  padding: 0.7rem 2rem 0.45rem;
  display: flex;
  align-items: center;
  gap: 1rem;
  pointer-events: none;
  z-index: 20;
}

.fudan-logo {
  height: 1.85rem;
  width: auto;
  object-fit: contain;
}

.fudan-rule {
  flex: 1;
  height: 2px;
  background: linear-gradient(90deg, var(--fudan-blue), rgba(0, 64, 152, 0.08));
}
</style>
