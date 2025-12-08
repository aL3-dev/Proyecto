# script para generar diagrama ER
# install requerimientos: pip install matplotlib networkx

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import Rectangle
import numpy as np

def crear_diagrama_er():
    # Crear figura
    fig, ax = plt.subplots(1, 1, figsize=(14, 10))
    
    # Definir posiciones de las entidades
    posiciones = {
        'clientes': (0, 4),
        'vehiculos': (3, 4),
        'empleados': (6, 4),
        'servicios': (4.5, 2),
        'repuestos': (0, 0),
        'cotizaciones': (3, 0)
    }
    
    # Dibujar rectangulos para las entidades
    entidades = list(posiciones.keys())
    for entidad, (x, y) in posiciones.items():
        # Obtener dimensiones basadas en la longitud del nombre
        width = len(entidad) * 0.3 + 1.5
        height = 0.8
        rect = Rectangle((x - width/2, y - height/2), width, height, 
                        linewidth=1, edgecolor='black', facecolor='lightblue', 
                        alpha=0.7)
        ax.add_patch(rect)
        ax.text(x, y, entidad.upper(), ha='center', va='center', 
                fontsize=10, fontweight='bold')
    
    # Dibujar relaciones entre entidades
    relaciones = [
        ('clientes', 'vehiculos', '1 a N'),  # Un cliente puede tener varios vehiculos
        ('vehiculos', 'servicios', '1 a N'),  # Un vehiculo puede tener varios servicios
        ('empleados', 'servicios', '1 a N'),  # Un empleado puede realizar varios servicios
        ('clientes', 'cotizaciones', '1 a N'),  # Un cliente puede tener varias cotizaciones
    ]
    
    for entidad1, entidad2, cardinalidad in relaciones:
        x1, y1 = posiciones[entidad1]
        x2, y2 = posiciones[entidad2]
        
        # Dibujar linea de relacion
        ax.plot([x1, x2], [y1, y2], 'k-', linewidth=1)
        
        # Agregar texto de cardinalidad
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(mid_x, mid_y, cardinalidad, ha='center', va='center', 
                bbox=dict(boxstyle="round,pad=0.2", facecolor="white", alpha=0.8),
                fontsize=8)
    
    # Agregar titulos y leyenda
    ax.set_xlim(-1.5, 7.5)
    ax.set_ylim(-1, 5.5)
    ax.set_title('Diagrama Entidad-Relacion - Sistema de Gestion de Taller Mecanico', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.axis('off')
    
    # Guardar la imagen
    plt.tight_layout()
    plt.savefig('C:/Users/aleja/Desktop/Proyecto/docs/database/ER_diagram.png', 
                dpi=300, bbox_inches='tight', pad_inches=0.2)
    plt.show()
    
if __name__ == '__main__':
    crear_diagrama_er()
    print('Diagrama ER generado correctamente en docs/database/ER_diagram.png')