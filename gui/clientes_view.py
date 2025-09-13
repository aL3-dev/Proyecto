# gui/clientes_view.py

import tkinter as tk
from tkinter import ttk, messagebox
from managers import clientes_manager

class ClientesView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Clientes")
        self.root.geometry("700x400")

        # Frame para formulario
        frm_form = tk.Frame(self.root)
        frm_form.pack(pady=10)

        tk.Label(frm_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Dirección:").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Teléfono:").grid(row=2, column=0, padx=5, pady=5)

        self.entry_nombre = tk.Entry(frm_form)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)
        self.entry_direccion = tk.Entry(frm_form)
        self.entry_direccion.grid(row=1, column=1, padx=5, pady=5)
        self.entry_telefono = tk.Entry(frm_form)
        self.entry_telefono.grid(row=2, column=1, padx=5, pady=5)

        # Botones
        frm_buttons = tk.Frame(frm_form)
        frm_buttons.grid(row=3, column=0, columnspan=2, pady=10)

        tk.Button(frm_buttons, text="Agregar", command=self.agregar_cliente).grid(row=0, column=0, padx=5)
        tk.Button(frm_buttons, text="Actualizar", command=self.actualizar_cliente).grid(row=0, column=1, padx=5)
        tk.Button(frm_buttons, text="Eliminar", command=self.eliminar_cliente).grid(row=0, column=2, padx=5)
        tk.Button(frm_buttons, text="Refrescar", command=self.listar_clientes).grid(row=0, column=3, padx=5)

        # Tabla para mostrar clientes
        self.tree = ttk.Treeview(self.root, columns=("ID", "Nombre", "Dirección", "Teléfono"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Dirección", text="Dirección")
        self.tree.heading("Teléfono", text="Teléfono")
        self.tree.column("ID", width=50)
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        # Cargar datos iniciales
        self.listar_clientes()

    # Funciones
    def listar_clientes(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        clientes = clientes_manager.listar_clientes()
        for c in clientes:
            self.tree.insert("", tk.END, values=(c["id"], c["nombre"], c["direccion"], c["telefono"]))

    def agregar_cliente(self):
        nombre = self.entry_nombre.get()
        direccion = self.entry_direccion.get()
        telefono = self.entry_telefono.get()
        if not nombre:
            messagebox.showwarning("Validación", "El nombre es obligatorio")
            return
        clientes_manager.agregar_cliente(nombre, direccion, telefono)
        messagebox.showinfo("Éxito", "Cliente agregado")
        self.listar_clientes()
        self.entry_nombre.delete(0, tk.END)
        self.entry_direccion.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)

    def actualizar_cliente(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un cliente para actualizar")
            return
        cliente_id = self.tree.item(selected[0])["values"][0]
        nombre = self.entry_nombre.get()
        direccion = self.entry_direccion.get()
        telefono = self.entry_telefono.get()
        if not nombre:
            messagebox.showwarning("Validación", "El nombre es obligatorio")
            return
        clientes_manager.actualizar_cliente(cliente_id, nombre, direccion, telefono)
        messagebox.showinfo("Éxito", "Cliente actualizado")
        self.listar_clientes()

    def eliminar_cliente(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un cliente para eliminar")
            return
        cliente_id = self.tree.item(selected[0])["values"][0]
        clientes_manager.eliminar_cliente(cliente_id)
        messagebox.showinfo("Éxito", "Cliente eliminado")
        self.listar_clientes()
