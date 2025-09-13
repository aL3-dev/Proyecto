# config/settings.py

import os

# Ruta de la base de datos SQLite
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "taller.db")

# Configuración general
APP_NAME = "Sistema de Gestión de Taller Mecánico"
VERSION = "1.0"
