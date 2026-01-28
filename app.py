import csv
import json
import ast

features = []

with open("dados/areas.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        coords = ast.literal_eval(row["coords"])

        features.append({
            "type": "Feature",
            "properties": {
                "id": int(row["id"]),
                "nome": row["nome"],
                "classificacao": row["classificacao"]
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [coords]
            }
        })

geojson = {
    "type": "FeatureCollection",
    "features": features
}

with open("areas.geojson", "w", encoding="utf-8") as f:
    json.dump(geojson, f, ensure_ascii=False, indent=2)

print("GeoJSON gerado com sucesso ✅")
