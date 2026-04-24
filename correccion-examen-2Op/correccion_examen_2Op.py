MAX = 10


cola1 = []
cola2 = []

nombres = [
    "Elemento1","Elemento2","Elemento3","Elemento4","Elemento5",
    "Elemento6","Elemento7","Elemento8","Elemento9","Elemento10"
]


print("Ingrese 10 valores float:")
for i in range(MAX):
    valor = float(input(f"{nombres[i]}: "))
    cola1.append((nombres[i], valor))

print("\nIngrese 10 nombres de animales:")
for i in range(MAX):
    dato = input(f"Animal {i+1}: ")
    cola2.append(dato)

def mostrar_colas():
    print("\nRecorrido Cola 1 (FIFO):")
    for i in range(len(cola1)):
        print(f"Posicion {i} -> {cola1[i][0]}: {cola1[i][1]}")

    print("\nRecorrido Cola 2 (FIFO):")
    for i in range(len(cola2)):
        print(f"Posicion {i} -> {cola2[i]}")


def eliminar_colas():
    if cola1:
        print("\nEliminando de Cola 1...")
        print(f"Posicion: 0")
        print(f"Valor a borrar: {cola1[0][1]}")
        cola1.pop(0)
        print("Elemento eliminado")

    if cola2:
        print("\nEliminando de Cola 2...")
        print(f"Posicion: 0")
        print(f"Valor a borrar: {cola2[0]}")
        cola2.pop(0)
        print("Elemento eliminado")


mostrar_colas()
eliminar_colas()
