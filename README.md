# skills-local-leads

Skills de **prospección y ventas** para [Claude Code](https://claude.com/claude-code). Le dices a Claude qué vendes y a quién, y te devuelve:

- una **lista de leads calificados** (negocios locales de Google Maps o personas de un nicho), con prioridad A/B/C y el porqué de cada uno;
- un **playbook de venta**: icebreaker y primer mensaje por lead, guion de llamada en frío y de visita, cómo dar la demo, respuestas a objeciones, cierre y cadencia de seguimiento;
- un **Excel** y un **panel admin local** (un solo archivo HTML) para trabajar la lista: pipeline, pendientes del día, mensajes listos para WhatsApp;
- **demos visuales** con la marca de cada prospecto (su logo, colores y fotos), listas para mandar.

Sirve para cualquier producto, B2B o B2C. Claude nunca contacta a nadie: todo mensaje es un borrador que mandas tú.

## Skills

| Skill | Para qué |
|---|---|
| `prospeccion` | El flujo completo: brief → búsqueda → shortlist → playbook → entregables, con pausas para tu visto bueno. Empieza aquí. |
| `buscar-prospectos` | Encuentra leads (Google Maps, directorios, redes, comunidades), limpia duplicados y cadenas, y puntúa con criterios ponderados. |
| `playbook-ventas` | Por qué estos sí y otros no, icebreakers, mensajes, llamada en frío, visita, reunión, demo, objeciones, cierre y seguimiento. |
| `panel-leads` | Genera `leads.xlsx` y `panel.html` (panel local con pipeline, ficha por lead, botón de WhatsApp y "demo enviada"). |
| `demo-visual` | Arma una demo con la marca del prospecto, sacada de su web o su Instagram, y entrega imágenes de presentación. |

Todas comparten un mismo archivo por campaña, `prospectos/<campaña>/campana.json` (formato en [`skills/prospeccion/references/esquema-campana.md`](skills/prospeccion/references/esquema-campana.md)).

## Instalación

### Opción 1: como plugin (recomendada)

Dentro de Claude Code:

```
/plugin marketplace add Dukedanidd/skills-local-leads
/plugin install local-leads@skills-local-leads
```

Reinicia Claude Code si te lo pide. Las skills quedan disponibles en todos tus proyectos como `local-leads:prospeccion`, `local-leads:panel-leads`, etc. Para actualizar:

```
/plugin marketplace update skills-local-leads
```

### Opción 2: copiar las skills a mano

Para todos tus proyectos:

```bash
git clone https://github.com/Dukedanidd/skills-local-leads.git
mkdir -p ~/.claude/skills
cp -R skills-local-leads/skills/* ~/.claude/skills/
```

O solo para un proyecto, desde la carpeta del proyecto:

```bash
mkdir -p .claude/skills
cp -R /ruta/a/skills-local-leads/skills/* .claude/skills/
```

Claude Code detecta las skills al abrir una sesión nueva.

## Requisitos

| Para | Necesitas |
|---|---|
| Buscar leads | Un navegador que Claude pueda manejar: el navegador integrado de la app de escritorio de Claude o la extensión Claude in Chrome |
| Excel | Python 3 y `openpyxl` (`pip install openpyxl`) |
| Panel | Nada: es un HTML que abres con doble clic |
| Demos visuales | Node 22+, Python 3 con Pillow (`pip install pillow`) y Chrome/Chromium (se detecta solo; si no tienes, `npx @puppeteer/browsers install chrome-headless-shell@stable` en la carpeta del proyecto, o define `CHROME=/ruta/al/binario`) |

## Cómo se usa

Abre Claude Code en la carpeta de tu proyecto o producto y pide algo como:

- "Búscame leads para mi producto: cafeterías y barberías en Chihuahua que les sirva una tarjeta de lealtad digital"
- "Consígueme 50 personas en Instagram que hagan cerámica y vendan en línea"
- "Arma el playbook para vender esto a dentistas"
- "Hazme el panel de leads de la campaña"
- "Genera la demo para https://www.instagram.com/<negocio>/"

Con `prospeccion`, Claude primero te propone un brief (perfil de cliente ideal, segmentos, fuentes, criterios) y espera tu visto bueno. Después busca, te enseña la shortlist y vuelve a esperar. Al final entrega:

```
prospectos/<campaña>/
├── campana.json   # todos los leads, puntajes y playbook
├── leads.xlsx     # Leads · Playbook · Resumen
├── panel.html     # panel local: Hoy, Leads, Pipeline, Playbook
└── demos/         # imágenes de las demos por prospecto
```

### El panel

Ábrelo con doble clic. La pantalla **Hoy** te dice qué hacer: seguimientos vencidos y los mejores leads que aún no contactas. En la ficha de cada lead están el porqué, el mensaje listo con botón de WhatsApp, el estado, el próximo paso con fecha y las notas. Tu avance se guarda en el navegador; usa **Exportar JSON** para respaldarlo o moverlo a otra computadora, y pásaselo a Claude para regenerar el Excel con tu avance.

### Demos para tu producto

`demo-visual` es genérica (recursos de marca, recortes, íconos, presentación), pero la parte que llena *tu* producto es un adaptador. Incluye uno de ejemplo, [`adaptadores/vuelti.mjs`](skills/demo-visual/adaptadores/vuelti.mjs), que arma tarjetas de lealtad en un builder web y captura la vista de Apple Wallet y Google Wallet. Para tu producto, pídele a Claude que escriba un adaptador tomando ese como base; la skill explica cómo.

## Privacidad y buenas prácticas

- Claude **no envía** mensajes, DMs, correos ni formularios. Tú decides a quién y cuándo.
- Solo usa datos públicos del negocio. De personas, solo su perfil público en la plataforma donde se encontraron, y el contacto va por esa misma plataforma.
- Los icebreakers se basan en hechos reales que se vieron; si no hay uno, se marcan para verificar.
- Las campañas tienen datos de contacto: no las subas a un repo público. La skill propone agregar `/prospectos/*/*` al `.gitignore` del proyecto.
- Si Google u otro sitio pide CAPTCHA o iniciar sesión, Claude se detiene y te avisa.

## Licencia

[MIT](LICENSE)
