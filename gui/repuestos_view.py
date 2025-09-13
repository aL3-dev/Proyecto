# gui/repuestos_view.py

import tkinter as tk
from tkinter import ttk, messagebox
from managers import repuestos_manager

class RepuestosView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Repuestos")
        self.root.geometry("800x400")

        frm_form = tk.Frame(self.root)
        frm_form.pack(pady=10)

        tk.Label(frm_form, text="Código:").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Nombre:").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Precio:").grid(row=2, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Cantidad:").grid(row=3, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Proveedor:").grid(row=4, column=0, padx=5, pady=5)

        self.entry_codigo = tk.Entry(frm_form)
        self.entry_codigo.grid(row=0, column=1, padx=5, pady=5)
        self.entry_nombre = tk.Entry(frm_form)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)
        self.entry_precio = tk.Entry(frm_form)
        self.entry_precio.grid(row=2, column=1, padx=5, pady=5)
        self.entry_cantidad = tk.Entry(frm_form)
        self.entry_cantidad.grid(row=3, column=1, padx=5, pady=5)
        self.entry_proveedor = tk.Entry(frm_form)
        self.entry_proveedor.grid(row=4, column=1, padx=5, pady=5)

        frm_buttons = tk.Frame(frm_form)
        frm_buttons.grid(row=5, column=0, columnspan=2, pady=10)

        tk.Button(frm_buttons, text="Agregar", command=self.agregar_repuesto).grid(row=0, column=0, padx=5)
        tk.Button(frm_buttons, text="Actualizar", command=self.actualizar_repuesto).grid(row=0, column=1, padx=5)
        tk.Button(frm_buttons, text="Eliminar", command=self.eliminar_repuesto).grid(row=0, column=2, padx=5)
        tk.Button(frm_buttons, text="Refrescar", command=self.listar_repuestos).grid(row=0, column=3, padx=5)

        self.tree = ttk.Treeview(self.root, columns=("ID","Código","Nombre","Precio","Cantidad","Proveedor"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.column("ID", width=50)
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        self.listar_repuestos()

    def listar_repuestos(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        repuestos = repuestos_manager.listar_repuestos()
        for r in repuestos:
            self.tree.insert("", tk.END, values=(r["id"], r["codigo"], r["nombre"], r["precio"], r["cantidad"], r["proveedor"]))

    def agregar_repuesto(self):
        codigo = self.entry_codigo.get()
        nombre = self.entry_nombre.get()
        try:
            precio = float(self.entry_precio.get())
            cantidad = int(self.entry_cantidad.get())
        except:
            messagebox.showwarning("Validación", "Precio o cantidad inválidos")
            return
        proveedor = self.entry_proveedor.get()
        repuestos_manager.agregar_repuesto(codigo, nombre, precio, cantidad, proveedor)
        messagebox.showinfo("Éxito", "Repuesto agregado")
        self.listar_repuestos()

    def actualizar_repuesto(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un repuesto")
            return
        repuesto_id = self.tree.item(selected[0])["values"][0]
        codigo = self.entry_codigo.get()
        nombre = self.entry_nombre.get()
        try:
            precio = float(self.entry_precio.get())
            cantidad = int(self.entry_cantidad.get())
        except:
            messagebox.showwarning("Validación", "Precio o cantidad inválidos")
            return
        proveedor = self.entry_proveedor.get()
        repuestos_manager.actualizar_repuesto(repuesto_id, codigo, nombre, precio, cantidad, proveedor)
        messagebox.showinfo("Éxito", "Repuesto actualizado")
        self.listar_repuestos()

    def eliminar_repuesto(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione un repuesto")
            return
        repuesto_id = self.tree.item(selected[0])["values"][0]
        repuestos_manager.eliminar_repuesto(repuesto_id)
        messagebox.showinfo("Éxito", "Repuesto eliminado")
        self.listar_repuestos()
