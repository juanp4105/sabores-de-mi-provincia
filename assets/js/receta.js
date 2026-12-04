// Ficha de receta (receta.html?id=...): foto, estado, ingredientes, preparación, fuente,
// «Dónde probar este plato» (establecimientos de ejemplo) y opiniones de quienes la prepararon.
// Las opiniones se guardan solo en este dispositivo (sin cuentas ni datos personales).

import { h } from './dom.js';
import { t, enIdioma } from './i18n.js';
import { cargarJSON, cargarRecetas, cargarCantones } from './datos.js';
import { insignias } from './tarjetas.js';
import { leer, guardar } from './preferencias.js';

let receta = null;
let canton = null;
let establecimientos = [];

export async function iniciar() {
  const estado = document.getElementById('estado');
  try {
    const [recetas, cantones, est] = await Promise.all([
      cargarRecetas(), cargarCantones(), cargarJSON('data/establecimientos.json')]);
    const id = new URLSearchParams(location.search).get('id');
    receta = recetas.find((r) => r.id === id) || null;
    canton = cantones.find((c) => c.id === receta?.canton) || null;
    establecimientos = est.establecimientos.filter((e) => receta?.establecimientos?.includes(e.id));
  } catch (error) {
    console.error(error);
    estado.className = 'estado estado--error';
    estado.textContent = t('catalogo.error');
    return;
  }
  renderizar();
}

function elemento(x) {
  if (typeof x === 'string') return x;
  const nombre = enIdioma(x.nombre || x.texto || x);
  return [x.cantidad, x.unidad, nombre].filter((v) => v !== null && v !== undefined && v !== '').join(' ');
}

function seccion(clave, ...contenido) {
  return h('section', { class: 'ficha__seccion', 'aria-labelledby': `sec-${clave}` },
    h('h2', { id: `sec-${clave}` }, t(`ficha.${clave}`)), ...contenido);
}

function pendiente(clave) {
  return h('p', { class: 'pendiente' }, t(clave));
}

// ---------- Opiniones (solo en este dispositivo) ----------
const claveOpiniones = () => `opiniones.${receta.id}`;
function leerOpiniones() {
  try { return JSON.parse(leer(claveOpiniones(), '[]')) || []; } catch { return []; }
}

function bloqueOpiniones() {
  const lista = h('ul', { class: 'opiniones__lista' });
  const resumen = h('p', { class: 'opiniones__resumen' });
  const pintar = () => {
    const ops = leerOpiniones();
    resumen.textContent = ops.length
      ? t('ficha.op.resumen', { n: ops.length, media: (ops.reduce((a, o) => a + o.nota, 0) / ops.length).toFixed(1) })
      : t('ficha.op.vacio');
    lista.replaceChildren(...ops.map((o) => h('li', { class: 'opinion' },
      h('p', { class: 'opinion__nota' }, `${'★'.repeat(o.nota)}${'☆'.repeat(5 - o.nota)}`,
        h('span', { class: 'solo-lectores' }, ` ${o.nota} / 5`)),
      h('p', {}, o.texto))));
  };

  const nota = h('select', { id: 'op-nota', required: true },
    h('option', { value: '' }, t('ficha.op.elija')),
    [5, 4, 3, 2, 1].map((n) => h('option', { value: String(n) }, `${n} ★`)));
  const texto = h('textarea', { id: 'op-texto', rows: '3', maxlength: '300', required: true });
  const formulario = h('form', { class: 'opiniones__form' },
    h('div', { class: 'campo' }, h('label', { for: 'op-nota' }, t('ficha.op.nota')), nota),
    h('div', { class: 'campo' }, h('label', { for: 'op-texto' }, t('ficha.op.texto')), texto),
    h('button', { type: 'submit', class: 'boton boton--primario' }, t('ficha.op.enviar')));
  formulario.addEventListener('submit', (e) => {
    e.preventDefault();
    const ops = leerOpiniones();
    ops.unshift({ nota: Number(nota.value), texto: texto.value.trim().slice(0, 300) });
    guardar(claveOpiniones(), JSON.stringify(ops.slice(0, 20)));
    formulario.reset();
    pintar();
  });
  pintar();
  return seccion('opiniones',
    h('p', { class: 'nota-suave' }, t('ficha.op.aviso')), resumen, formulario, lista);
}

// ---------- Dónde probar ----------
function bloqueEstablecimientos() {
  if (!establecimientos.length) return seccion('donde', pendiente('ficha.donde.vacio'));
  return seccion('donde',
    h('p', { class: 'nota-suave' }, t('ficha.donde.aviso')),
    h('ul', { class: 'establecimientos' }, establecimientos.map((e) => h('li', { class: 'establecimiento' },
      h('p', { class: 'establecimiento__nombre' }, e.nombre),
      h('ul', { class: 'insignias' },
        h('li', { class: 'insignia insignia--ejemplo' }, t('ficha.donde.ficticio')),
        e.patrocinado && h('li', { class: 'insignia insignia--patrocinado' }, t('ficha.donde.patrocinado'))),
      h('p', {}, enIdioma(e.descripcion)),
      h('p', { class: 'nota-suave' }, `${t('ficha.donde.direccion')}: ${t('ficha.donde.direccion.ejemplo')}`)))));
}

export function renderizar() {
  const estado = document.getElementById('estado');
  const cont = document.getElementById('receta');
  if (!receta) {
    estado.className = 'estado estado--error';
    estado.textContent = t('ficha.noexiste');
    cont.replaceChildren();
    return;
  }
  estado.className = 'estado';
  estado.textContent = '';
  document.title = `${enIdioma(receta.nombre)} · Sabores de mi provincia`;

  const ingr = receta.ingredientes || [];
  const pasos = receta.pasos || [];
  const fuentes = (receta.fuentes || []).filter((f) => f.referencia_apa); // «por confirmar» sin texto no se lista
  const val = receta.validacion || {};

  cont.replaceChildren(
    h('header', { class: 'ficha__cab' },
      h('p', { class: 'tarjeta__canton' },
        h('a', { href: `recetas.html#canton-${receta.canton}` }, canton ? canton.nombre : receta.canton)),
      h('h1', {}, enIdioma(receta.nombre)),
      h('ul', { class: 'insignias', 'aria-label': t('insignias.etiqueta') }, insignias(receta))),
    receta.imagen?.src && h('img', { class: 'ficha__foto', src: receta.imagen.src, alt: enIdioma(receta.imagen.alt), width: '1536', height: '1024' }),
    receta.contenido_ejemplo && h('div', { class: 'aviso', role: 'note' }, h('p', {}, h('strong', {}, `${t('insignia.ejemplo')}. `), t('ficha.aviso'))),
    seccion('ingredientes',
      ingr.length
        ? h('ul', {}, ingr.map((i) => h('li', {}, elemento(i))))
        : pendiente('ficha.ingredientes.vacio')),
    seccion('pasos',
      pasos.length
        ? h('ol', {}, pasos.map((p) => h('li', {}, elemento(p))))
        : pendiente('ficha.pasos.vacio')),
    seccion('fuente',
      fuentes.length
        ? h('ul', { class: 'fuentes' }, fuentes.map((f) => h('li', {}, f.referencia_apa)))
        : pendiente('ficha.fuente.vacio'),
      h('p', { class: 'nota-suave' },
        val.estado === 'validada' ? `${t('insignia.validada')}: ${[val.revisor, val.rol].filter(Boolean).join(', ')}` : t('ficha.validacion.pendiente'))),
    bloqueEstablecimientos(),
    bloqueOpiniones());
}
