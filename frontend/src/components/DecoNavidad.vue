<script setup>
import { esNavidad } from '../navidad'

const activo = esNavidad
const sinMovimiento = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

// Cada copo: posición horizontal, tamaño, retraso, duración de caída y vaivén lateral
const copos = Array.from({ length: 28 }, (_, i) => ({
  izquierda: (i * 11 + ((i * 7) % 13)) % 100,
  tam: 5 + ((i * 7) % 11),
  retraso: -((i * 4.3) % 18),
  duracion: 12 + ((i * 5) % 10),
  deriva: 18 + ((i * 9) % 34),
}))
</script>

<template>
  <div v-if="activo && !sinMovimiento" class="nieve" aria-hidden="true">
    <span
      v-for="(c, i) in copos"
      :key="i"
      class="copo"
      :style="{
        left: `${c.izquierda}%`,
        width: `${c.tam}px`,
        height: `${c.tam}px`,
        '--deriva': `${c.deriva}px`,
        animationDelay: `${c.retraso}s`,
        animationDuration: `${c.duracion}s`,
      }"
    />
  </div>
</template>

<style scoped>
/* Nieve: copos que caen despacio por toda la pantalla, por encima de todo pero sin tapar clics */
.nieve {
  position: fixed;
  inset: 0;
  z-index: 55;
  overflow: hidden;
  pointer-events: none;
}

.copo {
  position: absolute;
  top: -5vh;
  border-radius: 50%;
  background: #fff;
  opacity: 0;
  filter: drop-shadow(0 0 3px rgb(255 255 255 / 0.5));
  animation-name: caer;
  animation-timing-function: linear;
  animation-iteration-count: infinite;
}

@keyframes caer {
  0% {
    opacity: 0;
    transform: translate(0, 0);
  }
  6% {
    opacity: 0.85;
  }
  25% {
    transform: translate(var(--deriva), 27vh);
  }
  50% {
    transform: translate(0, 55vh);
  }
  75% {
    transform: translate(var(--deriva), 82vh);
  }
  94% {
    opacity: 0.85;
  }
  100% {
    opacity: 0;
    transform: translate(0, 112vh);
  }
}

@media (prefers-reduced-motion: reduce) {
  .nieve {
    display: none;
  }
}
</style>
