# Entrar com 10 números e imprimir a metade de cada número


numeros = []
for i in range(10):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

print("\n--- Calculando as metades ---")
for num in numeros:
    print(f"A metade de {num} é {num / 2}")