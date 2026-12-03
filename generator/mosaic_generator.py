#!/usr/bin/env python
"""Generador de mosaicos: lee index.json + thumbs/, agrupa por familia, arma hojas de 40 piezas."""

import os, json, cv2, numpy as np
from PIL import Image

def main():
    parser = __import__('argparse').ArgumentParser()
    parser.add_argument("--index", required=True)
    parser.add_argument("--thumbs", default="thumbs")
    parser.add_argument("--output", default="./mosaics")
    args = parser.parse_args()

    with open(args.index, "r", encoding="utf-8") as f:
        idx = json.load(f)

    os.makedirs(args.output, exist_ok=True)
    mosaic_manifest = {"hojas": [], "total_unicas": idx.get("totales", {}).get("imagenes", 0)}

    # Agrupar thumbs por familia (usando dHash como clave)
    # Lógica simplificada: leer todos los thumbs, agrupar
    thumb_dir = args.thumbs
    if not os.path.isdir(thumb_dir):
        print("Directorio thumbs no encontrado: " + thumb_dir)
        return

    files = [f for f in os.listdir(thumb_dir) if f.lower().endswith(('.jpg', '.png'))]
    print("Thumbs encontrados: " + str(len(files)))

    # Agrupar en hojas de 40, 8 columnas
    # Ordenar por nombre para consistencia
    files.sort()
    hojas = []
    for i in range(0, len(files), 40):
        lote = files[i:i+40]
        # Crear imagen de hoja 800x1280 aprox (8 cols * 100px + gaps, 5 rows * 100px)
        col_w = 100
        col_h = 100
        row_gap = 10
        col_gap = 10
        W = 8 * col_w + 7 * col_gap
        H = (len(lote) // 8 + 1) * col_h + (len(lote) // 8) * row_gap
        leaf = np.zeros((H, W, 3), dtype=np.uint8)

        for j, fname in enumerate(lote):
            idx_j = j
            r = j // 8
            c = j % 8
            x = c * (col_w + col_gap)
            y = r * (col_h + row_gap)
            try:
                tpath = os.path.join(thumb_dir, fname)
                im = Image.open(tpath).convert("RGB")
                im.thumbnail((col_w, col_h), Image.LANCZOS)
                im_arr = np.array(im)
                leaf[y:y+im_arr.shape[0], x:x+im_arr.shape[1]] = im_arr
            except Exception as e:
                # dibujar rectángulo rojo si falla
                cv2.rectangle(leaf, (x, y), (x+col_w, y+col_h), (0, 0, 255), 1)
                cv2.putText(leaf, "?", (x+10, y+20), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0,0,255), 1)

        # Guardar hoja
        hoja_name = "hoja_{}.jpg".format(i//40 + 1)
        leaf_path = os.path.join(args.output, hoja_name)
        # Convertir de BGR a RGB para PIL consistencia
        leaf_bgr = cv2.cvtColor(leaf, cv2.COLOR_RGB2BGR)
        cv2.imwrite(leaf_path, leaf_bgr)

        hojas.append({
            "nombre": hoja_name,
            "archivos": lote,
            "cantidad": len(lote),
            "ruta": leaf_path
        })

    mosaic_manifest["hojas"] = hojas

    # Guardar manifiesto
    mpath = os.path.join(args.output, "mosaic_manifest.json")
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(mosaic_manifest, f, indent=2, ensure_ascii=False)

    print("Mosaicos generados en: " + args.output)
    print("  Hojas: " + str(len(hojas)))
    print("  Total piezas: " + str(sum(h["cantidad"] for h in hojas)))
    print("  Manifiesto: " + mpath)

if __name__ == "__main__":
    main()
