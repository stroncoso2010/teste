# TAREAS — Demo Book Super UV

**Estado:** ACTIVO
**Última actualización:** 2026-12-02

## Objetivo
Demo book de diseño (Behance-style) para Garnier Super UV y materiales asociados.
Imagen primero, texto mínimo, siempre mockup o product shot; nunca arte plano suelto
ni dieline presentada como producto.

## Bloques de 8 (ejecución)
1. [x] Bloque 1 — Indexar DemoLoreal sin abrir .ai/.psd/>100 MB → `indice/index.json`, `index.csv`, `INDICE.md`, `thumbs/`, `contactos/`
2. [x] Bloque 2 — Analizar `ejemplo/` en 5 bloques con Ollama local → `indice/ejemplo_ollama.json`
3. [x] Bloque 3 — Clasificar 2,054 archivos por familia/proporción/uso con Ollama (`familias_ollama.json`)
4. [x] Bloque 4 — Curar ~20 piezas por sección, eliminando planos duplicados → `demo-book-super-uv/assets/*`
5. [x] Bloque 5 — Generar escenarios ComfyUI (SDXL-Turbo CPU) y componer el KV real con perspectiva
6. [x] Bloque 6 — Andén/pasillo/columna Metro CDMX; valla, pantalla, isla POP; product shot; dieline vs render
7. [ ] Bloque 7 — HTML final del demo book, composiciones de 1 a 5 imágenes por sección
8. [ ] Bloque 8 — Revisión visual en navegador y ajustes finales

## Bloques de 5 (análisis)
1. [x] Bloque A — Example: jerarquía, recortes, micro-captions, sin specs
2. [x] Bloque B — Proporción del diseño dentro del mockup (60–70%)
3. [x] Bloque C — Separar producto vs dieline/PDF de doblado
4. [x] Bloque D — Multiplataforma: una pieza en 5 medidas
5. [x] Bloque E — Metro CDMX: azulejo beige, lámparas, andén, columna

## Decisiones cerradas
- Ollama no genera imágenes; ComfyUI + SDXL-Turbo en CPU es la ruta local.
- La IA crea el entorno; el KV real se compone encima (perspectiva + luz heredada).
- Sin tablas de especificaciones en el demo book.
- No se entregan `.ai/.psd` ni archivos >100 MB.

## Próximo paso
Bloque 7: escribir `demo-book-super-uv/index.html` con las composiciones.

## Bitácora
- 2026-12-02 · Bloques 1–6 completos · chat actual
