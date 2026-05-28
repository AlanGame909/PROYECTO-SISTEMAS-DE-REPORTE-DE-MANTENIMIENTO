import os
os.system('cls')

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import mysql.connector

# =====================================
# CONEXIÓN A MYSQL
# =====================================

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="servicio_social_mantenimiento"
)

cursor = conexion.cursor()

# =====================================
# FUNCIÓN GUARDAR REPORTE
# =====================================

def guardar_reporte():

    estudiante = entry_estudiante.get()
    area = entry_area.get()
    prioridad = entry_prioridad.get()
    titulo = entry_titulo.get()
    descripcion = entry_descripcion.get()
    ubicacion = entry_ubicacion.get()

    sql = """
    INSERT INTO reportes
    (id_estudiante, id_area, id_prioridad, titulo, descripcion, ubicacion)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    valores = (
        estudiante,
        area,
        prioridad,
        titulo,
        descripcion,
        ubicacion
    )

    cursor.execute(sql, valores)
    conexion.commit()

    messagebox.showinfo(
        "Éxito",
        "Reporte guardado correctamente"
    )

    limpiar_campos()
    mostrar_reportes()

# =====================================
# FUNCIÓN MOSTRAR REPORTES
# =====================================

def mostrar_reportes():

    for fila in tabla.get_children():
        tabla.delete(fila)

    cursor.execute("SELECT * FROM reportes")

    resultados = cursor.fetchall()

    for dato in resultados:
        tabla.insert("", tk.END, values=dato)

# =====================================
# FUNCIÓN LIMPIAR CAMPOS
# =====================================

def limpiar_campos():
    
    entry_estudiante.delete(0, tk.END)
    entry_area.delete(0, tk.END)
    entry_prioridad.delete(0, tk.END)
    entry_titulo.delete(0, tk.END)
    entry_descripcion.delete(0, tk.END)
    entry_ubicacion.delete(0, tk.END)

# =====================================
# FUNCIÓN CARGAR DATOS
# =====================================

def cargar_datos():

    seleccion = tabla.selection()

    if not seleccion:
        messagebox.showwarning(
            "Advertencia",
            "Selecciona un reporte"
        )
        return

    item = tabla.item(seleccion)

    datos = item['values']

    entry_estudiante.delete(0, tk.END)
    entry_estudiante.insert(0, datos[1])

    entry_area.delete(0, tk.END)
    entry_area.insert(0, datos[2])

    entry_prioridad.delete(0, tk.END)
    entry_prioridad.insert(0, datos[3])

    entry_titulo.delete(0, tk.END)
    entry_titulo.insert(0, datos[4])

    entry_descripcion.delete(0, tk.END)
    entry_descripcion.insert(0, datos[5])

    entry_ubicacion.delete(0, tk.END)
    entry_ubicacion.insert(0, datos[6])

# =====================================
# FUNCIÓN ELIMINAR REPORTE
# =====================================

def eliminar_reporte():

    seleccion = tabla.selection()

    if not seleccion:
        messagebox.showwarning(
            "Advertencia",
            "Selecciona un reporte"
        )
        return

    item = tabla.item(seleccion)

    id_reporte = item['values'][0]

    sql = "DELETE FROM reportes WHERE id_reporte = %s"

    cursor.execute(sql, (id_reporte,))
    conexion.commit()

    messagebox.showinfo(
        "Éxito",
        "Reporte eliminado correctamente"
    )

    mostrar_reportes()
    
# =====================================
# FUNCIÓN ACTUALIZAR
# =====================================

def actualizar_reporte():

    seleccion = tabla.selection()

    if not seleccion:
        messagebox.showwarning(
            "Advertencia",
            "Selecciona un reporte"
        )
        return

    item = tabla.item(seleccion)

    id_reporte = item['values'][0]

    sql = """
    UPDATE reportes
    SET
        id_estudiante=%s,
        id_area=%s,
        id_prioridad=%s,
        titulo=%s,
        descripcion=%s,
        ubicacion=%s
    WHERE id_reporte=%s
    """

    valores = (
        entry_estudiante.get(),
        entry_area.get(),
        entry_prioridad.get(),
        entry_titulo.get(),
        entry_descripcion.get(),
        entry_ubicacion.get(),
        id_reporte
    )

    cursor.execute(sql, valores)
    conexion.commit()

    messagebox.showinfo(
        "Éxito",
        "Reporte actualizado"
    )

    limpiar_campos()
    mostrar_reportes()
    
    # =====================================
# FUNCIÓN CARGAR DATOS
# =====================================

def cargar_datos():

    seleccion = tabla.selection()

    if not seleccion:
        messagebox.showwarning(
            "Advertencia",
            "Selecciona un reporte"
        )
        return

    item = tabla.item(seleccion)

    datos = item['values']

    entry_estudiante.delete(0, tk.END)
    entry_estudiante.insert(0, datos[1])

    entry_area.delete(0, tk.END)
    entry_area.insert(0, datos[2])

    entry_prioridad.delete(0, tk.END)
    entry_prioridad.insert(0, datos[3])

    entry_titulo.delete(0, tk.END)
    entry_titulo.insert(0, datos[4])

    entry_descripcion.delete(0, tk.END)
    entry_descripcion.insert(0, datos[5])

    entry_ubicacion.delete(0, tk.END)
    entry_ubicacion.insert(0, datos[6])

# =====================================
# FUNCIÓN ACTUALIZAR
# =====================================

def actualizar_reporte():

    seleccion = tabla.selection()

    if not seleccion:
        messagebox.showwarning(
            "Advertencia",
            "Selecciona un reporte"
        )
        return

    item = tabla.item(seleccion)

    id_reporte = item['values'][0]

    sql = """
    UPDATE reportes
    SET
        id_estudiante=%s,
        id_area=%s,
        id_prioridad=%s,
        titulo=%s,
        descripcion=%s,
        ubicacion=%s
    WHERE id_reporte=%s
    """

    valores = (
        entry_estudiante.get(),
        entry_area.get(),
        entry_prioridad.get(),
        entry_titulo.get(),
        entry_descripcion.get(),
        entry_ubicacion.get(),
        id_reporte
    )

    cursor.execute(sql, valores)
    conexion.commit()

    messagebox.showinfo(
        "Éxito",
        "Reporte actualizado"
    )

    limpiar_campos()
    mostrar_reportes()
    
# =====================================
# CREAR VENTANA
# =====================================

ventana = tk.Tk()
ventana.title("Sistema de Reportes")
ventana.geometry("1100x650")
ventana.config(bg="#dfe6e9")

# =====================================
# TÍTULO
# =====================================

titulo = tk.Label(
    ventana,
    text="Sistema de Reportes de Mantenimiento",
    font=("Arial", 18, "bold"),
    bg="#dfe6e9"
)

titulo.pack(pady=10)

# =====================================
# FRAME FORMULARIO
# =====================================

frame_formulario = tk.Frame(
    ventana,
    bg="#dfe6e9"
)

frame_formulario.pack(pady=10)

# =====================================
# CAMPOS
# =====================================

tk.Label(
    frame_formulario,
    text="ID Estudiante",
    bg="#dfe6e9"
).grid(row=0, column=0, padx=5, pady=5)

entry_estudiante = tk.Entry(frame_formulario)
entry_estudiante.grid(row=0, column=1, padx=5)

tk.Label(
    frame_formulario,
    text="ID Área",
    bg="#dfe6e9"
).grid(row=1, column=0, padx=5, pady=5)

entry_area = tk.Entry(frame_formulario)
entry_area.grid(row=1, column=1, padx=5)

tk.Label(
    frame_formulario,
    text="ID Prioridad",
    bg="#dfe6e9"
).grid(row=2, column=0, padx=5, pady=5)

entry_prioridad = tk.Entry(frame_formulario)
entry_prioridad.grid(row=2, column=1, padx=5)

tk.Label(
    frame_formulario,
    text="Título",
    bg="#dfe6e9"
).grid(row=3, column=0, padx=5, pady=5)

entry_titulo = tk.Entry(frame_formulario, width=40)
entry_titulo.grid(row=3, column=1, padx=5)

tk.Label(
    frame_formulario,
    text="Descripción",
    bg="#dfe6e9"
).grid(row=4, column=0, padx=5, pady=5)

entry_descripcion = tk.Entry(frame_formulario, width=40)
entry_descripcion.grid(row=4, column=1, padx=5)

tk.Label(
    frame_formulario,
    text="Ubicación",
    bg="#dfe6e9"
).grid(row=5, column=0, padx=5, pady=5)

entry_ubicacion = tk.Entry(frame_formulario, width=40)
entry_ubicacion.grid(row=5, column=1, padx=5)

# =====================================
# BOTÓN GUARDAR
# =====================================

btn_guardar = tk.Button(
    ventana,
    text="Guardar Reporte",
    font=("Arial", 12, "bold"),
    bg="#0984e3",
    fg="white",
    padx=10,
    pady=5,
    command=guardar_reporte
)

btn_guardar.pack(pady=10)

# =====================================
# FRAME BOTONES
# =====================================

frame_botones = tk.Frame(
    ventana,
    bg="#dfe6e9"
)

frame_botones.pack(pady=10)

# =====================================
# BOTÓN EDITAR
# =====================================

btn_editar = tk.Button(
    frame_botones,
    text="Cargar Datos",
    font=("Arial", 11, "bold"),
    bg="#fdcb6e",
    padx=10,
    pady=5,
    command=cargar_datos
)

btn_editar.grid(row=0, column=0, padx=10)

# =====================================
# BOTÓN ACTUALIZAR
# =====================================

btn_actualizar = tk.Button(
    frame_botones,
    text="Actualizar",
    font=("Arial", 11, "bold"),
    bg="#00b894",
    fg="white",
    padx=10,
    pady=5,
    command=actualizar_reporte
)

btn_actualizar.grid(row=0, column=1, padx=10)

# =====================================
# BOTÓN ELIMINAR
# =====================================

btn_eliminar = tk.Button(
    frame_botones,
    text="Eliminar",
    font=("Arial", 11, "bold"),
    bg="#d63031",
    fg="white",
    padx=10,
    pady=5,
    command=eliminar_reporte
)

btn_eliminar.grid(row=0, column=2, padx=10)
# =====================================
# TABLA
# =====================================

columnas = (
    "ID",
    "Estudiante",
    "Área",
    "Prioridad",
    "Título",
    "Descripción",
    "Ubicación",
    "Estado",
    "Fecha"
)

tabla = ttk.Treeview(
    ventana,
    columns=columnas,
    show="headings",
    height=12
)

for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, width=120)

tabla.pack(fill="both", expand=True, padx=10, pady=10)

# =====================================
# MOSTRAR DATOS
# =====================================

mostrar_reportes()

# =====================================
# EJECUTAR VENTANA
# =====================================

ventana.mainloop()