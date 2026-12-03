# ÍNDICE MAESTRO — Demo Book Garnier Super UV

**Generado:** 2026-12-03 · **Raíz:** `F:\Proyectos\4 almacen\MediosAlterados\DemoLoreal`  
**Índice:** `F:\Proyectos\4 almacen\MediosAlterados\demo-ai\indice\`

---

## 1. Resumen ejecutivo

| Métrica | Valor |
|---|---:|
| Archivos totales indexados | 2,054 |
| Imágenes totales | 1,809 |
| PDF totales | 46 |
| Duplicados detectados (dHash) | 660 |
| Peso total aproximado | ~9.8 GB |
| Familias detectadas | 32 bloques |
| Secciones del demo book | 9 |

> **Regla de uso:** Nunca abrir `.ai`, `.psd`, `.psb`, `.aep`, `.zip`, `.pptx` ni archivos > 100 MB. Usar siempre las miniaturas de `thumbs/` y las hojas de contacto de `contactos/` para decidir qué muestra el demo book.

---

## 2. Estructura de archivos

```
DemoLoreal/                      # Fuente original (2,054 archivos)
├── 1326489\                     # Familia: micelar / piel
├── 1654327\                     # Familia: ropa / vestidos
├── 2984653\                     # Familia: cámara / visor / fotografía
├── 39654987\                    # Familia: mini / minis
├── 4688646465\                  # Familia: cámara / visor / pantallas grandes y móviles
├── 5312687\                     # Familia: armada / oferta
├── 564531231\                   # Familia: carpeta / valentines
├── 564589497\                   # Familia: 1242 / 300
├── 56578133\                    # Familia: cámara / fotografía alta resolución
├── 56764321\                    # Familia: 2 / 3
├── 63213545\                    # Familia: cámara / visor / luz
├── 64987\                       # Familia: carpa / trucks / superuv / garnier
├── 74643132\                    # Familia: ropa deportiva / vestidos y accesorios
├── 9879464\                     # Familia: cámara / fotografía / estilo / módulo
├── ajustar toda la neuva lineas micelar\   # 631 archivos (adaptaciones)
├── assetes\                     # 122 archivos (ropa / vestido)
├── BIFASICA.V2\                 # 100 archivos (carrusel / fija)
├── ENTREGA\                     # 299 archivos (editable, amazon, instagram, meli, tiktok, video, mailing)
├── ejemplo\                     # 2 archivos (referencia visual)
├── Final\                       # 8 archivos (7 PDF, 1 imagen)
├── FINALES\                     # 10 archivos (6 imágenes, 3 PDF, 1 editable)
├── GR_SK_271125_AJUSTE_BIOBOX_MX\   # 213 archivos (Metro CDMX)
├── GR_SKN_040925_RENDER_SIDEKICK_SUPER_UV_MX\  # 9 archivos (POP / sidekick)
├── JPG\                         # 12 archivos
├── JPG.X1500\                   # 12 archivos
├── V3\                          # 22 archivos
├── mariana\                     # 114 archivos (cámara / fotografía / papel / mural)
└── archivos sueltos en raíz     # 110 archivos (86 imágenes, 13 PDF, 1 editable)

