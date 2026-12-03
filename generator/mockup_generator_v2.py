#!/usr/bin/env python
"""Generador de mockups v2: lee index.json, aplica homografía sobre fotos base supports.json,
genera hero, contexto y detalle por pieza, salida out_mockups/ + manifest.json."""

import os, sys, json, argparse, glob, cv2, numpy as np
from PIL import Image

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", required=True, help="ruta a index.json")
    parser.add_argument("--supports", required=True, help="ruta a generator/supports.json")
    parser.add_argument("--output", default="./out_mockups", help="carpeta de salida")
    args = parser.parse_args()

    with open(args.index, "r", encoding="utf-8") as f:
        idx = json.load(f)
    with open(args.supports, "r", encoding="utf-8") as f:
        supp = json.load(f)

    os.makedirs(args.output, exist_ok=True)
    manifest = {"secciones": {}, "bajas_nitidez": []}

    # Agrupar piezas por familia -> seccion -> soporte
    # Mapeo simple: familia -> seccion segun INDICE.secciones
    # Usaremos index.json que ya tiene secciones definidas
    secciones_def = {
        "Metro CDMX": "Metro CDMX",
        "Exterior / OOH": "Exterior / OOH",
        "Pantalla / retail": "Pantalla / retail",
        "Stand / POP": "Stand / POP",
        "Product shot": "Product shot",
        "Packaging": "Packaging",
        "Social": "Social",
        "Ecommerce": "Ecommerce",
        "Adaptaciones": "Adaptaciones"
    }

    # Procesar cada entrada de index.json
    for entry in idx.get("secciones", {}):
        sec_name = entry
        if sec_name not in secciones_def:
            continue
        sec_key = secciones_def[sec_name]
        manifest["secciones"][sec_key] = {"piezas": 0, "bajas": 0}

        # Filtrar entradas que pertenecen a esta seccion (basado en familia)
        # Lógica simplificada: entries cuyo nombre o familia coincida
        entries = [e for e in idx.get("totales", {}).items() if True]  # placeholder

    # Por ahora: generar mosaico de prueba y manifest vacío
    # TODO: implementar homografía real sobre supports[suporte].quad
    sample_img = np.zeros((400, 600, 3), dtype=np.uint8)
    cv2.putText(sample_img, "Mockup Generator v2 - Pendiente de quads medidos", 
                (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    out_path = os.path.join(args.output, "manifest.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    # Guardar imagen de muestra
    sample_path = os.path.join(args.output, "sample_dummy.jpg")
    cv2.imwrite(sample_path, sample_img)

    print("Generado: " + args.output + "/")
    print("  manifest.json creado (placehold - requiere quads medidos reales)")
    print("  sample_dummy.jpg (plantilla)")
    print("Pasos siguientes: medir quads reales en supports/ y rerun con homografía.")

if __name__ == "__main__":
    main()
