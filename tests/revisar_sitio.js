// Revisa la landing en un navegador real (Chromium).
// Uso: node tests/revisar_sitio.js <archivo.html> <numero_wa_esperado> [carpeta_capturas]
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [archivo, numero, capturas] = process.argv.slice(2);
  const url = 'file://' + path.resolve(archivo);
  const fallas = [];
  const browser = await chromium.launch();
  for (const vista of [{ nombre: 'celular', width: 375, height: 812 }, { nombre: 'escritorio', width: 1280, height: 800 }]) {
    const page = await browser.newPage({ viewport: { width: vista.width, height: vista.height } });
    const errores = [];
    page.on('console', m => { if (m.type() === 'error') errores.push(m.text()); });
    page.on('pageerror', e => errores.push(String(e)));
    page.on('requestfailed', r => errores.push('request: ' + r.url()));
    await page.goto(url);
    if (errores.length) fallas.push(`${vista.nombre}: errores de consola ${errores.join(' | ')}`);

    const ancho = await page.evaluate(() => document.documentElement.scrollWidth);
    if (ancho > vista.width) fallas.push(`${vista.nombre}: scroll horizontal (${ancho}px > ${vista.width}px)`);

    const ctas = await page.$$eval('[data-cta]', els => els.map(e => ({ cta: e.dataset.cta, href: e.href, visible: !!e.offsetParent || getComputedStyle(e).position === 'fixed' })));
    if (ctas.length < 6) fallas.push(`${vista.nombre}: esperaba >= 6 CTAs y hay ${ctas.length}`);
    for (const c of ctas) {
      const okWa = c.href.startsWith(`https://wa.me/${numero}?text=`);
      const okMp = ['calendario', 'mp_pack', 'mp_temporada_llena'].includes(c.cta) && c.href.startsWith('https://mpago.la/');
      if (!okWa && !okMp) fallas.push(`${vista.nombre}: CTA ${c.cta} apunta a ${c.href}`);
      if (!c.visible) fallas.push(`${vista.nombre}: CTA ${c.cta} no visible`);
    }
    const texto = await page.innerText('body');
    if (texto.includes('{{') || texto.includes('COMPLETAR')) fallas.push(`${vista.nombre}: quedaron placeholders`);
    // Botones tocables en celular (minimo 40px de alto)
    if (vista.nombre === 'celular') {
      const chicos = await page.$$eval('a.btn', els => els.filter(e => e.getBoundingClientRect().height < 40).map(e => e.textContent.trim()));
      if (chicos.length) fallas.push(`celular: botones muy chicos: ${chicos.join(', ')}`);
    }
    // El primer CTA debe verse sin scrollear
    const heroVisible = await page.$eval('[data-cta="hero"]', e => e.getBoundingClientRect().bottom <= window.innerHeight);
    if (!heroVisible && vista.nombre === 'escritorio') fallas.push('escritorio: el CTA principal queda bajo el pliegue');
    if (capturas) await page.screenshot({ path: path.join(capturas, `landing-${vista.nombre}.png`), fullPage: true });
    await page.close();
  }
  await browser.close();
  if (fallas.length) { console.error(fallas.join('\n')); process.exit(1); }
  console.log('Sitio OK');
})();
