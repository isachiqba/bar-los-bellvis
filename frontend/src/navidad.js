// Temporada de Navidad: la decoración solo aparece entre estas fechas (mes-día, ambas incluidas).
// Con ?navidad en la URL se fuerza para probarla fuera de fecha.
const TEMPORADA = { desde: '12-01', hasta: '12-26' }

function enTemporada(fecha = new Date()) {
  if (new URLSearchParams(window.location.search).has('navidad')) return true
  const hoy = `${String(fecha.getMonth() + 1).padStart(2, '0')}-${String(fecha.getDate()).padStart(2, '0')}`
  return hoy >= TEMPORADA.desde && hoy <= TEMPORADA.hasta
}

export const esNavidad = enTemporada()

// Emoji que acompaña al antetítulo de una sección durante la temporada
export const icono = (emoji) => (esNavidad ? ` ${emoji}` : '')
