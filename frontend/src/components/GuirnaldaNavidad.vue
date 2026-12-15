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
for (let x = 8; x < ANCHO - 4; x += 10) {
  bombillas.push({ x, y: rama(x) + 3, color: colores[bombillas.length % colores.length] })
}

// Forma de bombilla de verdad (casquillo arriba y gota de cristal abajo), origen en el casquillo
const formaBombilla =
  'M-2.4 0C-2.4 -1.8 -1.3 -3 0 -3 1.3 -3 2.4 -1.8 2.4 0 2.4 2.4 1.1 5 0 6.6 -1.1 5 -2.4 2.4 -2.4 0Z'

// Estrellitas que brillan por encima de la rama, entre las luces
const estrellas = [30, 80, 130, 180].map((x, i) => ({
  x,
  y: rama(x) - 10,
  tam: i % 2 ? 0.8 : 1,
}))

// Bolitas de Navidad colgando también de la propia guirnalda, no solo de las esquinas
const colgantesTira = [20, 60, 100, 140, 180].map((x, i) => ({
  x,
  y: rama(x) + 4,
  largo: 14 + (i % 3) * 5,
  tam: 0.4 + (i % 2) * 0.1,
  color: colores[i % colores.length],
}))

// Bolas de Navidad colgando de las esquinas, a distinta altura y tamaño
const colgantes = [
  { x: 18, largo: 34, tam: 1 },
  { x: 48, largo: 58, tam: 0.8 },
  { x: 78, largo: 22, tam: 0.65 },
]

// Trazo de una estrellita de cuatro puntas (centrada en el origen)
const puntaEstrella = 'M0 -6 1.6 -1.6 6 0 1.6 1.6 0 6 -1.6 1.6 -6 0 -1.6 -1.6Z'
</script>

<template>
  <div class="guirnalda" aria-hidden="true">
    <svg class="guirnalda__tira" width="100%" height="92">
      <defs>
        <!-- Degradados para que luces y bolas parezcan esferas brillantes, no círculos planos -->
        <radialGradient id="g-rojo" cx="32%" cy="26%" r="78%">
          <stop offset="0%" stop-color="#ffb3a6" />
          <stop offset="48%" stop-color="#e04a3f" />
          <stop offset="100%" stop-color="#7a211d" />
        </radialGradient>
        <radialGradient id="g-dorado" cx="32%" cy="26%" r="78%">
          <stop offset="0%" stop-color="#fff6da" />
          <stop offset="48%" stop-color="#d4a843" />
          <stop offset="100%" stop-color="#7a5a1a" />
        </radialGradient>
        <radialGradient id="g-verde" cx="32%" cy="26%" r="78%">
          <stop offset="0%" stop-color="#b6f0c8" />
          <stop offset="48%" stop-color="#4caf6e" />
          <stop offset="100%" stop-color="#1c4a2d" />
        </radialGradient>
        <radialGradient id="g-bola-rojo" cx="32%" cy="24%" r="80%">
          <stop offset="0%" stop-color="#ff9a8c" />
          <stop offset="45%" stop-color="#c23b3b" />
          <stop offset="100%" stop-color="#5a1616" />
        </radialGradient>
        <radialGradient id="g-bola-dorado" cx="32%" cy="24%" r="80%">
          <stop offset="0%" stop-color="#fff6da" />
          <stop offset="45%" stop-color="#d4a843" />
          <stop offset="100%" stop-color="#6b4e15" />
        </radialGradient>
        <radialGradient id="g-bola-verde" cx="32%" cy="24%" r="80%">
          <stop offset="0%" stop-color="#8fe0ab" />
          <stop offset="45%" stop-color="#2f6e4f" />
          <stop offset="100%" stop-color="#0f2e1c" />
        </radialGradient>

        <pattern id="tramo-guirnalda" :width="ANCHO" height="92" patternUnits="userSpaceOnUse">
          <!-- Rama en tres capas (sombra, cuerpo y brillo superior) para dar volumen de tubo -->
          <path class="rama-sombra" :d="curvaRama" transform="translate(0 1.4)" />
          <path class="rama" :d="curvaRama" />
          <path class="rama-brillo" :d="curvaRama" transform="translate(0 -1.3)" />

          <g v-for="c in colgantesTira" :key="'t' + c.x">
            <path class="hilo" :d="`M${c.x} ${c.y}V${c.y + c.largo}`" />
            <g :transform="`translate(${c.x} ${c.y + c.largo + 5}) scale(${c.tam})`">
              <path class="bola__gancho" d="M0 -7v4" />
              <circle class="bola" :class="`bola--${c.color}`" r="7" />
              <path class="bola__brillo" d="M-2.6 -3.2a3 3 0 0 1 3-1.6" />
            </g>
          </g>

          <g
            v-for="(b, i) in bombillas"
            :key="b.x"
            class="bombilla"
            :class="`bombilla--${b.color}`"
            :transform="`translate(${b.x} ${b.y})`"
            :style="{ animationDelay: `${(i % 9) * 0.22}s` }"
          >
            <path class="bombilla__vidrio" :class="`bombilla--${b.color}`" :d="formaBombilla" />
            <rect class="bombilla__casquillo" x="-1" y="-4.6" width="2" height="2" rx="0.3" />
          </g>

          <path
            v-for="(e, i) in estrellas"
            :key="'e' + e.x"
            class="estrella"
            :d="puntaEstrella"
            :transform="`translate(${e.x} ${e.y}) scale(${e.tam})`"
            :style="{ animationDelay: `${i * 0.5}s` }"
          />
        </pattern>
      </defs>
      <rect width="100%" height="92" fill="url(#tramo-guirnalda)" stroke="none" />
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

