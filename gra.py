from database.init_db import init_db
from reports import graficos

init_db()

graficos.grafico_vehiculos_por_marca()
graficos.grafico_servicios_por_empleado()
graficos.grafico_repuestos_cantidad()
# --- IGNORE ---