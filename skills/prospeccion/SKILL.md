---
name: prospeccion
description: Flujo completo de prospección y venta para cualquier producto, B2B (negocios) o B2C (personas de un nicho). Define el cliente ideal, busca y califica leads, arma el playbook de ventas (icebreakers, mensajes, llamada en frío, visita, reunión, demo, objeciones, cierre, seguimiento) y entrega un Excel y un panel admin local. Úsala cuando pidan "búscame leads", "consígueme clientes para X", "a quién le vendo esto", "arma una campaña de prospección" o "cómo le vendo a estos".
---

# Prospección de punta a punta

Esta skill orquesta las skills hermanas. Cada una se puede usar sola:

| Paso | Skill | Produce |
|---|---|---|
| Encontrar y calificar | `buscar-prospectos` | `campana.json` con leads puntuados |
| Cómo venderles | `playbook-ventas` | playbook por segmento + mensajes por lead dentro de `campana.json` |
| Entregables | `panel-leads` | `leads.xlsx` + `panel.html` (panel admin local) |
| Demo por lead (opcional) | `demo-visual` | imágenes con la marca de cada prospecto, listas para mandar |

Todo vive en una carpeta de campaña: `prospectos/<slug-campana>/` dentro del proyecto actual (o donde el usuario diga). El formato de `campana.json` está en [references/esquema-campana.md](references/esquema-campana.md); las tres skills leen y escriben ese mismo archivo.

## Reglas que no se negocian

- **Plan antes de actuar.** Antes de buscar nada, presenta el brief (paso 1) y espera el visto bueno. Vuelve a pedirlo con la shortlist (paso 3).
- **Nunca contactes a nadie.** Todo mensaje, llamada o visita es un borrador para que el usuario lo haga. No envíes WhatsApp, DMs ni correos, ni llenes formularios de contacto.
- **Datos públicos y de negocio.** Para negocios: datos del perfil público del negocio (Maps, web, redes del negocio). Para personas: solo su perfil público en la plataforma donde se les encontró (usuario, enlace, tema), y el contacto va por esa plataforma. No busques teléfonos, correos ni domicilios personales, ni cruces fuentes para armar perfiles de individuos.
- **Los datos de la campaña no van a git.** Agrega al `.gitignore` del proyecto `/prospectos/*/*` (contactos, Excel, panel, `campana.json`). Las imágenes de `demos/` pueden subirse si el usuario lo quiere: en ese caso agrega también `!/prospectos/*/demos/`. Pregúntale antes de dejarlas fuera o dentro.
- **Honestidad en los mensajes.** Los icebreakers se basan en hechos observados (reseñas, calificación, lo que publican), nunca inventados. Si no hay un dato real, el icebreaker lo dice genérico y marca `"verificar": true`.

## Flujo

### 1. Brief (requiere visto bueno)

Lee lo que haya del producto: README, spec, landing, precios, o lo que el usuario cuente. Propón en un mensaje corto:

- **Producto y propuesta de valor** en una frase, precio y modelo de cobro.
- **Tipo de lead:** negocios (B2B), personas de un nicho (B2C) o ambos.
- **Perfil de cliente ideal (ICP)** y **segmentos** (giros, nichos, roles) con por qué cada uno.
- **Antiperfil:** a quién NO buscar y por qué (cadenas, franquicias, cuentas inactivas, etc.).
- **Fuentes** que vas a usar (ver `buscar-prospectos`).
- **Criterios de puntuación** y pesos.
- **Cantidad** objetivo y zona o plataforma.
- **Entregables** y carpeta destino.

Pregunta: "¿Le doy así o ajustamos algo?".

### 2. Buscar → `buscar-prospectos`

Sigue esa skill. Guarda los crudos en `campana.json` conforme avanzas (no los dejes solo en la conversación: si la sesión se corta, se pierden).

### 3. Shortlist (requiere visto bueno)

Corre el scoring y enseña: cuántos encontraste, cuántos descartaste y por qué, y la tabla de prioridad A por segmento. Pregunta si avanzas a completar contactos y armar el playbook.

### 4. Playbook → `playbook-ventas`

Playbook por segmento y mensajes por lead.

### 5. Entregables → `panel-leads`

Genera `leads.xlsx` y `panel.html`, ábrelos o compártelos con el usuario, y resume: top 10 para contactar esta semana, por qué esos, y el primer paso concreto.

### 6. Demos personalizadas → `demo-visual` (cuando el usuario elija a quién)

Para los leads que el usuario vaya a contactar (empieza por los A), arma su demo con su marca y entrégale las imágenes. No la hagas para toda la lista de golpe: pide para cuáles.

## Al reanudar una campaña

Si ya existe `prospectos/<slug>/campana.json`, léelo primero: respeta `status` y `notas` que el usuario haya puesto (el panel exporta un `campana.json` actualizado; si el usuario lo descarga, pídele que lo ponga en la carpeta y fusiona por `id`).
