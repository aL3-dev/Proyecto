from database.init_db import init_db
from reports import pdf_generator

init_db()

pdf_generator.export_clientes_pdf()
pdf_generator.export_vehiculos_pdf()
pdf_generator.export_empleados_pdf()
