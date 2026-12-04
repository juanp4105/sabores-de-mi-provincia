// Catálogo: las recetas agrupadas por cantón, con un índice para saltar a cada uno.
// (El buscador y los filtros llegan en la etapa 2.)

import { h } from './dom.js';
import { t } from './i18n.js';
import { cargarRecetas, cargarCantones } from './datos.js';
import { crearTarjeta, textoRecetas } from './tarjetas.js';
import { cargarMapa, crearMapa } from './mapa.js';

let recetas = [];
let cantones = [];
let filtro = null; // id del cantón que se muestra solo; null = todos

export async function iniciar() {
  const estado = document.getElementById('estado');
  try {
    [recetas, cantones] = await Promise.all([cargarRecetas(), cargarCantones(), cargarMapa()]);
  } catch (error) {
    console.error(error);
    estado.className = 'estado estado--error';
    estado.textContent = t('catalogo.error');
    return;
  }
  filtro = cantonDelEnlace();
  renderizar();
  // Un clic en el mapa estando ya en esta página también abre la sección de ese cantón.
  window.addEventListener('hashchange', () => {
    filtro = cantonDelEnlace();
    renderizar();
    if (filtro) document.getElementById(`titulo-${filtro}`)?.focus();
  });
  if (filtro) document.getElementById(`titulo-${filtro}`)?.focus();
}

export function renderizar() {
  if (!recetas.length) return;

  const cantonesPorId = new Map(cantones.map((c) => [c.id, c]));
  const porCanton = new Map(cantones.map((c) => [c.id, []]));
  recetas.forEach((r) => porCanton.get(r.canton)?.push(r));

  const estado = document.getElementById('estado');
  estado.className = 'estado';
  estado.textContent = '';

  const mapa = crearMapa(recetas, cantones);
  document.getElementById('mapa').replaceChildren(...(mapa ? [mapa] : []));

  const conCantones = cantones.filter((c) => porCanton.get(c.id).length > 0);

  document.getElementById('conteo').textContent =
    t('catalogo.conteo', { recetas: recetas.length, cantones: conCantones.length });

  const elegir = (id) => {
    filtro = id;
    history.replaceState(null, '', id ? `#canton-${id}` : location.pathname);
    renderizar();
    // Al rehacer los botones se perdería el foco: se lleva al título del cantón elegido
    // (o al botón «Todos») para que el teclado y el lector de pantalla sigan en su sitio.
    const destino = id
      ? document.getElementById(`titulo-${id}`)
      : document.querySelector('#indice-cantones .chip[aria-pressed="true"]');
    destino?.focus();
    document.getElementById('catalogo').scrollIntoView({ block: 'start' });
  };
  const chip = (id, texto, n) => {
    const boton = h('button', { type: 'button', class: 'chip', 'aria-pressed': String(filtro === id) },
      texto, h('span', { class: 'chip__n' }, n));
    boton.addEventListener('click', () => elegir(id));
    return h('li', {}, boton);
  };
  document.getElementById('indice-cantones').replaceChildren(
    chip(null, t('catalogo.todos'), textoRecetas(recetas.length)),
    ...conCantones.map((c) => chip(c.id, c.nombre, textoRecetas(porCanton.get(c.id).length))));

  let indice = 0;
  const visibles = filtro ? conCantones.filter((c) => c.id === filtro) : conCantones;
  document.getElementById('catalogo').replaceChildren(
    ...visibles.map((c) => {
      const lista = porCanton.get(c.id);
      return h('section', { class: lista.length > 1 ? 'canton canton--varias' : 'canton', id: `canton-${c.id}`, 'aria-labelledby': `titulo-${c.id}` },
        h('div', { class: 'canton__cab' },
          h('h2', { id: `titulo-${c.id}`, tabindex: '-1' }, c.nombre),
          h('p', {}, `${t('catalogo.cabecera', { nombre: c.cabecera })} · ${textoRecetas(lista.length)}`)),
        h('ul', { class: 'rejilla' }, lista.map((r) => crearTarjeta(r, cantonesPorId, indice++))));
    }));
}

// Lee el cantón del enlace (recetas.html#canton-calvas o ?canton=calvas); null si no hay o no existe.
function cantonDelEnlace() {
  const crudo = new URLSearchParams(location.search).get('canton')
    || decodeURIComponent(location.hash.slice(1)).replace(/^canton-/, '');
  return cantones.some((c) => c.id === crudo) ? crudo : null;
}
