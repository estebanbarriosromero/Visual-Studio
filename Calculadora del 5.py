try:
    n = int(input("Ingrese el número de longitud de tu tabla (1-10000): "))
    if 1 <= n <= 10000:
        for i in range(1, n + 1):
            resultado = i * 5
            print(f" {i} * 5 = {resultado}")
    else:
        print("El numero debe estar entre 1 y 10000")
except ValueError:
    print("Por favor, ingrese un número válido.")
   
numero = int(input("¿Por qué número quieres multiplicar el 5?: "))

resultado = 5 * numero

print(f"5 x {numero} = {resultado}")
