---
name: buscar-prospectos
description: Encuentra y califica prospectos para cualquier producto: negocios locales (Google Maps, directorios, redes del negocio) o personas de un nicho (Instagram, TikTok, Reddit, comunidades, LinkedIn). Deduplica, separa cadenas, puntúa con criterios ponderados y asigna prioridad A/B/C con el porqué. Úsala para "búscame negocios que…", "encuentra gente que…", "arma una lista de prospectos", o como paso 2 de la skill `prospeccion`.
---

# Buscar y calificar prospectos

> **Rutas:** `$SKILL` es la carpeta de esta skill (la ruta base que aparece al cargarla). Los comandos se corren desde la carpeta del proyecto del usuario.

Escribe todo en `prospectos/<slug>/campana.json` (formato: `../prospeccion/references/esquema-campana.md`). Guarda los avances cada pocos segmentos; no acumules cientos de registros solo en la conversación.

## 1. Elegir fuentes

Detalle por tipo de lead en [references/fuentes.md](references/fuentes.md). Resumen:

- **Negocios locales (B2B):** Google Maps primero (calificación, reseñas, teléfono, web, dirección en un solo lugar). Después la web o Instagram del negocio para señales. Directorios (Sección Amarilla, Fresha, Booksy, Foursquare) para giros que Maps cubre mal.
- **Empresas medianas / B2B no local:** web de la empresa, LinkedIn de la empresa, directorios de cámaras o asociaciones, listas de expositores de ferias.
- **Personas de un nicho (B2C):** hashtags y cuentas en Instagram/TikTok, subreddits, servidores de Discord públicos, grupos y foros, comentarios en creadores grandes del nicho, Product Hunt / Indie Hackers para builders. Solo datos públicos del perfil; el contacto va por la plataforma.

## 2. Extraer

### Google Maps con el navegador integrado

Usa la skill del navegador disponible. Las búsquedas sin coordenadas se sesgan a la última vista del mapa: fija el centro en la URL.

```
https://www.google.com/maps/search/<giro>+<ciudad>/@<lat>,<lng>,12z
```

Luego ejecuta los snippets de [scripts/maps.js.md](scripts/maps.js.md) con la herramienta de JavaScript del navegador:

- **Lista:** desplaza el panel de resultados y devuelve una fila por negocio (nombre, calificación, reseñas, categoría · dirección). Unos 40–60 por búsqueda.
- **Ficha:** para cada lead de la shortlist, busca su nombre y saca teléfono, web/Instagram y dirección completa.

Mete varias búsquedas en un solo `browser_batch` (navigate + javascript por cada una) para ahorrar viajes. Si Google muestra un CAPTCHA o pide iniciar sesión, detente y avisa: no lo resuelvas tú.

### Otras fuentes

Lee la página como texto (`get_page_text`) antes que con capturas. Respeta las reglas de cada sitio; si uno bloquea el acceso automatizado, usa otra fuente.

## 3. Limpiar

- **Dedupe:** mismo nombre normalizado + misma dirección o teléfono = mismo lead. El mismo nombre con varias direcciones = una cadena local: un solo lead con `sucursales: N` (contactas al dueño una vez).
- **Cadenas y franquicias:** nacionales o de corporativo → `cadena: true`, normalmente descartadas (deciden fuera de la ciudad). Cadenas locales de 2–5 sucursales suelen ser los mejores leads: un sí multiplica.
- **Fuera de perfil:** proveedores, escuelas del giro, negocios cerrados, sin reseñas ni presencia → `prioridad: "descartado"` con motivo en `por_que_no`.

## 4. Puntuar

Criterios por defecto (ajusta pesos en el brief; guárdalos en `icp.criterios`). Rúbrica detallada en [references/scoring.md](references/scoring.md).

| Criterio | Peso | Qué mide |
|---|---|---|
| encaje | 30 | Qué tanto el producto resuelve algo de este segmento/lead |
| tamano | 20 | Volumen de clientes o audiencia (reseñas, seguidores) en el punto dulce: ni muy chico ni corporativo |
| actividad | 20 | Calidad y vida reciente: calificación, reseñas, publicaciones |
| contacto | 15 | Qué tan fácil es llegar: WhatsApp, IG activo, ubicación visitable |
| senales | 15 | Señales de compra: ya usa algo parecido (tarjetas de papel, promos), invierte en marca, abrió hace poco, se queja del problema |

Llena `puntos` por lead y corre:

```bash
python3 "$SKILL/scripts/score.py" prospectos/<slug>/campana.json
```

El script suma, asigna prioridad (A ≥ 70, B ≥ 50, C el resto; `cadena` nacional o `descartado` se respetan) y ordena. Imprime un resumen por segmento.

Calibra los cortes con `--a` y `--b` para que **A sea el ~25–35% de la lista**: si casi todos salen A, la prioridad no sirve para decidir a quién llamar primero (en una lista ya filtrada, `--a 80 --b 68` suele funcionar).

## 5. Explicar

Cada lead A y B lleva `por_que_si` (una o dos frases con hechos: "4.9★ con 551 reseñas, panadería artesanal de un solo local, clientela que vuelve diario") y `por_que_no` (el riesgo real: "muy chico", "parece cadena", "sin teléfono"). Esto es lo que el usuario usa para decidir a quién llamar primero.

## 6. Mostrar la shortlist

Tabla por segmento con los A, conteo de B/C/descartados y motivos de descarte agrupados. Pide visto bueno antes de completar contactos de todos.
