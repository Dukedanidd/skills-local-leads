---
name: demo-visual
description: Arma una demo personalizada para un prospecto con su propia marca (logo, colores, fotos sacados de su web o su Instagram público), la genera en el producto (por ejemplo el builder de tarjetas de Vuelti) y entrega imágenes listas para mandar por WhatsApp o DM — una presentación con todas las vistas y cada vista con fondo de su marca. Úsala para "hazle la demo a X", "genera la card/tarjeta de este negocio", "sácale capturas bonitas para mandárselas", o después de `playbook-ventas` cuando el mensaje promete "ya te armé cómo se vería".
---

# Demo visual por prospecto

> **Rutas:** `$SKILL` es la carpeta de esta skill (la ruta base que aparece al cargarla). Los comandos se corren desde la carpeta del proyecto del usuario.

Una demo con su logo convierte más que cualquier explicación: el prospecto se ve a sí mismo usando el producto. Esta skill la arma en 4 pasos y deja las imágenes finales en `prospectos/<campaña>/demos/` (esa carpeta puede ir al repo si el usuario quiere; el resto de la campaña no).

Requisitos: Node 22+, Python 3 con Pillow, y un Chrome/Chromium (`scripts/cdp.mjs` lo encuentra solo: `$CHROME`, el Chrome headless de Remotion o Playwright del proyecto, o Chrome instalado).

## Reglas

- **No envíes nada.** La demo se arma y se captura, pero no se manda la solicitud del builder ni se contacta al negocio. Si el builder tiene un paso de "tus datos"/"enviar", detente antes.
- **Solo material público del negocio:** su web, su perfil público de Instagram/Facebook del negocio, su ficha de Maps. Nada de cuentas personales, y no inicies sesión en Instagram para ver más.
- Las imágenes bajadas (logos y fotos originales) van a una carpeta temporal, nunca al repo; al repo solo llegan las demos terminadas en `demos/`. Avísale al usuario que, si cierra, pida el logo en buena calidad: lo de Instagram viene a 150 px.
- Los textos de la demo deben ser verdad: recompensa y condiciones razonables para su giro y precio (si su servicio cuesta $350, "corte gratis cada 6" es razonable; "cada 3" no).

## 1. Recursos de marca

```bash
node "$SKILL/scripts/assets.mjs" "https://su-web.com" <tmp>/<negocio>
node "$SKILL/scripts/assets.mjs" "https://www.instagram.com/<usuario>/" <tmp>/<negocio>
python3 "$SKILL/scripts/hoja.py" <tmp>/<negocio>      # → _hoja.jpg numerada
```

`assets.mjs` baja logo/foto de perfil, imágenes grandes, og:image e ícono, y en `meta.json` deja los **colores más usados** de la página y el texto (servicios y precios sirven para la recompensa). Abre `_hoja.jpg` para elegir:

- **Logo:** el de la web en PNG si existe; si no, la foto de perfil de Instagram.
- **Colores:** el fondo de su header o sus botones (no adivines: toma el hex de `meta.json` o del logo). Un color oscuro de marca + un acento (dorado, cobre, blanco) casi siempre se ve premium.
- **Foto de banner:** su local, su producto estrella o el resultado del servicio (uñas, corte, platillo), sin texto encima. Evita flyers con letras.

Recorta el banner en franja y revisa que el motivo quede centrado (ajusta `--y`):

```bash
python3 "$SKILL/scripts/banner.py" <foto> <tmp>/<negocio>/banner.jpg --y 0.4 [--x0 0 --x1 0.6]
```

Si el producto no tiene un ícono para su giro, dibuja uno: `python3 scripts/icono.py esmalte "#c2185b" icono.png` (formas: esmalte, tijeras, taza, diente, pesa, pata, hoja, gota, corazon, estrella, matraz). Usa el color de la marca si el sello es un círculo claro.

## 2. Generar la demo en el producto

Cada producto necesita un **adaptador**: un script que abre su builder o demo, la llena con la config y captura cada vista. Hay uno:

| Adaptador | Producto | Qué captura |
|---|---|---|
| `adaptadores/vuelti.mjs` | Vuelti (tarjetas de lealtad en Wallet) | la tarjeta en Apple Wallet y en Google Wallet, a 3x |

```bash
node "$SKILL/adaptadores/vuelti.mjs" <tmp>/<negocio>/config.json
```

La config está documentada al inicio del adaptador. Captura solo la tarjeta, con fondo transparente (sin el marco ni la sombra del preview), así que sirve con tarjetas de cualquier color, también claras. Si el logo del negocio es oscuro, usa una tarjeta clara (en Google Wallet el logo va sobre un círculo blanco y uno blanco no se vería). Consejos de Vuelti: nombre corto (≤ 16 letras, si no se encima con "Vence"); 6 sellos caben en una fila y dejan ver el banner; si el sello es blanco, el ícono propio debe ser de color.

**Para otro producto**, copia `vuelti.mjs` como base: usa `open()`/`goto()`/`run()`/`shot()` de `scripts/cdp.mjs`, llena el formulario con setters nativos + eventos `input`/`change` (funciona con React), sube archivos con `DataTransfer`, y captura el elemento de la vista previa por su rectángulo. Si el producto no tiene builder, captura una página o un mockup HTML que armes con su marca.

## 3. Presentación

```bash
python3 "$SKILL/scripts/presentar.py" --out prospectos/<campaña>/demos --slug <negocio> \
  --img <negocio>-apple-wallet.png "Apple Wallet" --img <negocio>-google-wallet.png "Google Wallet" \
  --etiqueta "MOGU CAFÉ  ·  TARJETA DE LEALTAD" \
  --titulo "Tu tarjeta de sellos, en el celular de tus clientes" \
  --pie "Café gratis al juntar 8 sellos  ·  sin app  ·  powered by Vuelti" \
  --fondo "#0e0d0c" --brillo "#7a5536" --acento "#d9b48a"
```

Recorta solo el elemento (quita el marco del builder), le pone sombra y esquinas, y genera `<slug>-presentacion.png` (todas lado a lado, 2400×1800) y `<slug>-<vista>-fondo.png` por vista. Colores: `--fondo` un tono muy oscuro de su marca, `--brillo` su color principal, `--acento` un tono claro para la etiqueta.

## 4. Revisar y entregar

Abre cada imagen antes de entregarla y revisa: logo legible, ícono visible sobre el sello, banner sin cortes feos, bordes sin restos del marco, textos que no se enciman. Corrige y regenera; no entregues la primera versión sin verla.

Entrega las imágenes al usuario y, si hay panel de la campaña, recuérdale que al mandarla marque **"Demo enviada"** en la ficha del lead (agenda solo el seguimiento a 3 días).
