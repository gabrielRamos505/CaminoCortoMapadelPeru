import requests
import json
import os
import time
import math

DEPARTAMENTOS_NOMBRES = [
    "Amazonas", "Ancash", "Apurimac", "Arequipa", "Ayacucho", "Cajamarca", "Callao", "Cusco",
    "Huancavelica", "Huanuco", "Ica", "Junin", "La Libertad", "Lambayeque", "Lima", "Loreto",
    "Madre de Dios", "Moquegua", "Pasco", "Piura", "Puno", "San Martin", "Tacna", "Tumbes", "Ucayali"
]

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def build_cache():
    departamentos = {}
    print("Fetching coordinates from Nominatim API...")
    for index, depto in enumerate(DEPARTAMENTOS_NOMBRES):
        url = f"https://nominatim.openstreetmap.org/search?q={depto}, Peru&format=json&limit=1"
        try:
            resp = requests.get(url, headers={'User-Agent': 'PeruMapsApp/1.0'})
            res = resp.json()
            if res:
                departamentos[depto] = {"lat": float(res[0]['lat']), "lon": float(res[0]['lon'])}
                print(f"[{index+1}/25] OK - {depto}")
            else:
                print(f"[{index+1}/25] FAIL (No coord) - {depto}")
        except Exception as e:
            print(f"[{index+1}/25] FAIL - {depto}: {e}")
        time.sleep(1)
        
    conexiones = {}
    for source, s_coords in departamentos.items():
        distances = []
        for target, t_coords in departamentos.items():
            if source != target:
                dist = haversine(s_coords['lat'], s_coords['lon'], t_coords['lat'], t_coords['lon'])
                distances.append((dist, target))
        
        # Connect to 4 closest nodes dynamically
        distances.sort(key=lambda x: x[0])
        conexiones[source] = [x[1] for x in distances[:4]]
    
    # ensure bidirectional edges
    for source, targets in conexiones.items():
        for target in targets:
            if source not in conexiones[target]:
                if len(conexiones[target]) < 6: # max connections safeguard
                    conexiones[target].append(source)

    cache_data = {
        "departamentos": departamentos,
        "conexiones": conexiones
    }
    
    with open('peru_graph_cache.json', 'w', encoding='utf-8') as f:
        json.dump(cache_data, f, indent=4)
        print("Successfully generated peru_graph_cache.json")

if __name__ == '__main__':
    build_cache()
