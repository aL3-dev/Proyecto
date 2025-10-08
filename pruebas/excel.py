# prueba_excel.py

from database.init_db import init_db
from reports import excel_generator

init_db()

# Exportar todos los reportes
excel_generator.export_clientes_excel()
excel_generator.export_vehiculos_excel()
excel_generator.export_empleados_excel()
excel_generator.export_servicios_excel()
excel_generator.export_repuestos_excel()
excel_generator.export_cotizaciones_excel()
