// Component checks only: no browser navigation, script evaluation, resource
// loading, server or native application. This does not validate file:// policy.
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const work = resolve(import.meta.dirname);
const site = resolve(process.argv[2] || `${work}/../Documentation`);
const lock = JSON.parse(await readFile(`${work}/cydoc.lock.json`, 'utf8'));
const library = `${work}/.cache/source-${lock.revision.slice(0,7)}`;
const { Window } = await import(pathToFileURL(`${library}/node_modules/happy-dom/lib/index.js`));
const { mountViewer } = await import('cydoc/viewer');
const { createDocumentation, createLink, parseLink } = await import('cydoc');
const image = (await import('cydoc/modules/image')).default;
const gallery = (await import('cydoc/modules/gallery')).default;
const data = JSON.parse(await readFile(`${site}/DocData/manifest.json`, 'utf8'));
const docs = createDocumentation(data);
assert.equal(docs.resolve('overview', 'fr').fallback, false);
const api = data.pages.find(page => page.id.startsWith('operation-'));
assert.equal(docs.resolve(api.id, 'fr').fallback, false);
assert.ok(docs.search('plugin', 'fr').length);

const window = new Window({settings: {
  disableJavaScriptFileLoading: true, enableJavaScriptEvaluation: false,
  enableImageFileLoading: false, enableCSSFileLoading: false
}});
const route = {hash: '#/fr/tour/interface?media=interface-image', href: '#/fr/tour/interface?media=interface-image'};
let scrollTop = 0;
Object.defineProperty(window, 'scrollY', {configurable: true, get: () => scrollTop});
window.scrollTo = options => { scrollTop = options.top; };
for (const [name, value] of Object.entries({
  window, document: window.document, localStorage: window.localStorage,
  location: route, navigator: window.navigator, ResizeObserver: window.ResizeObserver,
  IntersectionObserver: window.IntersectionObserver, matchMedia: window.matchMedia.bind(window),
  requestAnimationFrame: window.requestAnimationFrame.bind(window),
  cancelAnimationFrame: window.cancelAnimationFrame.bind(window)
})) Object.defineProperty(globalThis, name, {configurable: true, value});
const root = document.createElement('div'); document.body.append(root);
let requests = 0;
globalThis.fetch = window.fetch = async () => { requests++; throw new Error('No resource requests in the DOM fixture'); };
const loads = [];
const viewer = mountViewer(root, data, {modules: {
  image: async () => { loads.push('image'); return image; },
  gallery: async () => { loads.push('gallery'); return gallery; }
}});
const settle = async () => { await new Promise(resolve => setImmediate(resolve)); };
const input = async hash => { route.hash = hash; route.href = hash; window.dispatchEvent(new window.Event('hashchange')); await settle(); };
try {
  await settle();
  assert.equal(document.documentElement.lang, 'fr');
  assert.match(root.querySelector('h1').textContent, /Se repérer/);
  assert.equal(root.querySelector('main #interface').tabIndex, -1);
  assert.ok(root.querySelector('.skip-link'));
  assert.ok(root.querySelector('main[tabindex="-1"]'));
  const media = root.querySelector('[data-cydoc-id="interface-image"]');
  const expand = media.querySelector('[data-action="expand"]');
  assert.ok(expand?.getAttribute('aria-label'));
  expand.click(); assert.ok(media.classList.contains('media-expanded'));
  document.dispatchEvent(new window.KeyboardEvent('keydown', {key:'Escape', bubbles:true}));
  assert.equal(media.classList.contains('media-expanded'), false);
  assert.equal(document.querySelectorAll('.media-placeholder').length, 0);
  for (const theme of ['dark','light','midnight','nord','paper','contrast']) {
    root.querySelector(`[data-set-theme="${theme}"]`).click();
    assert.equal(root.dataset.theme, theme);
  }
  root.querySelector('[data-menu]').click(); assert.equal(root.classList.contains('menu-open'), true);
  root.querySelector('[data-dismiss-menu]').click(); assert.equal(root.classList.contains('menu-open'), false);
  // Exercise this manual's actual gallery model in an isolated component fixture.
  const config = JSON.parse(root.querySelector('[data-cydoc-id="interface-gallery"]').dataset.config);
  const galleryHost = document.createElement('div'); document.body.append(galleryHost);
  const abort = new AbortController();
  const disposeGallery = gallery.mount(galleryHost, config, {
    locale:'fr', storageKey:`${data.name}:gallery-fixture`, signal:abort.signal,
    loadModule:async kind => { assert.equal(kind,'image'); return image; }
  });
  await settle();
  galleryHost.querySelector('[data-gallery="next"]').click(); await settle();
  assert.match(galleryHost.querySelector('output').textContent, /^2 \/ /);
  assert.equal(galleryHost.querySelectorAll('[role="tab"][aria-selected="true"]').length, 1);
  disposeGallery(); abort.abort(); galleryHost.remove();
  scrollTop = 420; root.querySelector('.side-nav').scrollTop = 90;
  await input('#/fr/plugins');
  assert.equal(scrollTop, 0);
  assert.equal(root.querySelector('.side-nav').scrollTop, 90);
  await input('#/fr/tour'); assert.equal(scrollTop, 420);
  await input('#/fr/plugins');
  document.dispatchEvent(new window.KeyboardEvent('keydown', {key:'k', ctrlKey:true, bubbles:true}));
  assert.equal(root.querySelector('.search-dialog').open, true);
  assert.ok(root.querySelector('[data-header-search]'));
  assert.ok(root.querySelectorAll('.nav-group .nav-children').length > 5);
  const link = root.querySelector('[data-page="plugin-api"]');
  assert.ok(link.dataset.tooltipTitle && link.dataset.tooltipDescription);
  const search = root.querySelector('.search-form input');
  search.value = 'plugin'; search.dispatchEvent(new window.Event('input', {bubbles:true}));
  assert.ok(root.querySelectorAll('.search-result').length);
  await input(`#/fr/${api.id}`); assert.equal(root.querySelectorAll('.translation-warning').length, 0);
  assert.equal(root.querySelector('article').lang, 'fr');
  await input('#/en/tour/interface'); assert.equal(document.documentElement.lang, 'en');
  await input('#/fr/getting-started'); assert.match(root.querySelector('h1').textContent, /Ouvrir ses fichiers/);
  // CyDoc 0.2.0: curated paths do not depend on the API reference's global order.
  await input('#/en/overview');
  assert.equal(root.querySelector('.pagination-previous'), null);
  assert.equal(root.querySelector('.pagination-next').getAttribute('href'), '#/en/quickstart/first-work');
  await input('#/fr/quickstart/first-work');
  assert.equal(root.querySelectorAll('.content-steps > li').length, 4);
  assert.equal(root.querySelectorAll('.step-result').length, 4);
  assert.equal(root.querySelectorAll('details.step-troubleshooting').length, 4);
  assert.match(root.querySelector('.step-result strong').textContent, /Résultat attendu/);
  assert.equal(root.querySelector('.pagination-next').getAttribute('href'), '#/fr/tour/interface');
  await input('#/fr/troubleshooting');
  assert.equal(root.querySelector('.pagination-next'), null);
  await input('#/fr/encoding/convert');
  assert.ok(root.querySelector('.page-breadcrumb a[href="#/fr/editing"]'));
  // My space and per-page notes use only this fixture's ephemeral local storage.
  const bookmark = root.querySelector('[data-bookmark]'); bookmark.click();
  assert.equal(bookmark.getAttribute('aria-pressed'), 'true');
  const note = root.querySelector('.personal-notes textarea');
  note.value = 'Note locale de vérification';
  root.querySelector('[data-save-note]').click();
  root.querySelector('[data-personal]').click();
  const personal = root.querySelector('.personal-dialog');
  assert.equal(personal.open, true);
  assert.match(personal.textContent, /Mon espace/);
  assert.match(personal.textContent, /Note locale de vérification/);
  assert.ok(personal.querySelector('a[href="#/fr/encoding/convert"]'));
  personal.querySelector('[data-personal-close]').click();
  assert.equal(personal.open, false);
  // Enlarge the actual authored SVG; preserve node IDs, text alternative and focus.
  await input('#/fr/editing/documents');
  const figure = root.querySelector('article .diagram');
  const svg = figure.querySelector('svg');
  const svgIds = [...svg.querySelectorAll('[id]')].map(node => node.id);
  assert.ok(figure.querySelector('details.diagram-description'));
  const diagramButton = figure.querySelector('.diagram-expand');
  assert.match(diagramButton.getAttribute('aria-label'), /Agrandir le schéma/);
  diagramButton.click();
  const diagramDialog = root.querySelector('.diagram-dialog');
  assert.equal(diagramDialog.open, true);
  assert.equal(diagramDialog.querySelector('svg'), svg);
  assert.deepEqual([...svg.querySelectorAll('[id]')].map(node => node.id), svgIds);
  const escape = new window.Event('cancel', {cancelable:true}); diagramDialog.dispatchEvent(escape);
  await settle();
  assert.equal(diagramDialog.open, false);
  assert.equal(figure.querySelector('svg'), svg);
  assert.equal(document.activeElement, diagramButton);
  // Filter state persists across page navigation; clearing it broadens the same query.
  const query = root.querySelector('.search-form input'); query.value='document';
  query.dispatchEvent(new window.Event('input',{bubbles:true}));
  const kind = root.querySelector('[data-search-kind]'); kind.value='api';
  kind.dispatchEvent(new window.Event('change',{bubbles:true}));
  assert.ok(root.querySelectorAll('.search-result').length);
  await input('#/fr/search/find');
  assert.equal(root.querySelector('[data-search-kind]').value, 'api');
  root.querySelector('[data-reset-search-filters]').click();
  assert.equal(root.querySelector('[data-search-kind]').value, '');
  // Host help addresses encode the file path before adding the unchanged route.
  const helpBase = pathToFileURL(resolve(work,'.cache','aide été #1','Documentation.html')).href;
  const help = createLink({locale:'fr',pageId:'quickstart',anchor:'first-work'},helpBase);
  assert.match(help, /%23/); assert.match(help, /%C3%A9/);
  const parsed = parseLink(new URL(help).hash,'en','overview');
  assert.equal(parsed.pageId, 'quickstart'); assert.equal(parsed.anchor, 'first-work');
  assert.equal(docs.resolve(parsed.pageId,parsed.locale).fallback, false);

  assert.equal(requests, 0);
  assert.ok(loads.includes('image'));
  assert.ok(loads.every(name => name === 'image' || name === 'gallery'));
  console.log(`${data.name}: DOM routes, EN/FR learning paths, filtered search, My space, notes, diagrams, six themes and media controls passed. No browser/native application opened.`);
} finally {
  viewer.destroy(); await window.happyDOM.abort(); window.close();
}
