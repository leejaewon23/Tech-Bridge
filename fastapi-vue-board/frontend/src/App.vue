<template>
  <div id="app">
    <div class="ambient ambient-one" />
    <div class="ambient ambient-two" />
    <div class="noise-layer" />
    <Navbar />
    <RouterView />
  </div>
</template>

<script setup>
import { RouterView } from 'vue-router'
import Navbar from './components/Navbar.vue'
</script>

<style scoped>
#app {
  position: relative;
  min-height: 100vh;
  overflow: clip;
}

.ambient,
.noise-layer {
  pointer-events: none;
  position: fixed;
  inset: 0;
}

.ambient {
  z-index: -2;
  filter: blur(50px);
}

.ambient-one {
  top: -8rem;
  left: -10rem;
  width: 28rem;
  height: 28rem;
  background: radial-gradient(circle, rgba(198, 146, 109, 0.22), transparent 62%);
  animation: float 14s cubic-bezier(0.16, 1, 0.3, 1) infinite;
}

.ambient-two {
  inset: auto -8rem -10rem auto;
  width: 34rem;
  height: 34rem;
  background: radial-gradient(circle, rgba(143, 113, 86, 0.16), transparent 64%);
  animation: float 18s cubic-bezier(0.16, 1, 0.3, 1) infinite reverse;
}

.noise-layer {
  z-index: -1;
  opacity: 0.045;
  background-image:
    linear-gradient(rgba(58, 40, 24, 0.12) 1px, transparent 1px),
    linear-gradient(90deg, rgba(58, 40, 24, 0.12) 1px, transparent 1px);
  background-size: 140px 140px;
  mask-image: radial-gradient(circle at center, black, transparent 82%);
}

@keyframes float {
  0%,
  100% {
    transform: translate3d(0, 0, 0);
  }

  50% {
    transform: translate3d(0, -18px, 0);
  }
}
</style>
