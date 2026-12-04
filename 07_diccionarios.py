# 07_diccionarios.py

# Lista de movimientos
movimientos = [
    {"fecha": "01/12/2026", "concepto": "Compra supermercado", "importe": 45.50, "categoria": "Alimentación"},
    {"fecha": "02/12/2026", "concepto": "Gasolina", "importe": 30.00, "categoria": "Transporte"},
    {"fecha": "03/12/2026", "concepto": "Comida restaurante", "importe": 20.00, "categoria": "Alimentación"},
    {"fecha": "04/12/2026", "concepto": "Autobús", "importe": 15.00, "categoria": "Transporte"},
    {"fecha": "05/12/2026", "concepto": "Cine", "importe": 12.00, "categoria": "Ocio"}
]

# Recuento por categoría
recuento = {}

for movimiento in movimientos:
    categoria = movimiento["categoria"]

    if categoria in recuento:
        recuento[categoria] += 1
    else:
        recuento[categoria] = 1

# Mostrar movimientos
print("LISTA DE MOVIMIENTOS")

for movimiento in movimientos:
    print(movimiento)

# Mostrar recuento
print("\nRECUENTO POR CATEGORÍA")

for categoria, cantidad in recuento.items():
    print(f"{categoria}: {cantidad} movimientos")
