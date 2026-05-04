import random
import time
import os

temp = '🐯🐯🐷🐷🐻🐻🦉🦉🦈🦈🦅🦅🦧🦧🐺🐺' 
figuras = list(temp) #COnverte string em lista

print('='*40)
print('Jogo da Memória')
print('='*40)

jogador = input('\nNome do Jogador: ')
pontos = 0




jogo = []
apostas = []



#Matriz dos bichos sorteados (jogo) e das postas (corretas)
def preenche_matriz():
    for i in range(4):
        jogo.append([])
        apostas.append([])
        for _ in range(4):
            num = random.randint(0, len(figuras) - 1)
            jogo[i].append(figuras[num])
            apostas[i].append("🟥")
            figuras.pop(num)


preenche_matriz()
# print(jogo)
# print(apostas)




def mostra_tabuleiro():
    os.system('cls')
    print('   1   2   3   4')
    for i in range(4):
        print(i + 1, end='')
        for j in range(4):
            print(f' {jogo[i][j]} ', end='')
        print('\n')

    print('Memorize a posição dos bichos no Tabuleiro....')
    time.sleep(2)

    print('Contagem Regressiva: ', end='')

    for i in range(10, 0, -1):
        print(i, end=' ', flush=True)
        time.sleep(1)


mostra_tabuleiro()



def mostra_aposta():
    os.system('cls')
    print('   1   2   3   4')
    for i in range(4):
        print(i + 1, end='')
        for j in range(4):
            print(f' {apostas[i][j]} ', end='')
        print('\n')

# mostra_aposta()


def realiza_aposta(num):
    while True:
        mostra_aposta()
        posicao = input(f'{num}ª Coordenada (linha e coluna): ')
        if len(posicao) != 2 or " ":
            print('Informe uma dezena (12, 23, 31, .....)')
            time.sleep(2)
            continue
        x = int(posicao[0]) -1
        y = int(posicao[1]) -1

        try:
            if apostas[x][y] == '🟥':
                apostas[x][y] = jogo[x][y]
                break
            else:
                print('Coordenada ja Apostada... Tente outra')
                time.sleep(2)
        except IndexError:
            print('Coordenada inválida. Repita')
            time.sleep(2)

    
    return x, y 



def verifica_tabuleiro():
    faltam = 0
    for i in range(4):
        for j in range(4):
            if apostas[i][j] == '🟥':
                faltam += 1
    return faltam


tempo_inicial = time.time()


#################################### Programa Principal

while True:
    x1, y1 = realiza_aposta(1)
    x2, y2 = realiza_aposta(2)
    mostra_aposta()

    if apostas[x1][y1] == apostas[x2][y2]:
        print('Você Acertou!')
        contador = verifica_tabuleiro()
        if contador == 0:
            print(f'Parabéns {jogador} você Venceu!!!')
            pontos += 10
            break
        else:
            print(f'Faltam Descobrir: {contador//2} bicho(s)')
        time.sleep(2)
    else:
        print('Errou... Tente Novamente!')
        time.sleep(2)
        apostas[x1][y1] = '🟥'
        apostas[x2][y2] = '🟥'
        continuar = input('Deseja Continuar? (S/N): ').upper()
        if continuar == 'N':
            break    


tempo_final = time.time()
duracao = int(tempo_final - tempo_inicial)
print(f'\n\nJogador: {jogador}')
print(f'Total de Pontos: {pontos}')
print(f'Duração do Jogo: {duracao} segundos')