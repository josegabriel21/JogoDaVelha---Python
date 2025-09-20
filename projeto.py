import random
import time

#random, que o computador usa pra escolher jogadas aleatórias
#time, só pra dar uma pausa e parecer que ele tá “pensando” mesmo.

def desenha_tabuleiro(tabuleiro): #Argumento que mostra o tabuleiro na tela.
    print("\n   0   1   2")
    print("  -----------")
    print(f"0 | {tabuleiro[0][0]} | {tabuleiro[0][1]} | {tabuleiro[0][2]} |")
    print("  -----------")
    print(f"1 | {tabuleiro[1][0]} | {tabuleiro[1][1]} | {tabuleiro[1][2]} |")
    print("  -----------")
    print(f"2 | {tabuleiro[2][0]} | {tabuleiro[2][1]} | {tabuleiro[2][2]} |")
    print("  -----------\n")


def mostra_placar(placar, melhor_partida):#Exibe o placar atual e a melhor partida.
    print("\n placar geral")
    for nome, vitorias in placar.items():
        print(f"{nome}: {vitorias} vitórias")

    if melhor_partida["jogador"]:
        print(f" Melhor partida: {melhor_partida['jogador']} venceu em {melhor_partida['jogadas']} jogadas!")
    print("---------\n")


#Configuração inicial do jogo
print("Oi! Bem-vindo ao meu Jogo da Velha! ")

while True:
    print("Como você quer jogar?")
    print("  (1) Jogador vs. Jogador")
    print("  (2) Jogador vs. Computador")
    modo_de_jogo = input("Escolha o modo (1 ou 2): ")
    if modo_de_jogo in ['1', '2']:
        break
    else:
        print("Opa, escolha inválida. Tente de novo.")

# Pede o nome dos jogadores
nome_jogador1 = input("Qual o nome do Jogador 1 ('X')? ")
if modo_de_jogo == '1':
    nome_jogador2 = input("Qual o nome do Jogador 2 ('O')? ")
else:
    nome_jogador2 = "Computador"
    print(f"Beleza, {nome_jogador1}! Você vai jogar contra o {nome_jogador2}. ")

# Inicia as estatísticas
placar = {nome_jogador1: 0, nome_jogador2: 0, "Empates": 0}
melhor_partida = {"jogador": None, "jogadas": 10} #contabiliza a melhor partida, ou seja, quem ganhou com a menor quantidade de jogadas

jogador_inicial = 'X'

#Loop para jogar varias partidas
while True: #loop que vai ficar repetindo o jogo, so para quando o jogador não quiser jogar novamente.
    tabuleiro = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    jogadas_feitas = 0 #começa as jogadas do 0
    jogo_acabou = False #significa que a partida ainda está em andamento

    #Define quem começa
    if jogador_inicial == 'X':
        simbolo_da_vez = 'X'
        nome_da_vez = nome_jogador1
    else:
        simbolo_da_vez = 'O'
        nome_da_vez = nome_jogador2

    print(f"\n--- nova partida! ---")
    print(f"{nome_da_vez} ('{simbolo_da_vez}') começa jogando.")

    #Loop de uma única partida
    while not jogo_acabou: #enquanto o jogo não tiver acabado, continue jogando
        desenha_tabuleiro(tabuleiro)
        print(f"--> É a vez de: {nome_da_vez} ({simbolo_da_vez})")

        #2. Lógica da jogada (humano ou computador)
        if modo_de_jogo == '2' and nome_da_vez == "Computador":
            print("O Computador está pensando...")
            time.sleep(1.5) #o codigo espera um segundo e meio antes de continuar
            while True: #enquanto o jogador quiser continuar jogando, o jogo reinicia automaticamente
                linha, coluna = random.randint(0, 2), random.randint(0, 2) #gerar um número aleátorio
                if tabuleiro[linha][coluna] == ' ':  #verifica se está vazia
                    break  #se a posição estiver vazia, a jogada é aceita
        else:
            while True:
                try: #previne erros se digitar algo errado
                    linha = int(input(f"Digite a linha (0, 1 ou 2): "))
                    coluna = int(input(f"Digite a coluna (0, 1 ou 2): "))
                    if 0 <= linha <= 2 and 0 <= coluna <= 2 and tabuleiro[linha][coluna] == ' ': #verifica se a posição está dentro do limite, e se o lugar está vazio
                        break #se estiver tudo certo, a jogada vai ser aceita
                    else:
                        print("Posição inválida ou já ocupada. Tente outra.")
                except ValueError:
                    print("Isso não parece um número. Tente de novo.") #se digitar algo que não seja o número, vai mostrar uma mensagem de "tente novamente"

        tabuleiro[linha][coluna] = simbolo_da_vez
        jogadas_feitas += 1 #marca o tabuleiro com o símbolo do jogador atual e registra que uma jogada foi feita.

        # Checagem de vitória
        vencedor_encontrado = False
        for i in range(3):
            if (tabuleiro[i][0] == simbolo_da_vez and tabuleiro[i][1] == simbolo_da_vez and tabuleiro[i][
                2] == simbolo_da_vez) or \
                    (tabuleiro[0][i] == simbolo_da_vez and tabuleiro[1][i] == simbolo_da_vez and tabuleiro[2][
                        i] == simbolo_da_vez):
                vencedor_encontrado = True
        if (tabuleiro[0][0] == simbolo_da_vez and tabuleiro[1][1] == simbolo_da_vez and tabuleiro[2][
            2] == simbolo_da_vez) or \
                (tabuleiro[0][2] == simbolo_da_vez and tabuleiro[1][1] == simbolo_da_vez and tabuleiro[2][
                    0] == simbolo_da_vez):
            vencedor_encontrado = True
            #este trecho verifica todas as formas possíveis de vencer no jogo da velha:


        #3 Atualização do placar
        if vencedor_encontrado:
            desenha_tabuleiro(tabuleiro) #mostra o tabuleiro final
            print(f"fim de jogo!, {nome_da_vez}você venceu")
            placar[nome_da_vez] += 1 #atualizar o placar do vencedor
            if jogadas_feitas < melhor_partida["jogadas"]:
                melhor_partida["jogador"] = nome_da_vez
                melhor_partida["jogadas"] = jogadas_feitas
            jogo_acabou = True #marca que o jogo acabou
        elif jogadas_feitas == 9:
            desenha_tabuleiro(tabuleiro) #mostra o tabuleiro final
            print("O jogo terminou em empate.") #informa o empate
            placar["Empates"] += 1 #atualiza placar de empates
            jogo_acabou = True #informa que o jogo acabou
        else:
            # Troca o jogador da vez
            if simbolo_da_vez == 'X':
                simbolo_da_vez, nome_da_vez = 'O', nome_jogador2
            else:
                simbolo_da_vez, nome_da_vez = 'X', nome_jogador1

    #Ao final da partida, mostra o placar
    mostra_placar(placar, melhor_partida)

    #Pergunta se querem jogar novamente
    while True:
        jogar_novamente = input("Deseja jogar outra partida? (s/n): ").lower()
        if jogar_novamente in ['s', 'n']:
            break
        else:
            print("Resposta inválida.")

    if jogar_novamente == 'n':
        print("\nObrigado por jogar, Jogue mais vezes!")
        break

    #Alterna quem começa a próxima partida
    jogador_inicial = 'O' if jogador_inicial == 'X' else 'X'