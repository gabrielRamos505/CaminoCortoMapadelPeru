from flask import Blueprint, jsonify, request
import heapq
import math

import json
import os

dijkstra_bp = Blueprint('dijkstra', __name__)

DEPARTAMENTOS = {}
CONEXIONES = {}

def load_graph():
    global DEPARTAMENTOS, CONEXIONES
    cache_file = os.path.join(os.path.dirname(__file__), '..', '..', 'peru_graph_cache.json')
    if os.path.exists(cache_file):
        with open(cache_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            DEPARTAMENTOS.update(data.get('departamentos', {}))
            CONEXIONES.update(data.get('conexiones', {}))

load_graph()

def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Radio de la Tierra en km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def get_dijkstra_route(start_node, end_node):
    distances = {node: float('infinity') for node in DEPARTAMENTOS}
    distances[start_node] = 0
    pq = [(0, start_node)]
    previous_nodes = {node: None for node in DEPARTAMENTOS}

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_node == end_node:
            path = []
            while current_node:
                path.append(current_node)
                current_node = previous_nodes[current_node]
            return path[::-1], distances[end_node]

        if current_distance > distances[current_node]:
            continue

        for neighbor in CONEXIONES.get(current_node, []):
            # Calcular distancia entre capitales
            dist = haversine(
                DEPARTAMENTOS[current_node]["lat"], DEPARTAMENTOS[current_node]["lon"],
                DEPARTAMENTOS[neighbor]["lat"], DEPARTAMENTOS[neighbor]["lon"]
            )
            distance = current_distance + dist

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    return None, float('infinity')

@dijkstra_bp.route('/dijkstra', methods=['POST'])
def calculate_route():
    data = request.json
    start = data.get('start')
    end = data.get('end')

    if start not in DEPARTAMENTOS or end not in DEPARTAMENTOS:
        return jsonify({"error": "Departamento no válido"}), 400

    path, total_distance = get_dijkstra_route(start, end)

    if path:
        route_coords = [{"name": node, "lat": DEPARTAMENTOS[node]["lat"], "lon": DEPARTAMENTOS[node]["lon"]} for node in path]
        return jsonify({
            "path": path,
            "distance": round(total_distance, 2),
            "coordinates": route_coords
        })
    else:
        return jsonify({"error": "No se encontró una ruta"}), 404

@dijkstra_bp.route('/departamentos', methods=['GET'])
def get_departamentos():
    if not DEPARTAMENTOS:
        load_graph()
    return jsonify(DEPARTAMENTOS)

