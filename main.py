# main.py
"""
from database.init_db import init_db
from tui.menu import menu_principal

def main():
    # Inicializar base de datos
    init_db()
    # Ejecutar menú principal
    menu_principal()

if __name__ == "__main__":
    main()"""

# main.py

import tkinter as tk
from database.init_db import init_db
from gui.clientes_view import ClientesView
from gui.vehiculos_view import VehiculosView
from gui.empleados_view import EmpleadosView
from gui.servicios_view import ServiciosView
from gui.repuestos_view import RepuestosView
from gui.cotizaciones_view import CotizacionesView
from reports import excel_generator, pdf_generator, graficos

def main():
    init_db()

    root = tk.Tk()
    root.title("Sistema de Gestión de Taller Mecánico")
    root.geometry("400x400")

    def abrir_clientes():
        top = tk.Toplevel(root)
        ClientesView(top)

    def abrir_vehiculos():
        top = tk.Toplevel(root)
        VehiculosView(top)

    def abrir_empleados():
        top = tk.Toplevel(root)
        EmpleadosView(top)

    def abrir_servicios():
        top = tk.Toplevel(root)
        ServiciosView(top)

    def abrir_repuestos():
        top = tk.Toplevel(root)
        RepuestosView(top)

    def abrir_cotizaciones():
        top = tk.Toplevel(root)
        CotizacionesView(top)

    tk.Button(root, text="Clientes", width=25, command=abrir_clientes).pack(pady=5)
    tk.Button(root, text="Vehículos", width=25, command=abrir_vehiculos).pack(pady=5)
    tk.Button(root, text="Empleados", width=25, command=abrir_empleados).pack(pady=5)
    tk.Button(root, text="Servicios", width=25, command=abrir_servicios).pack(pady=5)
    tk.Button(root, text="Repuestos", width=25, command=abrir_repuestos).pack(pady=5)
    tk.Button(root, text="Cotizaciones", width=25, command=abrir_cotizaciones).pack(pady=5)
    
     # Funciones de reportes
    def generar_reportes_excel():
        excel_generator.export_clientes_excel()
        excel_generator.export_vehiculos_excel()
        excel_generator.export_empleados_excel()
        excel_generator.export_servicios_excel()
        excel_generator.export_repuestos_excel()
        excel_generator.export_cotizaciones_excel()
        tk.messagebox.showinfo("Reportes Excel", "Reportes Excel generados correctamente.")

    def generar_reportes_pdf():
        pdf_generator.export_clientes_pdf()
        pdf_generator.export_vehiculos_pdf()
        pdf_generator.export_empleados_pdf()
        tk.messagebox.showinfo("Reportes PDF", "Reportes PDF generados correctamente.")

    def generar_graficos():
        graficos.grafico_vehiculos_por_marca()
        graficos.grafico_servicios_por_empleado()
        graficos.grafico_repuestos_cantidad()
        tk.messagebox.showinfo("Gráficos", "Gráficos generados correctamente.")

    # Botones para reportes
    tk.Label(root, text="Reportes", font=("Arial", 14, "bold")).pack(pady=10)
    tk.Button(root, text="Generar Reportes Excel", width=25, command=generar_reportes_excel).pack(pady=2)
    tk.Button(root, text="Generar Reportes PDF", width=25, command=generar_reportes_pdf).pack(pady=2)
    tk.Button(root, text="Generar Gráficos", width=25, command=generar_graficos).pack(pady=2)

    root.mainloop()

if __name__ == "__main__":
    main()