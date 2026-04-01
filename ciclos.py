# --- EJERCICIO 1: Uso básico de while ---

contador_progreso = 1
while contador_progreso <= 5:
    print(contador_progreso)
    contador_progreso += 1

# --- EJERCICIO 2: Uso básico de for ---

lista_frutas = ["manzana", "plátano", "naranja"]
for fruta_actual in lista_frutas:
    print(fruta_actual)

# --- EJERCICIO 3: Condición en un ciclo ---
for numero_evaluado in range(1, 11):
    if numero_evaluado % 2 == 0:
        print(f"{numero_evaluado}: Par")
    else:
        print(f"{numero_evaluado}: Impar")

# --- EJERCICIO 4: Ciclo infinito controlado con break ---

while True:
    numero_ingresado = int(input("Ingresa un número (0 para salir): "))
    if numero_ingresado == 0:
        print("Saliendo del ciclo...")
        break

# --- EJERCICIO 5: Ciclo anidado ---

for i in range(1, 4):
    print(f"\n--- Tabla del {i} ---")
    for j in range(1, 11):
        resultado_multiplicacion = i * j
        print(f"{i} x {j} = {resultado_multiplicacion}")

# --- EJERCICIO 6: Uso de continue ---

lista_nombres = ["Ana", "Juan", "Pedro", "Maria"]
for nombre_persona in lista_nombres:
    if nombre_persona == "Juan":
        continue
    print(nombre_persona)