demo-ai/
├── indice/                      # Índice generado (esta carpeta)
│   ├── index.json               # Fuente de verdad (JSON)
│   ├── index.csv                # Misma data en tabla (CSV/Excel)
│   ├── INDICE.md                # Este documento (legible por humanos)
│   ├── catalogo_secciones.txt   # Catálogo rápido de 9 secciones
│   ├── TAREAS.md                # Estado de bloques de ejecución
│   ├── ejemplo_ollama.json      # Análisis de ejemplo (Ollama)
│   ├── familias_ollama.json     # Análisis por familia (Ollama)
│   ├── thumbs/                  # 1,195 miniaturas (clave = dHash)
│   └── contactos/               # 66 hojas de contacto (40 piezas por hoja)
├── assets/                      # Assets curados para el demo book
│   ├── cur/                     # 8 categorías curadas (ver manifiesto.json)
│   ├── metro/                   # 16 selects curados (Metro CDMX)
│   ├── pop/                     # 3 selects curados (POP / sidekick)
│   ├── superuv/                 # 3 selects curados (OOH VITC / Influencer / Acné)
│   ├── social/                  # 18 selects curados (campañas reales)
│   ├── ecommerce/               # 18 selects curados (Amazon / Meli / links)
│   ├── pack/                    # 14 selects curados (cajas, charolas, laterales)
│   ├── formatos/                # 12 selects curados (adaptaciones 5 medidas)
│   └── mock/                    # 5 mockups de escenario (anden, isla, pantalla, stand, producto)
├── manifest.json                # Manifiesto de assets curados (8 categorías)
├── selects.json                 # Selecciones curadas con rutas, pesos y ratios
└── index.html                   # Demo book HTML (BLOQUE 7 pendiente)
```

---

## 3. Secciones del demo book (9 secciones)

Cada sección mapea a **familias de origen** de `DemoLoreal` y define qué mostrar, en qué proporción y con qué peso aproximado.

| # | Sección | Familias de origen | Imágenes | PDF | Peso (MB) | Qué mostrar |
|---|---|---|---:|---:|---:|---|
| 1 | Metro CDMX | `GR_SK_271125_AJUSTE_BIOBOX_MX` | 213 | 3 | 3,600 | Andén, columna, pasillo + artes por cara. Escenario real Metro CDMX. |
| 2 | Exterior / OOH | `(raíz)` | 110 | 13 | 1,200 | Valla 3.48 × 1.52 m en contexto urbano (`160625-OHH-*`). |
| 3 | Pantalla / retail | `74643132`, `1326489`, `564589497` | 181 | 0 | 252,400 | LED en pasillo comercial. Proporciones 16:9. |
| 4 | Stand / POP | `GR_SKN_040925_RENDER_SIDEKICK_SUPER_UV_MX`, `Final` | 15 | 5 | 206,100 | Isla farmacia + cenefa/copete/lateral. |
| 5 | Product shot | `JPG`, `JPG.X1500`, `ejemplo`, `564531231`, `5312687` | 40 | 0 | 120,660 | Recortes PNG con alfa, 3 SKU de Super UV, sin dieline. |
| 6 | Packaging | `(raíz)`, `FINALES`, `Final`, `GR_SKN_...`, `ejemplo` | 135 | 24 | 1,783,200 | PDF de cajilla + render. Plano de doblado vs caja terminada. |
| 7 | Social | `mariana`, `1326489`, `56578133` | 203 | 0 | 127,700 | Campañas reales 1:1 / 4:5 / 9:16 (Instagram, Facebook, TikTok). |
| 8 | Ecommerce | `74643132`, `assetes`, `ENTREGA` | 504 | 2 | 3,827,000 | 1.91:1 y 1:1 para Amazon / MercadoLibre. |
| 9 | Adaptaciones | `ajustar toda la neuva lineas micelar` | 631 | 0 | 382,500 | Una pieza en 5 medidas diferentes. |

**Totales:** 2,054 archivos · 1,809 imágenes · 46 PDF · ~9.8 GB

---

## 4. Proporciones de imagen (para layout del demo book)

| Formato | Cantidad | Uso sugerido en demo book |
|---|---:|---|
| 1:1 | 822 | Feed / ecommerce / marketplaces |
| 9:16 | 91 | Stories / reels / TikTok |
| 4:5 | 95 | Feed Instagram |
| 16:9 | 102 | Video / desktop |
| 1.91:1 | 83 | Banner / link ads |
| 3:4 | 26 | Carrusel vertical |
| 2.44:1 | 143 | — |
| 2:1 | 49 | — |
| 4:3 | 30 | — |
| Otros (15+ formatos) | 214 | Usar solo si justifica composición |

---

## 5. Familias detectadas por Ollama (análisis automático)

El archivo `familias_ollama.json` contiene el análisis local por familia. Familias con campaña identificada:

| Familia | Campaña detectada | Tipo | Uso sugerido |
|---|---|---|---|
| `1326489` | micelar | piel | Demo book |
| `56578133` | cámara | fotografía | Alta resolución |
| `64987` | carpa / trucks | superuv / garnier | Demo book |
| `GR_SKN_040925_RENDER_SIDEKICK_SUPER_UV_MX` | super | que pieza es | POP / sidekick |
| `GR_SK_271125_AJUSTE_BIOBOX_MX` | biopox / biobox | que pieza es | Metro CDMX |
| `mariana` | cámara / fotografía | papel / mural | Rostro / decoración |
| `ajustar toda la neuva lineas micelar` | micelar (clásica, salicílico, pureactive, rosas, VITC, serum acné) | que pieza es / piel / serum | Adaptaciones 5 medidas |
| `assetes` | ropa | vestido | Demo book |
| `74643132` | ropa deportiva | vestidos y accesorios | Eventos deportivos |

> Las familias con análisis genérico (`que pieza es`, `para que sirve en un demo book`) requieren revisión manual antes de incluirse en el demo book.

---

## 6. Cómo usar este índice

1. **Para decidir visual:** nunca abras el original. Mira primero la miniatura en `thumbs/` (clave = dHash) o la hoja de contacto en `contactos/`.
2. **Para curar selecciones:** usa `selects.json` y `manifest.json` que ya tienen 8 categorías curadas con rutas, pesos y ratios.
3. **Para el demo book HTML:** la fuente de verdad es `index.json`. Cada entrada trae ruta, peso, ancho/alto, proporción, familia, dHash, color dominante y miniatura.
4. **Para Excel:** usa `index.csv` (misma data en tabla).
5. **Qué NO tocar:** `.ai`, `.psd`, `.psb`, `.aep`, `.zip`, `.pptx`, archivos > 100 MB.

---

## 7. Estado de ejecución (TAREAS.md)

| Bloque | Tarea | Estado |
|---|---|---|
| 1 | Indexar DemoLoreal (sin abrir .ai/.psd/>100 MB) | ✅ Completado |
| 2 | Analizar `ejemplo/` en 5 bloques con Ollama | ✅ Completado |
| 3 | Clasificar 2,054 archivos por familia/proporción/uso | ✅ Completado |
| 4 | Curar ~20 piezas por sección, eliminar planos duplicados | ✅ Completado |
| 5 | Generar escenarios ComfyUI y componer KV real con perspectiva | ✅ Completado |
| 6 | Andén/pasillo/columna Metro; valla, pantalla, isla POP; product shot; dieline vs render | ✅ Completado |
| 7 | **HTML final del demo book** (composiciones 1-5 imágenes por sección) | ⏳ **PENDIENTE** |
| 8 | **Revisión visual en navegador y ajustes finales** | ⏳ **PENDIENTE** |

**Próximo paso:** Escribir `demo-ai/index.html` (Bloque 7) usando las selecciones curadas de `selects.json` y `manifest.json`, con las 9 secciones definidas arriba.

---

## 8. Decisiones cerradas (no reabrir)

- Ollama **no genera imágenes**; ComfyUI + SDXL-Turbo en CPU es la ruta local para escenarios.
- La IA crea el entorno; el KV real se compone encima (perspectiva + luz heredada).
- **Sin tablas de especificaciones** en el demo book.
- No se entregan `.ai/.psd` ni archivos > 100 MB.
- Imagen primero, texto mínimo; siempre mockup o product shot; nunca arte plano suelto ni dieline presentada como producto.
- Un proyecto = un chat. No abrir chats paralelos para el mismo demo book.

---

## 9. Archivos de referencia rápida

| Archivo | Propósito |
|---|---|
| `index.json` | Fuente de verdad para el demo book HTML |
| `index.csv` | Misma data para importar a Excel/Sheets |
| `catalogo_secciones.txt` | Resumen rápido de las 9 secciones |
| `TAREAS.md` | Estado de bloques y bitácora |
| `selects.json` | Selecciones curadas con rutas absolutas |
| `manifest.json` | Manifiesto de assets por categoría (8 categorías) |
| `thumbs/` | Miniaturas por dHash para decisión visual rápida |
| `contactos/` | Hojas de contacto por familia (40 piezas c/u) |

---

> Este índice es descriptivo y operativo. La curaduría visual final vive en `demo-ai/selects.json` y el resultado final en `demo-ai/index.html` (Bloque 7 pendiente).