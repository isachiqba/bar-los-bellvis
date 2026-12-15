<script setup>
// Guirnalda de Navidad para el borde superior de la portada: una rama combada con lucecitas
// que titilan y, en las esquinas, bolas de Navidad colgando de hilos.

const ANCHO = 200 // ancho del tramo que se repite
const curva = (y0, combado) => (x) => {
  // Parábola entre (0, y0) y (ANCHO, y0) con su punto más bajo en el centro
  const t = x / ANCHO
  return y0 + 4 * combado * t * (1 - t)
}
const rama = curva(8, 28)
const curvaRama = `M0 ${rama(0)}Q${ANCHO / 2} ${(2 * rama(ANCHO / 2) - rama(0)).toFixed(1)} ${ANCHO} ${rama(0)}`

// Bombillas repartidas a lo largo de la rama, con colores alternos y un titileo con su propio ritmo
const colores = ['rojo', 'dorado', 'verde']
const bombillas = []
for (let x = 14; x < ANCHO - 6; x += 19) {
  bombillas.push({ x, y: rama(x) + 4, color: colores[bombillas.length % colores.length] })
}

// Bolas de Navidad colgando de las esquinas, a distinta altura y tamaño
const colgantes = [
  { x: 18, largo: 34, tam: 1 },
  { x: 48, largo: 58, tam: 0.8 },
  { x: 78, largo: 22, tam: 0.65 },
]
</script>

<template>
  <div class="guirnalda" aria-hidden="true">
    <svg class="guirnalda__tira" width="100%" height="70">
      <defs>
        <pattern id="tramo-guirnalda" :width="ANCHO" height="70" patternUnits="userSpaceOnUse">
          <path class="rama" :d="curvaRama" />
          <circle
            v-for="(b, i) in bombillas"
            :key="b.x"
            class="bombilla"
            :class="`bombilla--${b.color}`"
            :cx="b.x"
            :cy="b.y"
            r="3.6"
            :style="{ animationDelay: `${(i % 7) * 0.35}s` }"
          />
        </pattern>
      </defs>
      <rect width="100%" height="70" fill="url(#tramo-guirnalda)" stroke="none" />
    </svg>

    <svg
      v-for="lado in ['izquierda', 'derecha']"
      :key="lado"
      class="guirnalda__esquina"
      :class="`guirnalda__esquina--${lado}`"
      viewBox="0 0 90 170"
    >
      <g v-for="(c, i) in colgantes" :key="c.x">
        <path class="hilo" :d="`M${c.x} 0V${c.largo}`" />
        <g :transform="`translate(${c.x} ${c.largo + 7}) scale(${c.tam})`">
          <path class="bola__gancho" d="M0 -7v4" />
          <circle class="bola" :class="`bola--${colores[i % colores.length]}`" r="7" />
          <path class="bola__brillo" d="M-2.6 -3.2a3 3 0 0 1 3-1.6" />
        </g>
      </g>
    </svg>
  </div>
</template>

<style scoped>
.guirnalda {
  position: absolute;
  inset: 0 0 auto;
  height: 170px;
  pointer-events: none;
  /* Centro del nombre del bar en la cabecera (mismo margen que .contenedor) */
  --nombre-x: calc(max(1.5rem, 50% - var(--ancho-max) / 2 + 1.5rem) + 5.5rem);
  /* Se desvanece hacia abajo y se aclara detrás del nombre para que se lea bien */
  -webkit-mask-image:
    linear-gradient(to bottom, #000 70%, transparent),
    radial-gradient(9rem 3.2rem at var(--nombre-x) 1.6rem, rgb(0 0 0 / 0.12) 55%, #000 100%);
  -webkit-mask-composite: source-in;
  mask-image:
    linear-gradient(to bottom, #000 70%, transparent),
    radial-gradient(9rem 3.2rem at var(--nombre-x) 1.6rem, rgb(0 0 0 / 0.12) 55%, #000 100%);
  mask-composite: intersect;
}

svg {
  position: absolute;
  overflow: visible;
  fill: none;
}

.guirnalda__tira {
  top: 0;
  left: 0;
}

.rama {
  stroke: #2f6e4f;
  stroke-width: 6;
  stroke-linecap: round;
  opacity: 0.8;
}

.bombilla {
  stroke: none;
  filter: drop-shadow(0 0 3px currentColor);
  animation: titilar 2.2s ease-in-out infinite;
}

.bombilla--rojo {
  fill: #e04a3f;
  color: #e04a3f;
}

.bombilla--dorado {
  fill: var(--color-oro, #d4a843);
  color: var(--color-oro, #d4a843);
}

.bombilla--verde {
  fill: #4caf6e;
  color: #4caf6e;
}

@keyframes titilar {
  0%,
  100% {
    opacity: 0.55;
  }
  50% {
    opacity: 1;
  }
}

.guirnalda__esquina {
  top: 0;
  width: 90px;
  height: 170px;
}

.guirnalda__esquina--izquierda {
  left: 0;
}

.guirnalda__esquina--derecha {
  right: 0;
  transform: scaleX(-1);
}

.hilo {
  stroke: rgb(212 168 67 / 0.4);
  stroke-width: 1;
}

.bola {
  stroke: rgb(255 255 255 / 0.25);
  stroke-width: 0.8;
}

.bola--rojo {
  fill: #c23b3b;
}

.bola--dorado {
  fill: var(--color-oro, #d4a843);
}

.bola--verde {
  fill: #2f6e4f;
}

.bola__gancho {
  stroke: #c9a24a;
  stroke-width: 1.2;
}

.bola__brillo {
  stroke: rgb(255 255 255 / 0.55);
  stroke-width: 1.2;
  stroke-linecap: round;
}

@media (max-width: 1439px) {
  .guirnalda__esquina {
    display: none;
  }
}

@media (max-width: 520px) {
  .guirnalda {
    height: 90px;
  }

  .guirnalda__tira {
    transform: scale(0.6);
    transform-origin: 0 0;
    width: 167%;
  }
}
</style>
