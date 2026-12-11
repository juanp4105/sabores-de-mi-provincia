// Ficha de receta (receta.html?id=...): foto, estado, ingredientes, preparación,
// «Dónde probar este plato» (establecimientos de ejemplo) y opiniones de quienes la prepararon.
// Las opiniones se guardan solo en este dispositivo (sin cuentas ni datos personales).

import { h } from './dom.js';
import { t, enIdioma, idiomaActual } from './i18n.js';
import { cargarJSON, cargarRecetas, cargarCantones } from './datos.js';
import { insignias } from './tarjetas.js';
import { leer, guardar } from './preferencias.js';

let receta = null;
let canton = null;
let establecimientos = [];
let siguiente = null;

export async function iniciar() {
  const estado = document.getElementById('estado');
  try {
    const [recetas, cantones, est] = await Promise.all([
      cargarRecetas(), cargarCantones(), cargarJSON('data/establecimientos.json')]);
    const id = new URLSearchParams(location.search).get('id');
    receta = recetas.find((r) => r.id === id) || null;
    canton = cantones.find((c) => c.id === receta?.canton) || null;
    // Siguiente receta del catálogo (la última vuelve a la primera).
    siguiente = receta ? recetas[(recetas.indexOf(receta) + 1) % recetas.length] : null;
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
  return enIdioma(x.texto || x.nombre || x);
}

// ---------- Citas en pantalla (los datos guardan la referencia APA completa) ----------
// Quita citas entre paréntesis como «(Pujol, 2011)» o «(Pujol, 2011; Manzaba, 2026)».
// Solo las que terminan en un año o «s. f.», para no tocar paréntesis como «(para servir)».
export function sinCitas(texto) {
  return (texto || '')
    .replace(/\s*\([^()]*?\b(?:\d{4}[a-z]?|s\.\s?f\.)\)/g, '')
    .replace(/\s+([.,;:])/g, '$1')
    .trim();
}

// «Martínez, J. (2026). Título…» → «Martínez (2026)»; «Vizhco Vizhco, E. M., y Sacta Caguana, A. D. (2022)…»
// → «Vizhco Vizhco y Sacta Caguana (2022)»; organizaciones sin coma quedan completas.
export function citaCorta(referencia) {
  const m = (referencia || '').match(/^(.+?)\s*\((\d{4}|s\.\s?f\.)[^)]*\)/);
  if (!m) return referencia;
  const autores = m[1].replace(/\.$/, '')
    .split(/,?\s+(?:y|&)\s+/)
    .map((a) => (/,/.test(a) ? a.split(',')[0] : a).trim())
    .filter(Boolean);
  const lista = autores.length > 2 ? `${autores[0]} et al.` : autores.join(' y ');
  return `${lista} (${m[2]})`;
}

// ---------- Medidas legibles: «2 tazas de agua», «sal, al gusto» ----------
const FRACCIONES = { 0.25: '¼', 0.5: '½', 0.75: '¾', 1.5: '1 ½', 2.5: '2 ½' };
const UNIDADES = {
  taza: ['taza', 'tazas', 'cup', 'cups'], cucharada: ['cucharada', 'cucharadas', 'tbsp', 'tbsp'],
  cucharadita: ['cucharadita', 'cucharaditas', 'tsp', 'tsp'], libra: ['libra', 'libras', 'lb', 'lb'],
  diente: ['diente', 'dientes', 'clove', 'cloves'], rama: ['rama', 'ramas', 'sprig', 'sprigs'],
  onza: ['onza', 'onzas', 'oz', 'oz'], g: ['g', 'g', 'g', 'g'], ml: ['ml', 'ml', 'ml', 'ml'],
  manojo: ['manojo', 'manojos', 'bunch', 'bunches'], cabeza: ['cabeza', 'cabezas', 'head', 'heads'],
};
const SIN_MEDIDA = { 'al gusto': 'ficha.medida.gusto', pizca: 'ficha.medida.pizca' };

function cantidadTexto(n) {
  return FRACCIONES[n] || String(n);
}

function medida(i) {
  const en = idiomaActual() === 'en';
  const nombre = enIdioma(i.detalle) || enIdioma(i.nombre);
  if (i.cantidad === null || i.cantidad === undefined) {
    // Sin cantidad en la fuente: se muestra solo el ingrediente.
    if (i.unidad === 'por confirmar') return nombre;
    const clave = SIN_MEDIDA[i.unidad];
    return clave ? `${nombre}, ${t(clave)}` : `${nombre} (${i.unidad})`;
  }
  const cant = cantidadTexto(i.cantidad);
  if (i.unidad === 'unidad') return `${cant} ${nombre}`;
  const u = UNIDADES[i.unidad];
  if (!u) return `${cant} ${i.unidad} — ${nombre}`;
  const plural = i.cantidad > 1;
  const texto = en ? u[plural ? 3 : 2] : u[plural ? 1 : 0];
  return en ? `${cant} ${texto} ${nombre}` : `${cant} ${texto} de ${nombre}`;
}

function ingredienteItem(i) {
  const sust = (i.sustitutos || []).map((s) => sinCitas(enIdioma(s.nombre))).filter(Boolean);
  return h('li', {}, medida(i),
    sust.length ? h('span', { class: 'ingrediente__sust' }, ` · ${t('ficha.sustituto')}: ${sust.join('; ')}`) : null);
}

