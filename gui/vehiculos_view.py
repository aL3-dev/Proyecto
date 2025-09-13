# gui/vehiculos_view.py

import tkinter as tk
from tkinter import ttk, messagebox
from managers import vehiculos_manager, clientes_manager

class VehiculosView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Vehículos")
        self.root.geometry("800x400")

        frm_form = tk.Frame(self.root)
        frm_form.pack(pady=10)

        tk.Label(frm_form, text="Placa:").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Marca:").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Modelo:").grid(row=2, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Año:").grid(row=3, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Cliente:").grid(row=4, column=0, padx=5, pady=5)

        self.entry_placa = tk.Entry(frm_form)
        self.entry_placa.grid(row=0, column=1, padx=5, pady=5)
        self.entry_marca = tk.Entry(frm_form)
        self.entry_marca.grid(row=1, column=1, padx=5, pady=5)
        self.entry_modelo = tk.Entry(frm_form)
        self.entry_modelo.grid(row=2, column=1, padx=5, pady=5)
        self.entry_anio = tk.Entry(frm_form)
        self.entry_anio.grid(row=3, column=1, padx=5, pady=5)

        self.combo_cliente = ttk.Combobox(frm_form, state="readonly")
        self.combo_cliente.grid(row=4, column=1, padx=5, pady=5)

        frm_buttons = tk.Frame(frm_form)
        frm_buttons.grid(row=5, column=0, columnspan=2, pady=10)

        tk.Button(frm_buttons, text="Agregar", command=self.agregar_vehiculo).grid(row=0, column=0, padx=5)
        tk.Button(frm_buttons, text="Actualizar", command=self.actualizar_vehiculo).grid(row=0, column=1, padx=5)
        tk.Button(frm_buttons, text="Eliminar", command=self.eliminar_vehiculo).grid(row=0, column=2, padx=5)
        tk.Button(frm_buttons, text="Refrescar", command=self.listar_vehiculos).grid(row=0, column=3, padx=5)

        self.tree = ttk.Treeview(self.root, columns=("ID","Placa","Marca","Modelo","Año","Cliente"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.column("ID", width=50)
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        self.listar_clientes()
        self.listar_vehiculos()

    def listar_clientes(self):
        clientes = clientes_manager.listar_clientes()
        self.clientes = {c["nombre"]: c["id"] for c in clientes}
        self.combo_cliente["values"] = list(self.clientes.keys())

    def listar_vehiculos(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        vehiculos = vehiculos_manager.listar_vehiculos()
        for v in vehiculos:
            cliente = clientes_manager.buscar_cliente_por_id(v["cliente_id"])
            cliente_nombre = cliente["nombre"] if cliente else "Desconocido"
            self.tree.insert("", tk.END, values=(v["id"], v["placa"], v["marca"], v["modelo"], v["anio"], cliente_nombre))

    def agregar_vehiculo(self):
        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        modelo = self.entry_modelo.get()
        try:
            anio = int(self.entry_anio.get())
        except:
            messagebox.showwarning("Validación", "El año debe ser un número")
            return
        cliente_nombre = self.combo_cliente.get()
        if not cliente_nombre:
            messagebox.showwarning("Validación", "Seleccione un cliente")
            return
        cliente_id = self.clientes[cliente_nombre]
        vehiculos_manager.agregar_vehiculo(placa, marca, modelo, anio, cliente_id)
        messagebox.showinfo("Éxito", "Vehículo agregado")
        self.listar_vehiculos()

    def actualizar_vehiculo(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un vehículo para actualizar")
            return
        vehiculo_id = self.tree.item(selected[0])["values"][0]
        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        modelo = self.entry_modelo.get()
        try:
            anio = int(self.entry_anio.get())
        except:
            messagebox.showwarning("Validación", "El año debe ser un número")
            return
        cliente_nombre = self.combo_cliente.get()
        if not cliente_nombre:
            messagebox.showwarning("Validación", "Seleccione un cliente")
            return
        cliente_id = self.clientes[cliente_nombre]
        vehiculos_manager.actualizar_vehiculo(vehiculo_id, placa, marca, modelo, anio, cliente_id)
        messagebox.showinfo("Éxito", "Vehículo actualizado")
        self.listar_vehiculos()

    def eliminar_vehiculo(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un vehículo para eliminar")
            return
        vehiculo_id = self.tree.item(selected[0])["values"][0]
        vehiculos_manager.eliminar_vehiculo(vehiculo_id)
        messagebox.showinfo("Éxito", "Vehículo eliminado")
        self.listar_vehiculos()
