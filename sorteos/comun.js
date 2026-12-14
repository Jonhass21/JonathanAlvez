// Funciones compartidas por la página pública y el panel
window.S = (() => {
  const $ = id => document.getElementById(id);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  const pad = (n, hasta) => String(n).padStart(Math.max(2, String(hasta).length), '0');
  const range = s => { const a = []; for (let i = s.desde; i <= s.hasta; i++) a.push(i); return a; };
  const fmtDate = d => { if (!d) return ''; const [y, m, dd] = d.split('-').map(Number); return new Date(y, m - 1, dd).toLocaleDateString('es-AR', {day:'numeric', month:'long', year:'numeric'}); };
  const fmtTs = t => t ? new Date(t).toLocaleString('es-AR', {day:'numeric', month:'short', hour:'2-digit', minute:'2-digit'}) : '';
  const money = v => Number(v || 0).toLocaleString('es-AR', {style:'currency', currency:'ARS', maximumFractionDigits:2});
  const waNum = t => String(t || '').replace(/\D/g, '');
  const waLink = (tel, msg) => 'https://wa.me/' + waNum(tel) + '?text=' + encodeURIComponent(msg);
  function toast(m) { const t = $('toast'); t.textContent = m; t.classList.add('on'); clearTimeout(toast.h); toast.h = setTimeout(() => t.classList.remove('on'), 2800); }
  function client() {
    const c = window.SORTEOS_CONFIG || {};
    if (!c.url || !c.key || !window.supabase) return null;
    return window.supabase.createClient(c.url, c.key);
  }
  return {$, esc, pad, range, fmtDate, fmtTs, money, waNum, waLink, toast, client};
})();
// En pantallas chicas, las tablas .stack muestran el nombre de cada columna al lado del dato
new MutationObserver(() => { for (const c of document.querySelectorAll('.stack td:not([data-l])')) { let i = 0, p = c; while ((p = p.previousElementSibling)) i += p.colSpan; c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || ''; } }).observe(document, {childList: true, subtree: true});
