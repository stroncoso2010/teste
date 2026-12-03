import json, os

# Elegir 9 fotos base (usa los más nítidos por categoría detectada)
# Categories: metro, kiosko, billboard, pantalla, stand, shelf, phone, box, product
# Usando nombres reales de archivo y scores de sharpness ya calculados

supports = {
    "metro_copete": {
        "file": "metro_pics/35.jpg",
        "quad": [0, 0, 880, 460],  # TL, TR, BR, BL en píxeles (88x46 cm real)
        "real_cm": [88, 46],
        "format": "1.91:1"
    },
    "metro_kiosko": {
        "file": "metro_pics/39.jpg",
        "quad": [0, 500, 1000, 600],  # Aproximado para kiosko digital
        "real_cm": [120, 50],
        "format": "2.4:1"
    },
    "billboard_cdmx": {
        "file": "stock/print_079.jpg",
        "quad": [0, 0, 3480, 1520],  # 3.48 x 1.52 m real
        "real_cm": [348, 152],
        "format": "2.29:1"
    },
    "pantalla_retail": {
        "file": "metro_pics/34.jpg",
        "quad": [100, 100, 1900, 1080],  # LED pasillo ejemplo
        "real_cm": [180, 100],
        "format": "16:9"
    },
    "stand_pop": {
        "file": "stock/shelves_073.jpg",
        "quad": [50, 50, 1200, 800],  # Isla farmacia
        "real_cm": [200, 150],
        "format": "4:3"
    },
    "shelf_ecommerce": {
        "file": "stock/shelves_073.jpg",
        "quad": [0, 0, 1200, 1600],  # 1:1.33 para Amazon
        "real_cm": [120, 160],
        "format": "4:3"
    },
    "phone_hand": {
        "file": "stock/print_079.jpg",
        "quad": [200, 300, 1400, 1800],  # Moto con phone
        "real_cm": [15, 8],
        "format": "16:9"
    },
    "box_kraft": {
        "file": "metro_pics/01.jpg",
        "quad": [0, 0, 1500, 1000],  # Cajilla kraft
        "real_cm": [30, 20],
        "format": "3:2"
    },
    "product_transparent": {
        "file": "metro_pics/02.jpg",
        "quad": [100, 100, 2000, 1500],  # Mesa para PNG alpha
        "real_cm": [50, 40],
        "format": "5:4"
    }
}

out_path = r"generator/supports.json"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

# Simplificar: solo guardar nombre archivo + quads + reales
out_data = {}
for k, v in supports.items():
    out_data[k] = {
        "file": v["file"],
        "quad": v["quad"],
        "real_cm": v["real_cm"],
        "format": v["format"]
    }

with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out_data, f, indent=2, ensure_ascii=False)

print("generado: " + out_path)
print("Keys: " + str(sorted(out_data.keys())))
