# =====================================================================
# PROBLEMA 3: HERRAMIENTA DE AUDITORÍA DE INVENTARIO Y REABASTECIMIENTO
# =====================================================================

# 1. Datos Iniciales - Matriz de Inventario (Mínimo 5 artículos)
# Estructura de cada fila: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["ART01", "Cuadernos", 15, 50],
    ["ART02", "Bolígrafos", 120, 100],
    ["ART03", "Marcadores", 8, 30],
    ["ART04", "Tijeras", 25, 20],
    ["ART05", "Pegamento", 3, 15]
]

# 2. Módulo (Función) para determinar la cantidad exacta a pedir
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    # Lógica de Negocio:
    # Si el Stock Actual es menor al Stock Mínimo, se pide la diferencia.
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    # Si el Stock Actual es suficiente (mayor o igual), la cantidad es cero.
    else:
        return 0

# 3. Procesamiento y Salida de Resultados
print("=== LISTA DE PEDIDOS REQUERIDOS ===")

# Recorremos la matriz artículo por artículo utilizando un ciclo for
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_act = articulo[2]
    stock_min = articulo[3]
    
    # Llamada al módulo pasándole el stock actual y mínimo del producto
    cantidad_pedido = calcular_cantidad_a_pedir(stock_act, stock_min)
    
    # Condicional para mostrar únicamente los artículos que necesitan ser solicitados
    if cantidad_pedido > 0:
        print(f"Artículo: {nombre:<12} | Cantidad exacta a solicitar: {cantidad_pedido}")