/* Tres capas superpuestas: sombra por debajo, cuerpo y una línea de brillo por encima,
   para que la rama se lea como un tubo redondo y no como una línea plana */
.rama-sombra {
  stroke: #11301f;
  stroke-width: 7;
  stroke-linecap: round;
  opacity: 0.55;
}

.rama {
  stroke: #2f6e4f;
  stroke-width: 6;
  stroke-linecap: round;
  opacity: 0.85;
}

.rama-brillo {
  stroke: #7fd39b;
  stroke-width: 2;
  stroke-linecap: round;
  opacity: 0.4;
}

.bombilla {
  filter:
    drop-shadow(0 0 4px currentColor)
    drop-shadow(0 0 9px currentColor);
  animation: titilar 2.2s ease-in-out infinite;
}

.bombilla--rojo {
  color: #e04a3f;
}

.bombilla--dorado {
  color: var(--color-oro, #d4a843);
}

.bombilla--verde {
  color: #4caf6e;
}

.bombilla__vidrio {
  stroke: rgb(255 255 255 / 0.35);
  stroke-width: 0.4;
}

.bombilla__vidrio.bombilla--rojo {
  fill: url(#g-rojo);
}

.bombilla__vidrio.bombilla--dorado {
  fill: url(#g-dorado);
}

.bombilla__vidrio.bombilla--verde {
  fill: url(#g-verde);
}

.bombilla__casquillo {
  fill: #6b6356;
}

@keyframes titilar {
  0%,
  100% {
    opacity: 0.72;
  }
  50% {
    opacity: 1;
  }
}

.estrella {
  fill: #fff3c4;
  stroke: none;
  filter:
    drop-shadow(0 0 3px #fff3c4)
    drop-shadow(0 0 7px var(--color-oro, #d4a843));
  animation: brillar 1.8s ease-in-out infinite;
  transform-box: fill-box;
  transform-origin: center;
}

@keyframes brillar {
  0%,
  100% {
    opacity: 0.45;
    scale: 0.75;
  }
  50% {
    opacity: 1;
    scale: 1.15;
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
  fill: url(#g-bola-rojo);
}

.bola--dorado {
  fill: url(#g-bola-dorado);
}

.bola--verde {
  fill: url(#g-bola-verde);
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
