# Esquema de `campana.json`

Un solo archivo por campaña. Lo escriben las tres skills y lo leen los generadores del Excel y del panel. Campos opcionales pueden faltar; los generadores lo toleran.

```jsonc
{
  "id": "vuelti-chihuahua-2026-11",          // slug único; el panel lo usa como llave de localStorage
  "producto": {
    "nombre": "Vuelti",
    "propuesta": "Tarjetas de lealtad en Apple/Google Wallet…",
    "precio": "$399 MXN/mes",
    "url_demo": "https://…/demo",           // opcional
    "vendedor": "Duke"                       // quien firma los mensajes
  },
  "tipo": "b2b",                             // "b2b" | "b2c" | "mixto"
  "zona": "Chihuahua, Chih.",                // o plataforma/nicho en B2C
  "creada": "2026-11-30",
  "icp": {
    "descripcion": "…",
    "antiperfil": ["Cadenas nacionales", "…"],
    "criterios": [                           // los mismos pesos que usa score.py
      {"clave": "encaje", "peso": 30, "descripcion": "…"}
    ]
  },
  "segmentos": [
    {
      "id": "cafe",
      "nombre": "Cafeterías",
      "por_que": "Visita frecuente, ticket bajo…",          // por qué este segmento sí
      "dolor": "…",
      "valor": "…",                                        // qué gana con el producto, en su lenguaje
      "diferencia": "…",                                   // qué lo distingue de otros segmentos
      "oferta_sugerida": "Café gratis al 8º sello",
      "mejor_canal": "Visita en persona 10–11 am",
      "guiones": {
        "llamada": "…", "visita": "…", "whatsapp": "…", "dm": "…",
        "reunion": "…", "demo": "…", "cierre": "…"
      },
      "objeciones": [{"objecion": "…", "respuesta": "…"}],
      "seguimiento": [{"dia": 0, "canal": "whatsapp", "mensaje": "…"}]
    }
  ],
  "mensajes_demo": [                       // opcional: para mandar la demo sin reunión (también puede ir en cada segmento)
    {"id": "ya_tiene", "titulo": "Ya usa algo parecido", "cuando": "…", "texto": "Hola, soy {vendedor} de {producto}… ya usan {usa_hoy}… la de {negocio} 👇"}
  ],
  "leads": [
    {
      "id": "cafe-mogu-specialty-coffee",    // slug estable: segmento + nombre
      "nombre": "MOGU Specialty Coffee",
      "segmento": "cafe",
      "categoria": "Cafetería",
      "calificacion": 4.8,
      "resenas": 204,
      "direccion": "…",
      "zona": "Saucito",
      "telefono": "+526144385587",
      "whatsapp": "+526144385587",           // si se sabe que es WhatsApp; si no, igual al teléfono
      "web": "", "instagram": "", "facebook": "",
      "perfil_url": "",                      // B2C: enlace al perfil público
      "fuente": "Google Maps",
      "fuente_url": "https://www.google.com/maps/place/…",
      "sucursales": 1,
      "cadena": false,
      "senales": ["Café de especialidad", "Reseñas recientes"],   // hechos observados
      "puntos": {"encaje": 30, "tamano": 18, "actividad": 15, "contacto": 10, "senales": 8},
      "score": 81,
      "prioridad": "A",                      // A | B | C | descartado
      "por_que_si": "…",
      "por_que_no": "…",                     // riesgos o dudas
      "icebreaker": "…",
      "mensaje_inicial": "…",
      "objecion_probable": "…",
      "oferta_sugerida": "…",
      "verificar": false,                    // true si el icebreaker no tiene un dato real
      "status": "nuevo",                     // nuevo | contactado | respondio | reunion | demo | propuesta | ganado | perdido | pausa
      "notas": "",
      "proximo_paso": "",
      "proxima_fecha": "",
      "fecha_contacto": "",                 // primer contacto (lo llena el panel)
      "demo_enviada": "",                   // fecha en que se le mandó su demo (lo llena el panel)
      "usa_hoy": ""                         // qué usa hoy en lugar del producto, si lo dijo (lo llena el panel)
    }
  ]
}
```

Estados del pipeline, en orden: `nuevo → contactado → respondio → reunion → demo → propuesta → ganado`, más `perdido` y `pausa` como salidas.

`demo_enviada` es independiente del estado: registra que se le mandó su demo (p. ej. la tarjeta armada con su marca) aunque no haya habido reunión, incluso si dijo que no en la llamada. El estado `demo` es otra cosa: una demo en vivo dentro de una reunión.
