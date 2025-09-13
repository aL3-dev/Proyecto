# reports/excel_generator.py
"""
import pandas as pd
from managers import clientes_manager, vehiculos_manager, empleados_manager, servicios_manager, repuestos_manager, cotizaciones_manager

def export_clientes_excel(filename="clientes.xlsx"):
    clientes = clientes_manager.listar_clientes()
    data = [dict(c) for c in clientes]  # Convertir cada Row a dict
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Reporte de clientes generado: {filename}")

def export_vehiculos_excel(filename="vehiculos.xlsx"):
    vehiculos = vehiculos_manager.listar_vehiculos()
    data = []
    for v in vehiculos:
        c = clientes_manager.buscar_cliente_por_id(v["cliente_id"])
        cliente_nombre = c["nombre"] if c else "Desconocido"
        data.append({
            "id": v["id"],
            "placa": v["placa"],
            "marca": v["marca"],
            "modelo": v["modelo"],
            "anio": v["anio"],
            "cliente_nombre": cliente_nombre
        })
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Reporte de vehículos generado: {filename}")

def export_empleados_excel(filename="empleados.xlsx"):
    empleados = empleados_manager.listar_empleados()
    data = [dict(e) for e in empleados]
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Reporte de empleados generado: {filename}")

def export_servicios_excel(filename="servicios.xlsx"):
    servicios = servicios_manager.listar_servicios()
    data = []
    for s in servicios:
        v = vehiculos_manager.buscar_vehiculo_por_id(s["vehiculo_id"])
        e = empleados_manager.buscar_empleado_por_id(s["empleado_id"])
        vehiculo_text = f"{v['placa']} ({v['marca']})" if v else "Desconocido"
        empleado_text = e['nombre'] if e else "Desconocido"
        data.append({
            "id": s["id"],
            "descripcion": s["descripcion"],
            "costo": s["costo"],
            "fecha": s["fecha"],
            "vehiculo": vehiculo_text,
            "empleado": empleado_text
        })
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Reporte de servicios generado: {filename}")

def export_repuestos_excel(filename="repuestos.xlsx"):
    repuestos = repuestos_manager.listar_repuestos()
    data = [dict(r) for r in repuestos]
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Reporte de repuestos generado: {filename}")

def export_cotizaciones_excel(filename="cotizaciones.xlsx"):
    cotizaciones = cotizaciones_manager.listar_cotizaciones()
    data = []
    for c in cotizaciones:
        cl = clientes_manager.buscar_cliente_por_id(c["cliente_id"])
        cliente_nombre = cl["nombre"] if cl else "Desconocido"
        data.append({
            "id": c["id"],
            "fecha": c["fecha"],
            "cliente_nombre": cliente_nombre,
            "total": c["total"]
        })
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Reporte de cotizaciones generado: {filename}")
    
"""# reports/excel_generator.py

import os
import pandas as pd
from managers import clientes_manager, vehiculos_manager, empleados_manager, servicios_manager, repuestos_manager, cotizaciones_manager

# Carpeta donde se guardarán todos los reportes
DEFAULT_FOLDER = os.path.join(os.getcwd(), "reportes_generados")
os.makedirs(DEFAULT_FOLDER, exist_ok=True)

def export_clientes_excel(folder=DEFAULT_FOLDER):
    clientes = clientes_manager.listar_clientes()
    data = [dict(c) for c in clientes]
    df = pd.DataFrame(data)
    filename = os.path.join(folder, "clientes.xlsx")
    df.to_excel(filename, index=False)
    print(f"Reporte de clientes generado: {filename}")

def export_vehiculos_excel(folder=DEFAULT_FOLDER):
    vehiculos = vehiculos_manager.listar_vehiculos()
    data = []
    for v in vehiculos:
        c = clientes_manager.buscar_cliente_por_id(v["cliente_id"])
        cliente_nombre = c["nombre"] if c else "Desconocido"
        data.append({
            "id": v["id"],
            "placa": v["placa"],
            "marca": v["marca"],
            "modelo": v["modelo"],
            "anio": v["anio"],
            "cliente_nombre": cliente_nombre
        })
    df = pd.DataFrame(data)
    filename = os.path.join(folder, "vehiculos.xlsx")
    df.to_excel(filename, index=False)
    print(f"Reporte de vehículos generado: {filename}")

def export_empleados_excel(folder=DEFAULT_FOLDER):
    empleados = empleados_manager.listar_empleados()
    data = [dict(e) for e in empleados]
    df = pd.DataFrame(data)
    filename = os.path.join(folder, "empleados.xlsx")
    df.to_excel(filename, index=False)
    print(f"Reporte de empleados generado: {filename}")

def export_servicios_excel(folder=DEFAULT_FOLDER):
    servicios = servicios_manager.listar_servicios()
    data = []
    for s in servicios:
        v = vehiculos_manager.buscar_vehiculo_por_id(s["vehiculo_id"])
        e = empleados_manager.buscar_empleado_por_id(s["empleado_id"])
        vehiculo_text = f"{v['placa']} ({v['marca']})" if v else "Desconocido"
        empleado_text = e['nombre'] if e else "Desconocido"
        data.append({
            "id": s["id"],
            "descripcion": s["descripcion"],
            "costo": s["costo"],
            "fecha": s["fecha"],
            "vehiculo": vehiculo_text,
            "empleado": empleado_text
        })
    df = pd.DataFrame(data)
    filename = os.path.join(folder, "servicios.xlsx")
    df.to_excel(filename, index=False)
    print(f"Reporte de servicios generado: {filename}")

def export_repuestos_excel(folder=DEFAULT_FOLDER):
    repuestos = repuestos_manager.listar_repuestos()
    data = [dict(r) for r in repuestos]
    df = pd.DataFrame(data)
    filename = os.path.join(folder, "repuestos.xlsx")
    df.to_excel(filename, index=False)
    print(f"Reporte de repuestos generado: {filename}")

def export_cotizaciones_excel(folder=DEFAULT_FOLDER):
    cotizaciones = cotizaciones_manager.listar_cotizaciones()
    data = []
    for c in cotizaciones:
        cl = clientes_manager.buscar_cliente_por_id(c["cliente_id"])
        cliente_nombre = cl["nombre"] if cl else "Desconocido"
        data.append({
            "id": c["id"],
            "fecha": c["fecha"],
            "cliente_nombre": cliente_nombre,
            "total": c["total"]
        })
    df = pd.DataFrame(data)
    filename = os.path.join(folder, "cotizaciones.xlsx")
    df.to_excel(filename, index=False)
    print(f"Reporte de cotizaciones generado: {filename}")