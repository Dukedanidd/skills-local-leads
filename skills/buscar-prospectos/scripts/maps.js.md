# Snippets para Google Maps

Pégalos como `text` de la herramienta de JavaScript del navegador (son de inspección: solo leen la página). Van después de un `navigate`.

## Lista de resultados

Después de navegar a `https://www.google.com/maps/search/<consulta>/@<lat>,<lng>,12z`:

```js
await new Promise(r=>setTimeout(r,2500));
const feed=document.querySelector('div[role=feed]');
for(let i=0;i<8;i++){ if(feed) feed.scrollTop=feed.scrollHeight; await new Promise(r=>setTimeout(r,1500)); }
[...new Map([...document.querySelectorAll('a.hfpxzc')].map(a=>{
  const card=a.closest('div[role=article]')||a.parentElement;
  const t=card.innerText.split('\n').map(s=>s.trim()).filter(Boolean);
  const rv=card.innerText.match(/(\d\.\d)\s*\(([\d,.]+)\)/);
  const line=(t.find(s=>s.includes(' · '))||'').replace(/ · +· /,' · ');
  return [a.getAttribute('aria-label')+line,
    [a.getAttribute('aria-label'), rv?rv[1]:'', rv?rv[2].replace(/[,.]/g,''):'', line].join('\t')];
})).values()].join('\n')
```

Devuelve `nombre<TAB>calificación<TAB>reseñas<TAB>categoría · dirección`, una línea por negocio.

## Ficha de un negocio

Después de navegar a `https://www.google.com/maps/search/<nombre>+<ciudad>/@<lat>,<lng>,12z`:

```js
await new Promise(r=>setTimeout(r,2500));
const f=document.querySelector('a.hfpxzc');
if(f && !document.querySelector('[data-item-id^="phone"]')){ f.click(); await new Promise(r=>setTimeout(r,3000)); }
const ph=document.querySelector('[data-item-id^="phone"]');
const w=document.querySelector('a[data-item-id="authority"]');
const ad=document.querySelector('[data-item-id="address"]');
[document.querySelector('h1')?.innerText,
 ph?ph.getAttribute('data-item-id').replace('phone:tel:',''):'',
 w?w.href:'',
 ad?ad.getAttribute('aria-label'):'',
 location.href.split('?')[0]].join(' | ')
```

Devuelve `nombre | teléfono | web | dirección | url`. Revisa que el nombre coincida: si la búsqueda cayó en otro negocio, afina la consulta con la calle.

Los selectores (`a.hfpxzc`, `data-item-id`) son de Google y pueden cambiar; si salen vacíos, inspecciona con `read_page` y ajusta.
