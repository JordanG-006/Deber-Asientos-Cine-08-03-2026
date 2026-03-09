# Reserva de un asiento en sala de cine

# Crear la matriz de 3 filas x 4 columnas
asientos = [[0,0,0,0],
            [0,0,0,0],
            [0,0,0,0]]

# Pedir fila y columna
print("Ingrese fila (0 a 2):")   # solo 3 filas
f = int(input())
print("Ingrese columna (0 a 3):")  # solo 4 columnas
c = int(input())

# Reservar asiento
asientos[f][c] = 1

# Mostrar estado de la sala
print("Estado de la sala:")
for i in range(3):        # 3 filas
    for j in range(4):    # 4 columnas
        print(asientos[i][j], end=" ")
    print()
