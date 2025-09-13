# gui/servicios_view.py

import tkinter as tk
from tkinter import ttk, messagebox
from managers import servicios_manager, vehiculos_manager, empleados_manager, clientes_manager

class ServiciosView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Servicios")
        self.root.geometry("900x400")

        frm_form = tk.Frame(self.root)
        frm_form.pack(pady=10)

        tk.Label(frm_form, text="Descripción:").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Costo:").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Fecha (YYYY-MM-DD):").grid(row=2, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Vehículo:").grid(row=3, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Empleado:").grid(row=4, column=0, padx=5, pady=5)

        self.entry_descripcion = tk.Entry(frm_form)
        self.entry_descripcion.grid(row=0, column=1, padx=5, pady=5)
        self.entry_costo = tk.Entry(frm_form)
        self.entry_costo.grid(row=1, column=1, padx=5, pady=5)
        self.entry_fecha = tk.Entry(frm_form)
        self.entry_fecha.grid(row=2, column=1, padx=5, pady=5)

        self.combo_vehiculo = ttk.Combobox(frm_form, state="readonly")
        self.combo_vehiculo.grid(row=3, column=1, padx=5, pady=5)
        self.combo_empleado = ttk.Combobox(frm_form, state="readonly")
        self.combo_empleado.grid(row=4, column=1, padx=5, pady=5)

        frm_buttons = tk.Frame(frm_form)
        frm_buttons.grid(row=5, column=0, columnspan=2, pady=10)

        tk.Button(frm_buttons, text="Agregar", command=self.agregar_servicio).grid(row=0, column=0, padx=5)
        tk.Button(frm_buttons, text="Actualizar", command=self.actualizar_servicio).grid(row=0, column=1, padx=5)
        tk.Button(frm_buttons, text="Eliminar", command=self.eliminar_servicio).grid(row=0, column=2, padx=5)
        tk.Button(frm_buttons, text="Refrescar", command=self.listar_servicios).grid(row=0, column=3, padx=5)

        self.tree = ttk.Treeview(self.root, columns=("ID","Descripción","Costo","Fecha","Vehículo","Empleado"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.column("ID", width=50)
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        self.listar_vehiculos()
        self.listar_empleados()
        self.listar_servicios()

    def listar_vehiculos(self):
        vehiculos = vehiculos_manager.listar_vehiculos()
        self.vehiculos = {f"{v['placa']} ({v['marca']})": v["id"] for v in vehiculos}
        self.combo_vehiculo["values"] = list(self.vehiculos.keys())

    def listar_empleados(self):
        empleados = empleados_manager.listar_empleados()
        self.empleados = {e["nombre"]: e["id"] for e in empleados}
        self.combo_empleado["values"] = list(self.empleados.keys())

    def listar_servicios(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        servicios = servicios_manager.listar_servicios()
        for s in servicios:
            vehiculo = vehiculos_manager.buscar_vehiculo_por_id(s["vehiculo_id"])
            empleado = empleados_manager.buscar_empleado_por_id(s["empleado_id"])
            vehiculo_text = f"{vehiculo['placa']} ({vehiculo['marca']})" if vehiculo else "Desconocido"
            empleado_text = empleado['nombre'] if empleado else "Desconocido"
            self.tree.insert("", tk.END, values=(s["id"], s["descripcion"], s["costo"], s["fecha"], vehiculo_text, empleado_text))

    def agregar_servicio(self):
        descripcion = self.entry_descripcion.get()
        try:
            costo = float(self.entry_costo.get())
        except:
            messagebox.showwarning("Validación", "Costo inválido")
            return
        fecha = self.entry_fecha.get()
        vehiculo_nombre = self.combo_vehiculo.get()
        empleado_nombre = self.combo_empleado.get()
        if not vehiculo_nombre or not empleado_nombre:
            messagebox.showwarning("Validación", "Seleccione vehículo y empleado")
            return
        vehiculo_id = self.vehiculos[vehiculo_nombre]
        empleado_id = self.empleados[empleado_nombre]
        servicios_manager.agregar_servicio(descripcion, costo, fecha, vehiculo_id, empleado_id)
        messagebox.showinfo("Éxito", "Servicio agregado")
        self.listar_servicios()

    def actualizar_servicio(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un servicio")
            return
        servicio_id = self.tree.item(selected[0])["values"][0]
        descripcion = self.entry_descripcion.get()
        try:
            costo = float(self.entry_costo.get())
        except:
            messagebox.showwarning("Validación", "Costo inválido")
            return
        fecha = self.entry_fecha.get()
        vehiculo_id = self.vehiculos[self.combo_vehiculo.get()]
        empleado_id = self.empleados[self.combo_empleado.get()]
        servicios_manager.actualizar_servicio(servicio_id, descripcion, costo, fecha, vehiculo_id, empleado_id)
        messagebox.showinfo("Éxito", "Servicio actualizado")
        self.listar_servicios()

    def eliminar_servicio(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un servicio")
            return
        servicio_id = self.tree.item(selected[0])["values"][0]
        servicios_manager.eliminar_servicio(servicio_id)
        messagebox.showinfo("Éxito", "Servicio eliminado")
        self.listar_servicios()
