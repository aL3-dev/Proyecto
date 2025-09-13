# reports/graficos.py

import os
import matplotlib.pyplot as plt
from managers import vehiculos_manager, servicios_manager, empleados_manager, repuestos_manager

DEFAULT_FOLDER = os.path.join(os.getcwd(), "reportes_generados")
os.makedirs(DEFAULT_FOLDER, exist_ok=True)

def grafico_vehiculos_por_marca():
    vehiculos = vehiculos_manager.listar_vehiculos()
    marcas = [v["marca"] for v in vehiculos]
    from collections import Counter
    contador = Counter(marcas)
    plt.figure(figsize=(8,6))
    plt.bar(contador.keys(), contador.values(), color="skyblue")
    plt.title("Cantidad de Vehículos por Marca")
    plt.ylabel("Cantidad")
    plt.xticks(rotation=45)
    filename = os.path.join(DEFAULT_FOLDER, "vehiculos_por_marca.png")
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"Gráfico generado: {filename}")

def grafico_servicios_por_empleado():
    servicios = servicios_manager.listar_servicios()
    empleados = [s["empleado_id"] for s in servicios]
    from collections import Counter
    contador = Counter(empleados)
    nombres = []
    cantidades = []
    for emp_id, cant in contador.items():
        e = empleados_manager.buscar_empleado_por_id(emp_id)
        nombres.append(e["nombre"] if e else f"ID {emp_id}")
        cantidades.append(cant)
    plt.figure(figsize=(8,6))
    plt.bar(nombres, cantidades, color="lightgreen")
    plt.title("Servicios realizados por Empleado")
    plt.ylabel("Cantidad")
    plt.xticks(rotation=45)
    filename = os.path.join(DEFAULT_FOLDER, "servicios_por_empleado.png")
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"Gráfico generado: {filename}")

def grafico_repuestos_cantidad():
    repuestos = repuestos_manager.listar_repuestos()
    nombres = [r["nombre"] for r in repuestos]
    cantidades = [r["cantidad"] for r in repuestos]
    plt.figure(figsize=(8,6))
    plt.bar(nombres, cantidades, color="salmon")
    plt.title("Cantidad de Repuestos en Inventario")
    plt.ylabel("Cantidad")
    plt.xticks(rotation=45)
    filename = os.path.join(DEFAULT_FOLDER, "repuestos_cantidad.png")
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"Gráfico generado: {filename}")
# --- IGNORE ---