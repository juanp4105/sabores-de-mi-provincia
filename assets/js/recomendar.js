// Recomendador basado en contenido (fase 1). Solo cálculo, sin pantalla: así se puede probar aparte
// (herramientas/probar-recomendador.js) y explicar ante el tribunal.
//
// Compara lo que la persona declara (ingredientes que tiene, cantón, ocasión, tiempo y nivel)
// con los atributos de cada receta del corpus, calcula una puntuación y explica el resultado.
// No es aprendizaje automático: es una regla transparente que solo recomienda recetas que existen.
//
//   cobertura = (ingredientes que tiene + 0,6 × los que puede reemplazar) ÷ ingredientes de la receta
//   puntaje   = 0,75 × cobertura + 0,15 si coincide el cantón + 0,10 si coincide la ocasión

export const PESOS = { cobertura: 0.75, canton: 0.15, ocasion: 0.10, sustituto: 0.6, minimo: 0.3 };
const NIVEL = { facil: 1, media: 2, dificil: 3 };

// Ingredientes de despensa que casi toda cocina tiene. Si la persona marca «Tengo lo básico», cuentan como suyos.
export const BASICOS = ['sal', 'agua', 'aceite', 'pimienta', 'comino', 'ajo', 'achiote', 'cebolla-blanca', 'cebolla-colorada'];

const claves = (receta) => [...new Set((receta.ingredientes || []).map((i) => i.clave).filter(Boolean))];

// Devuelve { participan, recomendaciones, cercanas, descartadas, sinDatos }
//   preferencias = { ingredientes: [claves], basicos: bool, canton, ocasion, tiempoMax, nivel }
export function recomendar(recetas, preferencias, cuantas = 3) {
  const tengo = new Set([...(preferencias.ingredientes || []), ...(preferencias.basicos ? BASICOS : [])]);
  const sinDatos = recetas.filter((r) => claves(r).length === 0);
  const descartadas = [];
  const evaluadas = [];

  for (const receta of recetas) {
    const lista = claves(receta);
    if (!lista.length) continue;

    // 1. Filtros duros (si el dato de la receta no existe, no se descarta: se avisa en la explicación)
    if (preferencias.tiempoMax && receta.tiempo_min && receta.tiempo_min > preferencias.tiempoMax) {
      descartadas.push({ receta, motivo: 'tiempo' });
      continue;
    }
    if (preferencias.nivel && receta.dificultad && NIVEL[receta.dificultad] > NIVEL[preferencias.nivel]) {
      descartadas.push({ receta, motivo: 'nivel' });
      continue;
    }

    // 2. Cobertura de ingredientes
    const tiene = [];
    const reemplazos = [];
    const faltan = [];
    for (const clave of lista) {
      if (tengo.has(clave)) { tiene.push(clave); continue; }
      const ingrediente = receta.ingredientes.find((i) => i.clave === clave);
      const sustituto = (ingrediente.sustitutos || []).find((s) => s.clave && tengo.has(s.clave));
      if (sustituto) reemplazos.push({ clave, por: sustituto.clave });
      else faltan.push(clave);
    }
    const cobertura = (tiene.length + PESOS.sustituto * reemplazos.length) / lista.length;

    // 3. Afinidad de contexto
    const mismoCanton = Boolean(preferencias.canton) && receta.canton === preferencias.canton;
    const mismaOcasion = Boolean(preferencias.ocasion) && (receta.ocasiones || []).includes(preferencias.ocasion);

    // 4. Puntuación
    const puntaje = PESOS.cobertura * cobertura
      + (mismoCanton ? PESOS.canton : 0)
      + (mismaOcasion ? PESOS.ocasion : 0);

    evaluadas.push({ receta, puntaje, cobertura, total: lista.length, tiene, reemplazos, faltan, mismoCanton, mismaOcasion });
  }

  // 5. Orden: mayor puntaje; empate → nombre (orden estable)
  evaluadas.sort((a, b) => (b.puntaje - a.puntaje) || a.receta.nombre.es.localeCompare(b.receta.nombre.es, 'es'));
  const recomendaciones = evaluadas.filter((e) => e.puntaje >= PESOS.minimo).slice(0, cuantas);
  const cercanas = recomendaciones.length ? [] : evaluadas.slice(0, cuantas);

  return { participan: evaluadas.length, recomendaciones, cercanas, descartadas, sinDatos };
}

// Vocabulario de ingredientes del corpus: [{ clave, nombre: {es, en}, recetas: n }], de más a menos frecuente.
export function vocabulario(recetas) {
  const mapa = new Map();
  for (const r of recetas) {
    for (const clave of claves(r)) {
      const ing = r.ingredientes.find((i) => i.clave === clave);
      const actual = mapa.get(clave) || { clave, nombre: ing.nombre, recetas: 0 };
      actual.recetas += 1;
      mapa.set(clave, actual);
    }
  }
  return [...mapa.values()].sort((a, b) => (b.recetas - a.recetas) || a.nombre.es.localeCompare(b.nombre.es, 'es'));
}
