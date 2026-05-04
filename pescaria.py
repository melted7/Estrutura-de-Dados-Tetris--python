pessoas = int(input("Nº de Pessoas: "))
peixes = int(input("Nº de Peixes: "))

if peixes <= pessoas:
    valor = pessoas * 20
else:
    extras = peixes - pessoas
    valor = (pessoas * 20) + (extras * 12)
    
print(f"Valor a Pagar R$: {valor:.2f}")