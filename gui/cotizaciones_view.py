# gui/cotizaciones_view.py

import tkinter as tk
from tkinter import ttk, messagebox
from managers import cotizaciones_manager, clientes_manager

class CotizacionesView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Cotizaciones")
        self.root.geometry("800x400")

        frm_form = tk.Frame(self.root)
        frm_form.pack(pady=10)

        tk.Label(frm_form, text="Fecha (YYYY-MM-DD):").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Cliente:").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(frm_form, text="Total:").grid(row=2, column=0, padx=5, pady=5)

        self.entry_fecha = tk.Entry(frm_form)
        self.entry_fecha.grid(row=0, column=1, padx=5, pady=5)

        self.combo_cliente = ttk.Combobox(frm_form, state="readonly")
        self.combo_cliente.grid(row=1, column=1, padx=5, pady=5)

        self.entry_total = tk.Entry(frm_form)
        self.entry_total.grid(row=2, column=1, padx=5, pady=5)

        frm_buttons = tk.Frame(frm_form)
        frm_buttons.grid(row=3, column=0, columnspan=2, pady=10)

        tk.Button(frm_buttons, text="Agregar", command=self.agregar_cotizacion).grid(row=0, column=0, padx=5)
        tk.Button(frm_buttons, text="Actualizar", command=self.actualizar_cotizacion).grid(row=0, column=1, padx=5)
        tk.Button(frm_buttons, text="Eliminar", command=self.eliminar_cotizacion).grid(row=0, column=2, padx=5)
        tk.Button(frm_buttons, text="Refrescar", command=self.listar_cotizaciones).grid(row=0, column=3, padx=5)

        self.tree = ttk.Treeview(self.root, columns=("ID","Fecha","Cliente","Total"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.column("ID", width=50)
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        self.listar_clientes()
        self.listar_cotizaciones()

    def listar_clientes(self):
        clientes = clientes_manager.listar_clientes()
        self.clientes = {c["nombre"]: c["id"] for c in clientes}
        self.combo_cliente["values"] = list(self.clientes.keys())

    def listar_cotizaciones(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        cotizaciones = cotizaciones_manager.listar_cotizaciones()
        for c in cotizaciones:
            cliente = clientes_manager.buscar_cliente_por_id(c["cliente_id"])
            cliente_nombre = cliente["nombre"] if cliente else "Desconocido"
            self.tree.insert("", tk.END, values=(c["id"], c["fecha"], cliente_nombre, c["total"]))

    def agregar_cotizacion(self):
        fecha = self.entry_fecha.get()
        cliente_nombre = self.combo_cliente.get()
        if not cliente_nombre:
            messagebox.showwarning("Validación", "Seleccione un cliente")
            return
        cliente_id = self.clientes[cliente_nombre]
        try:
            total = float(self.entry_total.get())
        except:
            messagebox.showwarning("Validación", "Total inválido")
            return
        cotizaciones_manager.agregar_cotizacion(fecha, cliente_id, total)
        messagebox.showinfo("Éxito", "Cotización agregada")
        self.listar_cotizaciones()

    def actualizar_cotizacion(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione una cotización")
            return
        cotizacion_id = self.tree.item(selected[0])["values"][0]
        fecha = self.entry_fecha.get()
        cliente_id = self.clientes[self.combo_cliente.get()]
        try:
            total = float(self.entry_total.get())
        except:
            messagebox.showwarning("Validación", "Total inválido")
            return
        cotizaciones_manager.actualizar_cotizacion(cotizacion_id, fecha, cliente_id, total)
        messagebox.showinfo("Éxito", "Cotización actualizada")
        self.listar_cotizaciones()

    def eliminar_cotizacion(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Validación", "Seleccione una cotización")
            return
        cotizacion_id = self.tree.item(selected[0])["values"][0]
        cotizaciones_manager.eliminar_cotizacion(cotizacion_id)
        messagebox.showinfo("Éxito", "Cotización eliminada")
        self.listar_cotizaciones()
        servicio_id = self.tree.item(selected[0])["values"][0]