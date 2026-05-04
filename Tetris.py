import time
import random
import os
import msvcrt #import para pegar as teclas (input exige enter)
from colorama import init, Fore, Style



velocidade = 0.5
nivel = 0
pontos = 0
linhas_totais = 0

largura = 20

linha = "=" * largura



def colorir_texto(texto):
    cores = [
        Fore.RED,
        Fore.YELLOW,
        Fore.GREEN,
        Fore.CYAN,
        Fore.BLUE,
        Fore.MAGENTA
    ]
    resultado = ""
    cor_index = 0

    for c in texto:
        if c not in [" ", "-", "<", ">","."]:
            cor = cores[cor_index % len(cores)]
            resultado += f"{cor}{c}"
            cor_index += 1
        else:
            resultado += c
    return resultado + Style.RESET_ALL









#Tamanho do Tabuleiro
linhas = 20
colunas = 20
tabuleiro = [[0 for _ in range(colunas)] for _ in range(linhas)]






def tem_peca(i, j, peca, linha_peca, coluna_peca):
    altura_peca = len(peca)
    largura_peca = len(peca[0])


    if (linha_peca <= i < linha_peca + altura_peca and coluna_peca <= j < coluna_peca + largura_peca):
        pi = i - linha_peca
        pj = j - coluna_peca

        return peca[pi][pj] == 1
    return False


def monta_tabuleiro(tabuleiro, peca, linha_peca, coluna_peca):

    largura = len(tabuleiro[0])

    print("-" * (largura + 2))

    for i in range(len(tabuleiro)):
        linha_str = "|"

        for j in range(largura):
            if tem_peca(i, j, peca, linha_peca, coluna_peca):
                linha_str += "#"
            else:
                if tabuleiro[i][j] == 0:
                    linha_str += ' '
                else:
                    linha_str += '#'

        linha_str += "|"
        print(linha_str)

    print("-" * (largura + 2))


pecas = [     #formato aproximado
    [[1,1],         #o
    [1,1]],   

    [[1, 1, 1, 1]], #I

    [[1, 0, 0],     #L
    [1, 1, 1, ]],

    [[0, 0, 1],
    [1, 1, 1]],     #J 

    # [[0, 1, 1],     #S
    # [1, 1, 0]],

    # [[1, 1, 0],     #Z  
    # [0, 1, 1]],

    [[0, 1, 0],     #T
    [1, 1, 1]]
]


def nova_peca():
    return random.choice(pecas)


peca = nova_peca()

linha_peca = 0
coluna_peca = len(tabuleiro[0]) // 2 - len(peca[0]) // 2



def fixar_peca(tabuleiro, peca, linha_peca, coluna_peca):
    for i in range(len(peca)):
        for j in range(len(peca[0])):
            if peca[i][j] == 1:

                linha = linha_peca + i
                coluna = coluna_peca + j

                if 0 <=linha < len(tabuleiro) and 0 <= coluna < len(tabuleiro[0]):
                    tabuleiro[linha][coluna] = 1


#verifica se a Peça pode descer mais ou tem peças
def pode_descer(tabuleiro, peca, linha_peca, coluna_peca):
    for i in range(len(peca)):
        for j in range(len(peca[0])):
            if peca[i][j] == 1:

                nova_linha = linha_peca + i + 1
                nova_coluna = coluna_peca + j 

                #bateu no chao
                if nova_linha >= len(tabuleiro):
                    return False

                #bateu em outra peça
                if tabuleiro[nova_linha][nova_coluna] == 1:
                    return False
    return True

def limpar_linhas(tabuleiro):
    novo_tabuleiro = []

    for linha in tabuleiro:
        if not all(c == 1 for c in linha):
            novo_tabuleiro.append(linha)

    linhas_removidas = len(tabuleiro) - len(novo_tabuleiro)

    while len(novo_tabuleiro) < len(tabuleiro):
        novo_tabuleiro.insert(0,[0]*len(tabuleiro[0]))
    
    return novo_tabuleiro, linhas_removidas



def pode_mover_esquerda(tabuleiro, peca, linha_peca, coluna_peca):
    for i in range(len(peca)):
        for j in range(len(peca[0])):
            if peca[i][j] == 1:
                nova_coluna = coluna_peca + j - 1
                nova_linha = linha_peca + i 

                #Bateu na parede
                if nova_coluna < 0:
                    return False
                #bateu em peça
                if tabuleiro[nova_linha][nova_coluna] == 1:
                    return False
    return True


def pode_mover_direita(tabuleiro, peca, linha_peca, coluna_peca):
    for i in range(len(peca)):
        for j in range(len(peca[0])):
            if peca[i][j] == 1:
                nova_coluna = coluna_peca + j + 1
                nova_linha = linha_peca + i 

                #Bateu na parede
                if nova_coluna >= len(tabuleiro[0]):
                    return False
                #bateu em peça
                if tabuleiro[nova_linha][nova_coluna] == 1:
                    return False
    return True


def game_over(tabuleiro, peca, linha_peca, coluna_peca):
    for i in range(len(peca)):
        for j in range(len(peca[0])):
            if peca[i][j] == 1:
                linha = linha_peca + i
                coluna = coluna_peca + j
                
                if (linha < 0 or
                    linha >= len(tabuleiro) or
                    coluna < 0 or
                    coluna >= len(tabuleiro[0]) or
                    tabuleiro[linha][coluna] == 1):
                    return True

    return False








