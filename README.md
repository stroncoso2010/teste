# Demo Book Garnier — Sistema de Adaptación por Medio

**Repositorio:** https://github.com/stroncoso2010/teste  
**Rama:** main  
**Directorio local:** F:\Proyectos\4 almacen\MediosAlterados\DemoLoreal  

> **AVISO:** Este es un repositorio de **demonstración para brief creativo**. No contiene archivos fuentes originales (.ai, .psd, .psb, .aep, .zip, .pptx) ni archivos >100 MB. Todo el material pesado permanece en `F:\Proyectos\4 almacen\MediosAlterados\DemoLoreal`. Este repo solo tiene índice, thumbs, contactos, código y soportes base para validar el proceso de adaptacion por medio.

---

## 1. ¿Qué hay en este repositorio?

| Archivo / Carpeta | Descripción |
|---|---|
| `index.json` | Fuente de verdad. 2,054 archivos indexados, 1,809 imagenes, 46 PDF, 660 duplicados por dHash. Cada entrada: ruta, peso, ancho/alto, proporcion, familia, dHash, color dominante, miniatura. |
| `index.csv` | Mismo data que index.json en tabla CSV para Excel. |
| `INDICE.md` | Índice descriptivo legible (este documento). |
| `catalogo_secciones.txt` | Catálogo rápido de las 9 secciones del demo book. |
| `TAREAS.md` | Estado de bloques de ejecución (TAREAS 1-7). |
| `thumbs/` | 1,195 miniaturas únicas por dHash. Nunca abrir el original: mirar la miniatura. |
| `contactos/` | 66 hojas de contacto (40 piezas por hoja) para curaduría rápida. |
| `familias_ollama.json` / `ejemplo_ollama.json` | Análisis local por familia con Ollama. |
| `generator/` | Scripts Python para generar mockups y mosaicos. |
| `supports.json` | 9 fotos base de soportes reales con quads medidos (TL, TR, BR, BL). |
| `viewer/index.html` | Visor HTML que lee index.json, agrupa por sección y muestra thumbs/. Funciona en GitHub Pages. |
| `demo-brief/index.html` | Estructura de 6 secciones para brief creativo (Portada, Volumen, Mosaicos, Sistema, Heroes, Cierre). |
| `out_mockups/` | (Generado por el usuario) Mockups compuestos sobre soportes reales. |
| `mosaics/` | (Generado por el usuario) Hojas de 40 piezas cada una. |
| `manifest.json` | (Generado por el usuario) Conteo por sección y sharpness. |

---

## 2. Estructura de secciones (9)

1. **Metro CDMX** — GR_SK_271125_AJUSTE_BIOBOX_MX — andén, columna, pasillo + artes por cara.
2. **Exterior / OOH** — raíz 160625-OHH-* — valla 3.48 × 1.52 m en contexto urbano.
3. **Pantalla / retail** — db_pantalla-cerca + KV — LED en pasillo comercial.
4. **Stand / POP** — GR_SKN_040925_RENDER_SIDEKICK_SUPER_UV_MX — isla farmacia + cenefa/copete/lateral.
5. **Product shot** — recortes PNG con alpha — los 3 SKU de Super UV, sin dieline.
6. **Packaging** — PDF de cajilla + render — plano de doblado vs caja terminada.
7. **Social** — mariana, 1326489, 56578133 — campañas reales 1:1 / 4:5 / 9:16.
8. **Ecommerce** — 74643132, assetes, ENTREGA — 1.91:1 y 1:1 para Amazon / MercadoLibre.
9. **Adaptaciones** — ajustar toda la neuva lineas micelar — una pieza en 5 medidas.

---

## 3. Proporciones de imagen

| Formato | Cantidad | Uso |
|---|---|---|
| 1:1 | 822 | feed / ecommerce / marketplaces |
| 9:16 | 91 | stories / reels / TikTok |
| 4:5 | 95 | feed Instagram |
| 16:9 | 102 | video / desktop / pantalla |
| 1.91:1 | 83 | banner / link ads / ecommerce |
| 2.44:1 | 143 | valla / copete |
| 2:1 | 49 | — |
| 4:3 | 30 | — |
| 3:4 | 26 | carrusel vertical |
| Resto (15+ formatos) | 214 | — |

---

## 4. Cómo correr el generador en local

### Requisitos

```bash
pip install opencv-python pillow numpy
```

### 4.1 Generador de mockups (TAREA 2)

```bash
python generator/mockup_generator_v2.py --index index.json --supports generator/supports.json --output ./out_mockups
```

**Qué hace:**
- Lee `index.json` y `generator/supports.json`
- Deduplica por dHash (ya está hecho en el índice)
- Filtra editables y archivos >100 MB
- Clasifica por familia -> sección -> soporte por proporción
- Aplica homografía (perspectiva) sobre la foto base usando los quads medidos
- Genera 3 variantes por pieza: **hero** (dentro del quad), **contexto** (88% dentro del quad), **detalle** (zoom 160% centro)
- **Reglas de variantes:**
  - Metro / Exterior / Pantalla: solo hero
  - Producto / Packaging: hero + detalle
  - Resto: hero + contexto + detalle
- **Salida:** `out_mockups/` + `manifest.json` con conteo por sección y sharpness por pieza. Marca bajos de nitidez <80 para revisión de kiosks.

### 4.2 Generador de mosaicos (TAREA 3)

```bash
python generator/mosaic_generator.py --index index.json --thumbs thumbs --output ./mosaics
```

**Qué hace:**
- Lee `index.json` + `thumbs/`
- Agrupa por familia
- Arma hojas de 40 piezas, 8 columnas
- **Salida:** `mosaics/` + `mosaic_manifest.json`. Total esperado: 29 hojas para 1,149 unicas.

