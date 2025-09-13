# reports/pdf_generator.py

import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
from managers import clientes_manager, vehiculos_manager, empleados_manager

DEFAULT_FOLDER = os.path.join(os.getcwd(), "reportes_generados")
os.makedirs(DEFAULT_FOLDER, exist_ok=True)

def export_clientes_pdf(folder=DEFAULT_FOLDER):
    clientes = clientes_manager.listar_clientes()
    data = [["ID","Nombre","Dirección","Teléfono"]]
    for c in clientes:
        data.append([c["id"], c["nombre"], c["direccion"], c["telefono"]])
    filename = os.path.join(folder, "clientes.pdf")
    doc = SimpleDocTemplate(filename, pagesize=A4)
    table = Table(data)
    style = TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.gray),
        ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
        ('GRID',(0,0),(-1,-1),1,colors.black)
    ])
    table.setStyle(style)
    doc.build([table])
    print(f"PDF de clientes generado: {filename}")

def export_vehiculos_pdf(folder=DEFAULT_FOLDER):
    vehiculos = vehiculos_manager.listar_vehiculos()
    data = [["ID","Placa","Marca","Modelo","Año","Cliente"]]
    for v in vehiculos:
        c = clientes_manager.buscar_cliente_por_id(v["cliente_id"])
        cliente_nombre = c["nombre"] if c else "Desconocido"
        data.append([v["id"], v["placa"], v["marca"], v["modelo"], v["anio"], cliente_nombre])
    filename = os.path.join(folder, "vehiculos.pdf")
    doc = SimpleDocTemplate(filename, pagesize=A4)
    table = Table(data)
    style = TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.gray),
        ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
        ('GRID',(0,0),(-1,-1),1,colors.black)
    ])
    table.setStyle(style)
    doc.build([table])
    print(f"PDF de vehículos generado: {filename}")

def export_empleados_pdf(folder=DEFAULT_FOLDER):
    empleados = empleados_manager.listar_empleados()
    data = [["ID","Nombre","Especialidad","Teléfono"]]
    for e in empleados:
        data.append([e["id"], e["nombre"], e["especialidad"], e["telefono"]])
    filename = os.path.join(folder, "empleados.pdf")
    doc = SimpleDocTemplate(filename, pagesize=A4)
    table = Table(data)
    style = TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.gray),
        ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
        ('GRID',(0,0),(-1,-1),1,colors.black)
    ])
    table.setStyle(style)
    doc.build([table])
    print(f"PDF de empleados generado: {filename}")
