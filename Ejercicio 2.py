# ------------------------------------------------
# PROBLEMA 2
# Gestión de precios de un menú de restaurante
# ------------------------------------------------

# Matriz del menú
# [Nombre del Producto, Categoría, Precio Base]

menu = [
    ["Hamburguesa Especial", "Comida Rápida", 25000],
    ["Pizza Familiar", "Comida Rápida", 42000],
    ["Ensalada César", "Saludable", 18000],
    ["Salmón a la Plancha", "Mariscos", 55000],
    ["Limonada Natural", "Bebidas", 8000],
    ["Pasta Alfredo", "Italiana", 35000]
]

# Categoría a la que se aplicará el descuento
categoria_objetivo = "Comida Rápida"

# Valor mínimo para aplicar promoción
umbral = 20000

# Porcentaje de descuento
descuento = 0.15


# ------------------------------------------------
# FUNCIÓN PARA CALCULAR EL PRECIO FINAL
# ------------------------------------------------

def calcular_precio_final(categoria, precio_base):

    # Verificar si cumple las condiciones
    if categoria == categoria_objetivo and precio_base > umbral:

        # Aplicar descuento
        precio_final = precio_base - (precio_base * descuento)

    else:

        # Mantener precio original
        precio_final = precio_base

    return precio_final


# ------------------------------------------------
# MOSTRAR RESULTADOS
# ------------------------------------------------

print("======================================")
print("       MENÚ DEL RESTAURANTE")
print("======================================\n")

# Recorrer la matriz
for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Calcular precio final
    precio_final = calcular_precio_final(categoria, precio_base)

    # Mostrar resultados
    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", round(precio_final, 2))
    print("--------------------------------------")