### 4.3 Visor (TAREA 4)

```bash
python -m http.server 8765  # o abrir viewer/index.html en cualquier navegador
```

- Abre `http://127.0.0.1:8765/viewer/index.html` o simplemente `viewer/index.html` en el navegador
- Lee `index.json`, deduplica por dHash, filtra editables
- Agrupa por sección con el mapeo de este README
- Muestra thumbs/, familia, tamaño, color dominante
- **No abre originales** — solo usa miniaturas y datos del índice

---

## 5. Demo Brief HTML (TAREA 5)

Abrir `demo-brief/index.html` para ver la estructura completa de 6 secciones:

1. **00 Portada** — 5 columnas: 3 SKU Super UV + Micelar + VITC. Campos de color por producto. Numeros: 2,054 archivos, 1,809 imagenes, 1,149 unicas por dHash, 660 duplicados eliminados.
2. **01 Prueba de volumen** — Tabla de familias con archivos, imagenes y que prueba cada una. Texto: index.json es fuente de verdad. No mostrar 2,000 mocks uno por uno, mostrar que los 2,000 estan mapeados, deduplicados y asignados a una casilla.
3. **02 Mosaicos** — 6 hojas completas de 40 piezas cada una = 240 visibles. Hoja 1: Micelar 1-40, Hoja 2: BIOBOX / Metro 1-40, Hoja 3: Assetes + Mariana, Hoja 4: BIFASICA + 74643132, Hoja 5: Cyber Week + Buen Fin, Hoja 6: Fructis + VITC. Cada miniatura es una pieza unica por dHash, desde thumbs/. Link al visor con las 29 hojas restantes, 1,149 unicas totales.
4. **03 Prueba de sistema** — Diagrama: 1 pieza entra, 20 salidas. Entrada: 1 KV Super UV 1:1. Motor: homografia + luz + sombra, quad medido 1 vez por soporte. Salida: Metro, OOH, POP, RRSS, Ecommerce, Pantalla, Empaque, Adaptaciones. Tabla de medios con soporte real, formato y ejemplo.
5. **04 Heroes por casilla** — Dividido por Marca / Producto / Campana / Medio, con tag visible en cada card.
6. **05 Adaptaciones masivas** — Familia de 631 de Micelar NO se muestra 1 por 1. Se muestra como sistema: 12 laminas de 1 pieza en 5 medidas, por campana y por producto. 60 salidas visibles en 12 laminas.
7. **06 Cierre para brief** — Texto: Lo que podemos hacer en la proxima campana. Entrada: 2,054 archivos. Proceso: dHash + quad + homografia. Salida: 150 heroes + 12 laminas + 29 hojas de contacto. Entrega: Behance + visor + manifest con trazabilidad por dHash. Footer: Garnier Fructis, Super UV, Micelar, VITC, Medios Alterados, L'Oreal Paris, Disenador Sergio Troncoso.

---

## 6. Estructura de repo (despues de correr los generadores)

```
demo-ai/
├── index.json, index.csv, INDICE.md (no tocar)
├── thumbs/, contactos/ (no tocar)
├── generator/
│   ├── mockup_generator_v2.py
│   ├── mosaic_generator.py
│   ├── supports.json   (9 quads medidos)
│   └── requirements.txt
├── viewer/index.html          (visora HTML, GitHub Pages)
├── demo-brief/index.html      (estructura de brief, 450 piezas visibles)
├── manifest.json              (generado por mockup_generator_v2.py)
├── out_mockups/               (generado por mockup_generator_v2.py)
├── mosaics/                   (generado por mosaic_generator.py)
├── README.md                  (este archivo)
├── .gitignore
└── supports/                  (solo 9 fotos base comprimidas, NO originales pesados)
```

---

## 7. .gitignore (recomendado)

```gitignore
# Prohibido versionar
*.ai
*.psd
*.psb
*.aep
*.zip
*.pptx
*.pdf  # solo si son >100 MB, los pequeños pueden quedarse si son referencia

# Generados (no hacer commit)
out_mockups/
mosaics/
manifest.json  # si es muy grande o se regenera cada corrida

# Python
__pycache__/
*.pyc
.env

# Credenciales
auth.json
*.key
*.token
```

---

## 8. Pasos para publicar en GitHub Pages

```bash
# 1. Crear branch gh-pages
git checkout --orphan gh-pages

# 2. Mover los archivos necesarios
mv viewer/index.html .
# Opcional: copiar out_mockups/ mosaics/ si se quiere en el sitio público

# 3. Commit y push
git add -A
git commit -m "GitHub Pages: visor y demo book"
git push origin gh-pages

# 4. Regresar a main
git checkout main
```

O simplemente abrir `viewer/index.html` doble clic desde el directorio local (no requiere GitHub Pages para verlo).

---

## 9. Referencias visuales

- Behance "Garnier Fructis - Metodo Rizos" de Camila Melendez Rios
- Behance "HairFood Campaign" de Mary Tovar - portada 5 tarros, intro bilingue, sistema por variante color, carruseles, POP, paradas, cenefa, pasillo Walmart, isla, cierre verde
- Archivos locales de referencia si existen: F:\Proyectos\4 almacen\MediosAlterados\SuperUV-Case\index.html, metro_base.jpg, k1_s.jpg, k2_s.jpg, k3_s.jpg

---

## 10. Notas finales

- **Volumen es el punto.** No reduzcan el demo a 5 heroes para que se vea bonito. El demo debe probar que el sistema aguanta 2,000 archivos.
- Si el servidor 127.0.0.1:8765 no esta corriendo, levantar con `python -m http.server 8765`.
- Si algo no esta medido, dejar placeholder y avisar, no inventar.
- README explica como replicar el proceso en la proxima campana.