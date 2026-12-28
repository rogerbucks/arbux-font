// Arbux zoom helper: keeps Arbux text right for its size on screen in a zooming view (ThoughtKnot graph).
// Licence: OFL-1.1 alongside the fonts. No dependencies.
//
// Why: the browser picks the optical size (opsz) from CSS font-size, but a zooming view scales the drawing,
// so 12px text zoomed out to 25% is really 3px on screen and needs the Micro design. This sets opsz from
// the size people actually see: font size x zoom.
//
//   import { arbuxOpsz, applyArbuxZoom } from './arbux-zoom.js';
//   applyArbuxZoom(svgElement, 12.5 * 4 / 3, view.scale);   // call whenever the zoom changes
//
// Layout stays put: letter widths are the same at every opsz below 10px and change only gently above
// (spacing tightens by up to 2% at 16px+), so a label never jumps to a new line in one step.

/** The opsz axis range in Arbux Sans and Arbux Mono (CSS px). */
export const OPSZ_MIN = 5;
export const OPSZ_MAX = 72;

/** Below this many screen pixels text cannot be read at all; callers may hide it (no grey bars, per Roger). */
export const UNREADABLE_PX = 3;

/** The optical size for text of `fontPx` CSS pixels drawn at `scale` (1 = natural size). */
export function arbuxOpsz(fontPx, scale = 1) {
  const onScreen = fontPx * scale;
  if (!(onScreen > 0)) return OPSZ_MIN;
  return Math.round(Math.min(OPSZ_MAX, Math.max(OPSZ_MIN, onScreen)) * 4) / 4; // quarter steps: smooth, few restyles
}

/**
 * A font-variation-settings value, keeping any weight the element already asks for.
 * grade: 0 is the full stroke; about -50 suits light text on a dark background (see .arbux-dark in arbux.css).
 */
export function arbuxVariation(fontPx, scale = 1, wght, grade) {
  const opsz = `"opsz" ${arbuxOpsz(fontPx, scale)}`;
  return opsz + (wght ? `, "wght" ${wght}` : '') + (grade ? `, "GRAD" ${grade}` : '');
}

/**
 * Sets opsz on `el` (and so on everything inside it that does not set its own) for the zoom `scale`.
 * Also sets data-arbux-tiny when the text is too small to read, so a view can thicken node frames
 * (bold frames help tiny text) or hide labels. Returns the opsz used.
 */
export function applyArbuxZoom(el, fontPx, scale) {
  const opsz = arbuxOpsz(fontPx, scale);
  el.style.setProperty('font-optical-sizing', 'none');
  el.style.setProperty('font-variation-settings', `"opsz" ${opsz}, "GRAD" var(--arbux-grade, 0)`); // keeps .arbux-dark working
  el.style.setProperty('--arbux-opsz', String(opsz));
  el.toggleAttribute('data-arbux-tiny', fontPx * scale < UNREADABLE_PX);
  return opsz;
}
