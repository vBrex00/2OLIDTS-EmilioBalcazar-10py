MaxTam = 10

datos     = [0]     * MaxTam
siguiente = [-1]    * MaxTam
usado     = [False] * MaxTam
cabeza    = -1

def espacio_libre():
    for i in range(MaxTam):
        if not usado[i]:
            return i
    return -1

respuesta = input("Desea agregar elementos? (s/n): ")

while respuesta == 's' or respuesta == 'S':
    i = espacio_libre()
    if i == -1:
        print("Lista llena.")
        break

    datos[i]     = int(input("Ingrese elemento: "))
    siguiente[i] = -1
    usado[i]     = True

    if cabeza == -1:
        cabeza = i
    else:
        actual = cabeza
        while siguiente[actual] != -1:
            actual = siguiente[actual]
        siguiente[actual] = i

    respuesta = input("Elemento agregado. Desea agregar otro? (s/n): ")

if cabeza == -1:
    print("La lista esta vacia.")
else:
    print("Primer elemento:", datos[cabeza])

    temp   = cabeza
    cabeza = siguiente[cabeza]
    usado[temp] = False
    print("Primer elemento eliminado.")

    print("Lista actual: ", end="")
    actual = cabeza
    while actual != -1:
        print(datos[actual], end=" ")
        actual = siguiente[actual]
    print()