function minutos(seg) {
  const m = Math.round(seg / 60);
  return m >= 60 ? `${Math.floor(m / 60)} h${m % 60 ? ` ${m % 60} min` : ''}` : `${m} min`;
}

function datosRapidos() {
  const items = [
    receta.porciones && [t('ficha.porciones'), String(receta.porciones)],
    receta.tiempo_min && [t('ficha.tiempo'), minutos(receta.tiempo_min * 60)],
    receta.dificultad && [t('ficha.dificultad'), t(`ficha.dificultad.${receta.dificultad}`)],
  ].filter(Boolean);
  if (!items.length) return null;
  return h('dl', { class: 'ficha__datos' }, items.map(([k, v]) => h('div', {}, h('dt', {}, k), h('dd', {}, v))));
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
function enlaceExterno(x) {
  return h('a', { href: x.url, target: '_blank', rel: 'noopener noreferrer' },
    t(`ficha.enlace.${x.tipo}`), h('span', { class: 'solo-lectores' }, ` (${t('ficha.donde.abre')})`));
}

function bloqueEstablecimientos() {
  if (!establecimientos.length) return seccion('donde', pendiente('ficha.donde.vacio'));
  const hayFicticios = establecimientos.some((e) => e.ficticio);
  return seccion('donde',
    h('p', { class: 'nota-suave' }, t(hayFicticios ? 'ficha.donde.aviso' : 'ficha.donde.real')),
    h('ul', { class: 'establecimientos' }, establecimientos.map((e) => h('li', { class: 'establecimiento' },
      h('p', { class: 'establecimiento__nombre' }, e.nombre),
      (e.ficticio || e.patrocinado) && h('ul', { class: 'insignias' },
        e.ficticio && h('li', { class: 'insignia insignia--ejemplo' }, t('ficha.donde.ficticio')),
        e.patrocinado && h('li', { class: 'insignia insignia--patrocinado' }, t('ficha.donde.patrocinado'))),
      enIdioma(e.descripcion) && h('p', {}, enIdioma(e.descripcion)),
      e.direccion
        ? h('p', {}, `${t('ficha.donde.direccion')}: ${e.direccion}`)
        : (e.ficticio && h('p', { class: 'nota-suave' }, `${t('ficha.donde.direccion')}: ${t('ficha.donde.direccion.ejemplo')}`)),
      (e.enlaces || []).length > 0 && h('p', { class: 'establecimiento__enlaces' },
        e.enlaces.flatMap((x, n) => (n ? [' · ', enlaceExterno(x)] : [enlaceExterno(x)])))))));
}

// Enlace «Siguiente receta» junto a «Volver al catálogo».
function enlaceSiguiente() {
  const migas = document.querySelector('.migas');
  if (!migas) return;
  migas.querySelector('.migas__sig')?.remove();
  if (!siguiente || siguiente === receta) return;
  migas.append(h('a', { class: 'migas__sig', href: `receta.html?id=${siguiente.id}` },
    `${t('ficha.siguiente')}: ${enIdioma(siguiente.nombre)} →`));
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
  enlaceSiguiente();

  const ingr = receta.ingredientes || [];
  const pasos = receta.pasos || [];

  // Los bloques opcionales que no aplican quedan en false y se descartan.
  cont.replaceChildren(...[
    h('header', { class: 'ficha__cab' },
      h('p', { class: 'tarjeta__canton' },
        h('a', { href: `recetas.html#canton-${receta.canton}` }, canton ? canton.nombre : receta.canton)),
      h('h1', {}, enIdioma(receta.nombre)),
      h('ul', { class: 'insignias', 'aria-label': t('insignias.etiqueta') }, insignias(receta))),
    receta.imagen?.src && h('img', { class: 'ficha__foto', src: receta.imagen.src, alt: enIdioma(receta.imagen.alt), width: '1536', height: '1024' }),
    enIdioma(receta.descripcion) && h('p', { class: 'ficha__descripcion' }, enIdioma(receta.descripcion)),
    datosRapidos(),
    seccion('ingredientes',
      ingr.length
        ? h('ul', { class: 'ingredientes' }, ingr.map(ingredienteItem))
        : pendiente('ficha.ingredientes.vacio'),
      (receta.alergenos || []).length ? h('p', { class: 'nota-suave' }, `${t('ficha.alergenos')}: ${receta.alergenos.join(', ')}`) : null),
    seccion('pasos',
      pasos.length
        ? h('ol', { class: 'pasos' }, pasos.map((p) => h('li', {}, elemento(p),
          p.temporizador_seg ? h('span', { class: 'paso__tiempo' }, ` ⏱ ${minutos(p.temporizador_seg)}`) : null)))
        : pendiente('ficha.pasos.vacio'),
      pasos.length > 0 && idiomaActual() === 'en' && !receta.traduccion_revisada ? h('p', { class: 'nota-suave' }, t('ficha.sintraduccion')) : null),
    (enIdioma(receta.acompanamientos) || (receta.consejos || []).length) && seccion('consejos',
      enIdioma(receta.acompanamientos) && h('p', {}, h('strong', {}, `${t('ficha.acompanamientos')}: `), sinCitas(enIdioma(receta.acompanamientos))),
      (receta.consejos || []).length ? h('ul', {}, receta.consejos.map((c) => h('li', {}, sinCitas(enIdioma(c))))) : null),
    enIdioma(receta.historia) && seccion('historia', h('p', {}, sinCitas(enIdioma(receta.historia)))),
    bloqueEstablecimientos(),
    bloqueOpiniones()].filter(Boolean));
}
