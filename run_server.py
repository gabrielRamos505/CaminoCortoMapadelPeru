import os
import sys

# Asegurar que el directorio raíz esté en el path de Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.main import app

if __name__ == '__main__':
    # Ejecutar en el puerto 5000 por defecto
    app.run(host='0.0.0.0', port=5000, debug=True)