########################## Programa Principal loop das peças caindo ######################
tempo_inicial = time.time()
while True:
    os.system('cls')
    print(linha)
    print(colorir_texto("T.E.T.R.I.S".center(largura)))
    print(linha)

    print('1. Jogar')
    print('2. Ver Ranking')
    print('3. Sair')

    opcao = input('Selecione uma Opção: ')

    # Jogar
    if opcao == "1":
        nome = input('Digite o nome do Jogador: ')

        # Resete do tabuleiro
        tabuleiro = [[0 for _ in range(colunas)] for _ in range(linhas)]
        pontos = 0
        nivel = 1
        linhas_totais = 0

        peca = nova_peca()
        linha_peca = 0
        coluna_peca = len(tabuleiro[0]) // 2 - len(peca[0]) // 2

        tempo_inicial = time.time()

        while True:
            os.system('cls')
            print(linha)
            print(colorir_texto("T.E.T.R.I.S".center(largura)))
            print(linha)

            print(f"Jogador: {nome} | Nivel: {nivel} | Pontos: {pontos}")
            monta_tabuleiro(tabuleiro, peca, linha_peca, coluna_peca)

            velocidade = max(0.05, 0.5 - (nivel-1)*0.05)
            time.sleep(velocidade)

            # input sem enter
            if msvcrt.kbhit():
                tecla = msvcrt.getch().decode('utf-8')

                if tecla == 'a':
                    if pode_mover_esquerda(tabuleiro, peca, linha_peca, coluna_peca):
                        coluna_peca -= 1

                elif tecla == 'd':
                    if pode_mover_direita(tabuleiro, peca, linha_peca, coluna_peca):
                        coluna_peca += 1

                elif tecla == 's':
                    if pode_descer(tabuleiro, peca, linha_peca, coluna_peca):
                        linha_peca += 1

            # Queda das peças
            if pode_descer(tabuleiro, peca, linha_peca, coluna_peca):
                linha_peca += 1
            else:
                fixar_peca(tabuleiro, peca, linha_peca, coluna_peca)
                tabuleiro, removidas = limpar_linhas(tabuleiro)
                linhas_totais += removidas

                nivel = linhas_totais // 10 + 1

                if removidas == 1:
                    pontos += 40 * nivel
                elif removidas == 2:
                    pontos += 100 * nivel
                elif removidas == 3:
                    pontos += 300 * nivel
                elif removidas == 4:
                    pontos += 1200 * nivel

                peca = nova_peca()
                linha_peca = 0
                coluna_peca = len(tabuleiro[0]) // 2 - len(peca[0]) // 2

                if game_over(tabuleiro, peca, linha_peca, coluna_peca):
                    tempo_final = time.time()
                    duracao = int(tempo_final - tempo_inicial)

                    os.system('cls')
                    print(f'GAME OVER, {nome}!')
                    print(f'Nivel: {nivel} | Pontos: {pontos} | Tempo: {duracao}s')
                    # Após o game Over Lê o arquivo e salva os dados
                    arquivo = "ranking.txt"
                    dados = {}
                    
                    with open(arquivo, "a") as arq:
                        arq.write(f"{nome};{pontos};{duracao}\n")
                    
                    input('Aperte Enter para continuar...')
                    break 



    # Ranking
    elif opcao == "2":
        os.system('cls')
        largura2 = 43
        print("="*43)
        
        print(colorir_texto("RANKING DOS JOGADORES ".center(largura2)))

        print("="*43)
        print("Nº Nome do Jogador.........: Pontos Tempo.:")



        if os.path.isfile("ranking.txt"):
            with open("ranking.txt", "r") as arq:
                dados = arq.readlines()

            
            ranking = sorted(
                dados,
                key=lambda x: (int(x.split(';')[1]), -int(x.split(';')[2])),
                reverse=True
            )

            for i, linha_rank in enumerate(ranking, start=1):
                nome_r, pontos_r, tempo_r = linha_rank.strip().split(";")
                print(f"{i:2d} {nome_r:25s}   {int(pontos_r):4d}   {int(tempo_r):3d} seg")
        else:
            print("Nenhum ranking ainda.")

        input("\nPressione Enter para voltar...")

    # Sair
    elif opcao == "3":
        break

    else:
        print("Opção inválida!")
        time.sleep(1)                  


# dados = []

# if os.path.isfile("ranking.txt"):
#     with open("ranking.txt", "r") as arq:
#         dados = arq.readlines()

# dados.append(f"{nome};{pontos};{duracao}\n")


# with open("ranking.txt", "a+") as arq:
#     arq.write(f"{nome};{pontos};{duracao}")






# # ---- Rotina para classificar (Ranking)
# ranking = sorted(dados, key=lambda x: (int(x.split(';')[1]), int(x.split(';')[2])*-1), reverse=True)

# print()
# print("="*43)
# print("---------< RANKING DOS JOGADORES >---------")
# print("="*43)
# print("Nº Nome do Jogador.........: Pontos Tempo.:")
        
# posicao = 0        
# for linha in ranking:
#     partes = linha.split(";")    
#     posicao += 1
#     if partes[0] == nome and int(partes[1]) == pontos and int(partes[2]) == duracao:    
#         print(f"{posicao:2d} {partes[0]:25s}   {int(partes[1]):2d}   {int(partes[2]):3d} seg")
#     else:
#         print(f"{posicao:2d} {partes[0]:25s}   {int(partes[1]):2d}   {int(partes[2]):3d} seg")