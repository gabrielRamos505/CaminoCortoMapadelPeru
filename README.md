# Proyecto Algorítmico - Camino Corto Mapa del Perú (Dijkstra)

Este proyecto académico es una implementación pura del **Algoritmo de Dijkstra** para encontrar la ruta vehicular o geográfica más corta entre todos los departamentos del Perú.

## Requerimientos Técnicos
- **Geolocalización Dinámica sin Fake Data**: Las coordenadas no están puestas "a dedo" en el código. El programa localiza la capital de cada departamento en la realidad interactuando con la API pública de Nominatim (*OpenStreetMap*), para estar exento de bloqueos.
- **Conexiones Autogeneradas**: En lugar de definir `departamento A` conecta a `departamento B` de manera manual y estática, el sistema calcula matemáticamente y empareja al vuelo a los 4 departamentos más cercanos basándose en la distancia Haversine, creando un gran grafo autoconstruido desde cero.
- **Vista de Mapas Next-Gen**: Usa el estándar Async Boostrapper dinámico para renderizar la ruta resultante directamente sobre **Google Maps**, consumiendo su librería `Routes API v2` para que la visualización roja no sea de simples líneas rectas, sino calzada rigurosamente al trayecto y asfalto peruano real de carreteras.

## Cómo instalar
El paquete incluye el código del servidor REST construido en Python (Flask) con todas sus dependencias.

1. Asegúrate de tener `Python 3` instalado y añadido a tu `PATH`.
2. Instala todos los paquetes listados abriendo tu terminal y ejecutando:
   ```bash
   pip install -r requirements.txt
   ```

## Cómo ejecutar la aplicación
1. (Opcional) Si quieres volver a calcular completamente el esqueleto o grafo del mapa peruano e interrogar las coordenadas a internet en tiempo real:
   ```bash
   python build_cache.py
   ```
2. Inicia tu servidor web con normalidad:
   ```bash
   python run_server.py
   ```
3. Dirígete a la pestaña de tu navegador (Ej: Chrome o Edge). Usualmente levanta en `http://127.0.0.1:5000`

¡Selecciona tu destino, presiona calcular, y listo!
