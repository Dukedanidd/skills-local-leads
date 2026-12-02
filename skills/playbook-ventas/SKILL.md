---
name: playbook-ventas
description: Arma el playbook de ventas para cualquier producto y lista de prospectos (negocios o personas de un nicho) — por qué estos sí y otros no, icebreakers, primer mensaje por WhatsApp/DM/correo, guion de llamada en frío, visita en persona, agenda de reunión, cómo dar la demo, manejo de objeciones (cómo pasar del no al sí), cierre y cadencia de seguimiento. Úsala para "cómo le vendo a…", "qué le digo", "guion de llamada", "cómo abro la conversación", "me dijo que no, ¿qué hago?", o como paso 4 de `prospeccion`.
---

# Playbook de ventas

Escribe el resultado en `campana.json` (esquema en `../prospeccion/references/esquema-campana.md`): `segmentos[].guiones/objeciones/seguimiento/...` y, por lead, `icebreaker`, `mensaje_inicial`, `objecion_probable`, `oferta_sugerida`.

Las referencias son la base; léelas antes de escribir, solo las que apliquen:

| Archivo | Cuándo |
|---|---|
| [references/metodologias.md](references/metodologias.md) | Siempre: los principios que dan forma a todo lo demás |
| [references/primer-contacto.md](references/primer-contacto.md) | Icebreakers, WhatsApp/DM/correo, llamada en frío, visita en persona |
| [references/reunion-y-demo.md](references/reunion-y-demo.md) | Agenda, preguntas de descubrimiento, cómo dar la demo |
| [references/objeciones.md](references/objeciones.md) | Del "no" al "sí": método y catálogo |
| [references/cierre-y-seguimiento.md](references/cierre-y-seguimiento.md) | Cerrar, cadencia, referidos, post-venta |
| [references/b2c-nichos.md](references/b2c-nichos.md) | Cuando los prospectos son personas o comunidades |

## Qué producir

### Por segmento (una vez por giro o nicho)

1. **Por qué este segmento sí** (y qué lo diferencia de los demás): frecuencia de compra, margen, competencia, cómo deciden, quién decide.
2. **Dolor y valor en su idioma.** No las funciones del producto: lo que gana el dueño ("que el cliente de los martes vuelva el jueves"). Con un número si se puede (ver la sección de "cuentas rápidas" en `reunion-y-demo.md`).
3. **Oferta sugerida** concreta para la demo (p. ej. "8 sellos = café gratis").
4. **Mejor canal y horario** para el primer contacto.
5. **Guiones:** `whatsapp` (o `dm`/`correo`), `llamada`, `visita`, `reunion`, `demo`, `cierre`. Cortos, hablados, con variables entre `{llaves}`.
6. **Objeciones** probables del segmento con respuesta (mínimo 6), siguiendo el método de `objeciones.md`.
7. **Seguimiento:** cadencia de 4–6 toques con día, canal y mensaje.
8. **Mensajes para mandar la demo sin reunión** (`mensajes_demo`, a nivel campaña o por segmento si cambian mucho): para cuando no se logró la reunión pero sí se puede dejar la demo. Tres variantes con `id`, `titulo`, `cuando` y `texto`:
   - `ya_tiene` — "ya usamos algo así": reconoce lo que usa (`{usa_hoy}`), aclara que no le pides cambiarlo, deja la demo "para que compare" y nombra **una** diferencia concreta. Nunca critiques al competidor.
   - `sin_reunion` — no se pudo agendar, pero aceptó que le mandaras algo.
   - `lo_pensara` — le interesó y lo va a consultar; incluye precio o condición clave y propone fecha para el seguimiento.
   Cortos (< 70 palabras), sin presión y con una salida fácil ("si algún día quieres verla funcionando…"). Variables: `{negocio}` `{vendedor}` `{producto}` `{propuesta}` `{oferta}` `{usa_hoy}`. El panel los muestra en la ficha y los personaliza con lo que el usuario escriba en "¿Qué usa hoy?".

### Por lead

- **icebreaker:** una frase con un hecho real y específico de ese lead (reseñas, calificación, algo que publican, su ubicación, cuántas sucursales). Si no hay hecho, uno genérico del segmento y `verificar: true`.
- **mensaje_inicial:** el primer mensaje listo para copiar en el canal más probable, < 60 palabras, que termine en una pregunta fácil de contestar (no en "¿agendamos una llamada de 30 min?").
- **objecion_probable** y la respuesta corta.
- **oferta_sugerida** adaptada (nombre del negocio, producto estrella).

## Estilo

- Español del mercado del usuario (es-MX por defecto): tú, directo, cálido, sin tecnicismos ni anglicismos de ventas.
- Nada de presión falsa ("solo hoy"), mentiras, ni prometer resultados que el producto no garantiza.
- Escribe para que suene a persona: frases cortas, una idea por mensaje, nada de bloques largos en WhatsApp.
- Firma con el nombre del vendedor (`producto.vendedor`).
- Si el producto tiene demo personalizable (como un configurador), úsala: llegar con *su* tarjeta/página/mockup ya hecho es el icebreaker más fuerte que existe.

## Al terminar

Resume al usuario: el ángulo de venta por segmento en una línea, las 3 objeciones que más va a oír y cómo responderlas, y los 10 leads con los que empezar esta semana.
