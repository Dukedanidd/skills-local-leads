---
name: panel-leads
description: Convierte un campana.json de prospección en dos entregables — un Excel (.xlsx) con leads, playbook por segmento y resumen, y un panel admin local (un solo archivo HTML, sin servidor) con inicio "Hoy" (qué hacer hoy y a quién contactar primero), lista filtrable, pipeline tipo kanban, ficha de cada lead con icebreaker/mensaje/guiones, enlace a WhatsApp, notas y estados guardados en el navegador, y exportación. Úsala para "hazme el Excel de leads", "quiero un panel para ver mis prospectos", o como paso 5 de `prospeccion`.
---

# Excel y panel local

> **Rutas:** `$SKILL` es la carpeta de esta skill (la ruta base que aparece al cargarla). Los comandos se corren desde la carpeta del proyecto del usuario.

Entrada: `prospectos/<slug>/campana.json` (esquema en `../prospeccion/references/esquema-campana.md`).

## Generar

```bash
python3 "$SKILL/scripts/build_xlsx.py" prospectos/<slug>/campana.json
python3 "$SKILL/scripts/build_panel.py" prospectos/<slug>/campana.json
```

Salidas junto al JSON: `leads.xlsx` y `panel.html`. El Excel necesita `openpyxl` (`pip install openpyxl` si falta).

## Qué trae cada uno

**leads.xlsx**
- *Leads*: prioridad, score, segmento, nombre, ★, reseñas, zona, teléfono, link de WhatsApp, Instagram/web, Maps, por qué sí / por qué no, icebreaker, mensaje inicial, objeción probable, oferta sugerida, y columnas de seguimiento (estado con lista desplegable, fecha de contacto, próximo paso, notas). Filtros y encabezado congelado.
- *Playbook*: por segmento: por qué, dolor, valor, diferencia, canal, guiones, objeciones y cadencia.
- *Resumen*: conteos por segmento y prioridad, y el top 10.

**panel.html** (abrir con doble clic; funciona sin internet y sin servidor, en computadora y en celular)
- *Hoy* (pantalla de inicio): saludo con lo que toca hacer, ayuda de uso que se puede ocultar, indicadores (activos, A, contactados, en conversación, ganados), barra de avance por estado, "Seguimientos para hoy" (próximo paso vencido o de hoy), "Empieza por estos" (A sin contactar, por score) y avance por segmento. Todo es clicable y lleva a la lista ya filtrada.
- *Leads*: lista con búsqueda (tecla `/`), filtros por segmento, prioridad, estado y teléfono, orden por columna. Los descartados se ocultan salvo que se filtren.
- *Pipeline*: kanban por estado; se arrastran las tarjetas para cambiar el estado.
- *Ficha* (panel lateral; pantalla completa en celular): botones de WhatsApp con mensaje, llamar, Maps y redes; estado como línea de pasos; por qué sí / riesgos; icebreaker y mensaje en burbuja con copiar; seguimiento (próximo paso con atajos de fecha, notas, fecha de contacto) que se guarda solo; objeción probable con respuesta; guiones del segmento en pestañas; datos.
- *Playbook*: por segmento: por qué, dolor, valor, diferencia, oferta, canal, cuenta rápida, guiones en pestañas, objeciones y cadencia.
- **Mandarle su demo** (en la ficha): mensaje listo para mandar la demo aunque no haya habido reunión, con pestañas *Ya usa algo parecido* / *Sin reunión* / *Lo va a pensar*. Usa `mensajes_demo` de la campaña (o del segmento) y, si no hay, unos genéricos armados con el producto. El campo "¿Qué usa hoy?" personaliza el texto y se guarda (`usa_hoy`); el texto se puede editar, y "WhatsApp con este mensaje" lo abre precargado y marca la demo como enviada. Las imágenes se adjuntan a mano en el chat.
- **Demo enviada**: en la ficha, "Marcar demo enviada" registra la fecha aunque no haya reunión (p. ej. lo batearon en la llamada pero aceptó que le mandaras su tarjeta). Es independiente del estado: si estaba *nuevo* pasa a *contactado*, y si no tenía próximo paso agenda "preguntar qué le pareció" en 3 días. Se ve como etiqueta en la lista y el kanban, tiene filtro propio y un indicador en *Hoy*.
- Abrir WhatsApp desde un lead *nuevo* lo pasa a *contactado* con la fecha de hoy (el mensaje lo envía el usuario).
- Los cambios se guardan en el `localStorage` del navegador (llave = `id` de la campaña). **Exportar JSON** descarga el `campana.json` con los cambios fusionados; **Exportar CSV** para otras herramientas; **Importar avance** para restaurar en otro navegador.

### Diseño (igual para todas las campañas)

La plantilla es `assets/panel.html`; `build_panel.py` solo inyecta título y datos. No generes paneles a mano ni cambies el diseño por campaña: si algo de UI se mejora, se mejora en la plantilla y se regeneran los paneles. Reglas de la plantilla:

- Un solo archivo, sin dependencias externas (ni fuentes ni CDNs), modo claro y oscuro automático, adaptable a celular (barra inferior de pestañas).
- Todo sale de `campana.json`: nombre del producto, vendedor, segmentos (colores asignados por orden), estados. Campos que falten se ocultan, no se muestran vacíos; sirve igual para negocios (★, reseñas, teléfono) que para personas de un nicho (`perfil_url`).
- Colores con significado fijo: prioridad A verde, B ámbar, C gris, descartado rojo; cada estado tiene su color en chips, kanban y barra de avance; WhatsApp en verde.
- Textos de la interfaz en español; si el producto es para otro idioma, traduce la plantilla completa, no por campaña.

## Regenerar sin perder el avance

Los cambios del usuario viven en su navegador. Si regeneras `panel.html` con leads nuevos, siguen ahí (se fusionan por `id` de lead). Para llevar su avance al Excel: pide que use **Exportar JSON**, reemplaza `campana.json` con ese archivo y vuelve a correr `build_xlsx.py`.

## Entregar

Abre o comparte ambos archivos con el usuario. Nunca publiques el panel en internet sin que el usuario lo pida explícitamente: tiene datos de contacto.
