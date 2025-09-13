# gui/empleados_view.py

import tkinter as tk
from tkinter import ttk, messagebox
from managers import empleados_manager

class EmpleadosView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Empleados")
        self.root.geometry("700x400")

        frm_form = tk.Frame(self.root)
        frm_form.pack(pady=10)

        tk.Label(frm_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Especialidad:").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Teléfono:").grid(row=2, column=0, padx=5, pady=5)

        self.entry_nombre = tk.Entry(frm_form)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)
        self.entry_especialidad = tk.Entry(frm_form)
        self.entry_especialidad.grid(row=1, column=1, padx=5, pady=5)
        self.entry_telefono = tk.Entry(frm_form)
        self.entry_telefono.grid(row=2, column=1, padx=5, pady=5)

        frm_buttons = tk.Frame(frm_form)
        frm_buttons.grid(row=3, column=0, columnspan=2, pady=10)

        tk.Button(frm_buttons, text="Agregar", command=self.agregar_empleado).grid(row=0, column=0, padx=5)
        tk.Button(frm_buttons, text="Actualizar", command=self.actualizar_empleado).grid(row=0, column=1, padx=5)
        tk.Button(frm_buttons, text="Eliminar", command=self.eliminar_empleado).grid(row=0, column=2, padx=5)
        tk.Button(frm_buttons, text="Refrescar", command=self.listar_empleados).grid(row=0, column=3, padx=5)

        self.tree = ttk.Treeview(self.root, columns=("ID","Nombre","Especialidad","Teléfono"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.column("ID", width=50)
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        self.listar_empleados()

    def listar_empleados(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        empleados = empleados_manager.listar_empleados()
        for e in empleados:
            self.tree.insert("", tk.END, values=(e["id"], e["nombre"], e["especialidad"], e["telefono"]))

    def agregar_empleado(self):
        nombre = self.entry_nombre.get()
        especialidad = self.entry_especialidad.get()
        telefono = self.entry_telefono.get()
        if not nombre:
            messagebox.showwarning("Validación", "El nombre es obligatorio")
            return
        empleados_manager.agregar_empleado(nombre, especialidad, telefono)
        messagebox.showinfo("Éxito", "Empleado agregado")
        self.listar_empleados()

    def actualizar_empleado(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un empleado para actualizar")
            return
        empleado_id = self.tree.item(selected[0])["values"][0]
        nombre = self.entry_nombre.get()
        especialidad = self.entry_especialidad.get()
        telefono = self.entry_telefono.get()
        if not nombre:
            messagebox.showwarning("Validación", "El nombre es obligatorio")
            return
        empleados_manager.actualizar_empleado(empleado_id, nombre, especialidad, telefono)
        messagebox.showinfo("Éxito", "Empleado actualizado")
        self.listar_empleados()

    def eliminar_empleado(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un empleado para eliminar")
            return
        empleado_id = self.tree.item(selected[0])["values"][0]
        empleados_manager.eliminar_empleado(empleado_id)
        messagebox.showinfo("Éxito", "Empleado eliminado")
        self.listar_empleados()
