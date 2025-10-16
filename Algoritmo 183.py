# Entrar com 10 números e imprimir o quadrado de cada número

for i in range(10):
    # Pede para o usuário digitar um número e o converte para float
    num = float(input(f"Digite o {i+1}º número:"))
    
    # Calcula o quadrado do número
    quadrado = num ** 2
    
    # Imprime o resultado formatado
    print(f"O quadrado de {num} é {quadrado}")