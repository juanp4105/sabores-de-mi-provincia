// Pruebas del recomendador (assets/js/recomendar.js) con recetas de prueba, independientes del corpus.
// Uso: con el servidor local abierto, en la consola del navegador:
//   (await import('/herramientas/probar-recomendador.js')).default()
// (Node.js no está instalado en este equipo; por eso se ejecutan en el navegador.)

import { recomendar } from '/assets/js/recomendar.js';

const ing = (clave, sustitutos = []) => ({ clave, nombre: { es: clave, en: clave }, sustitutos: sustitutos.map((s) => ({ clave: s })) });
const receta = (id, claves, extra = {}) => ({
  id, nombre: { es: id, en: id }, canton: 'loja', ocasiones: ['almuerzo'], tiempo_min: 30, dificultad: 'facil',
  ingredientes: claves.map((c) => (Array.isArray(c) ? ing(c[0], c[1]) : ing(c))), ...extra,
});

const CORPUS = [
  receta('sopa-a', ['papa', 'leche', 'quesillo', 'cebolla']),
  receta('guiso-b', ['yuca', ['mani', ['maiz-tostado']], 'leche'], { tiempo_min: 120, dificultad: 'dificil' }),
  receta('tortilla-c', ['maiz', 'huevo', 'quesillo']),
  receta('empate-1', ['arroz', 'pollo']),
  receta('empate-2', ['arroz', 'pollo']),
  receta('sin-datos', []),
];

export default function probar() {
  const casos = [];
  const caso = (nombre, ok, detalle = '') => casos.push({ caso: nombre, resultado: ok ? 'OK' : 'FALLA', detalle });

  // 1. Con todos los ingredientes de una receta, esa receta sale primera
  let r = recomendar(CORPUS, { ingredientes: ['papa', 'leche', 'quesillo', 'cebolla'] });
  caso('1. Todos los ingredientes → primera', r.recomendaciones[0]?.receta.id === 'sopa-a', r.recomendaciones.map((e) => e.receta.id).join(', '));

  // 2. Con un sustituto en lugar del original, la receta aparece y la explicación lo menciona
  r = recomendar(CORPUS, { ingredientes: ['yuca', 'maiz-tostado', 'leche'] });
  const g = r.recomendaciones.find((e) => e.receta.id === 'guiso-b');
  caso('2. Sustituto aceptado y explicado', Boolean(g) && g.reemplazos.some((x) => x.clave === 'mani' && x.por === 'maiz-tostado'), g ? `cobertura ${g.cobertura.toFixed(2)}` : 'no aparece');

  // 3. Un tiempo máximo bajo descarta las recetas largas
  r = recomendar(CORPUS, { ingredientes: ['yuca', 'mani', 'leche'], tiempoMax: 30 });
  caso('3. Tiempo máximo descarta lo largo', !r.recomendaciones.some((e) => e.receta.id === 'guiso-b') && r.descartadas.some((d) => d.receta.id === 'guiso-b' && d.motivo === 'tiempo'));

  // 4. Sin ingredientes en común: no hay recomendaciones; solo «cercanas», marcadas como tales
  r = recomendar(CORPUS, { ingredientes: ['chocolate'] });
  caso('4. Sin coincidencias → sin recomendaciones', r.recomendaciones.length === 0 && r.cercanas.every((e) => e.puntaje < 0.3));

  // 5. Mismo puntaje → orden estable por nombre
  r = recomendar(CORPUS, { ingredientes: ['arroz', 'pollo'] });
  const ids = r.recomendaciones.map((e) => e.receta.id);
  caso('5. Empate ordenado por nombre', ids.indexOf('empate-1') > -1 && ids.indexOf('empate-1') < ids.indexOf('empate-2'), ids.join(', '));

  // 6. Las recetas sin ingredientes no participan y se informan
  caso('6. Recetas sin datos se informan', r.sinDatos.length === 1 && r.sinDatos[0].id === 'sin-datos');

  // 7. Cantón y ocasión suman afinidad
  r = recomendar(CORPUS, { ingredientes: ['maiz', 'huevo', 'quesillo'], canton: 'loja', ocasion: 'almuerzo' });
  const tc = r.recomendaciones.find((e) => e.receta.id === 'tortilla-c');
  caso('7. Afinidad de cantón y ocasión', tc && Math.abs(tc.puntaje - 1.0) < 1e-9, tc ? `puntaje ${tc.puntaje.toFixed(2)}` : '');

  console.table(casos);
  const fallas = casos.filter((c) => c.resultado === 'FALLA').length;
  return { total: casos.length, fallas, casos };
}
