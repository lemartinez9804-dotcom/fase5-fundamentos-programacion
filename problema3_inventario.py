# Curso: Fundamentos de Programacion (213022)
# Actividad: Fase 5 - Evaluacion Final POA
#Problema 3: Control y reabastecimiento de inventario

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un articulo.
    Si el stock actual es menor al minimo, retorna la diferencia.
    Si es mayor o igual, retorna 0.
    """
    if stock_actual<stock_minimo:
        cantidad=stock_minimo-stock_actual
    else:
        cantidad=0
    return cantidad

def main():
    # Matriz de inventario: [Codigo, Nombre del articulo, Stock actual,Stock minimo requerido]
    inventario=[
        ["ART-01","Teclado Mecanico USB", 8,15],
        ["ART-02","Mouse Inalambrico Optico", 25,20],
        ["ART-03","Monitor LED 24 Pulgadas", 4,10],
        ["ART-04","Diadema con Microfono", 12,12],
        ["ART-05","Memoria USB 64GB",5,30],
        ["ART-06","Cable HDMI 2.0",18,15]
    ]

    print("=====================================================")
    print("      REPORTE DE REABASTECIMIENTO DE INVENTARIO      ")
    print("=====================================================")
    print(f"{'ARTICULO':<30} | {'CANTIDAD A SOLICITAR':<20}")
    print("-----------------------------------------------------")

    # Recorrido de la matriz para evaluar cada articulo
    for articulo in inventario:
        nombre_articulo=articulo[1]
        stock_actual=articulo[2]
        stock_minimo=articulo[3]

        # Llamado a la funcion modular
        a_pedir=calcular_cantidad_pedir(stock_actual,stock_minimo)

        print(f"{nombre_articulo:<30} | {a_pedir} unidades")

    print("=====================================================")

# Ejecucion del programa principal
if __name__ == "__main__":
    main()
        