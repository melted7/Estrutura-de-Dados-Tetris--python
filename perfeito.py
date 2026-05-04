num = int(input("Número: "))

print(f"Divisores do {num}: 1", end="")
soma = 1

# 5 / 2 => 2.5 e 5 // 2 => 2 (// para divisão inteira)
for i in range(2, num//2+1):
    if num % i == 0:
        print(f", {i}", end="")
        soma = soma + i        

print()
print(f"Soma dos Divisores: {soma}")        

if soma == num:
    print(f"{num} É um número PERFEITO")        
else:
    print(f"{num} NÃO É um número PERFEITO")        
    