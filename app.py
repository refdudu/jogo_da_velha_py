#-----------------------------------------------------------------------
# INTELIGÊNCIA ARTIFICIAL - APLICAÇÃO DO ALGORITMO MINIMAX
# Jogo da Velha (Tic-Tac-Toe)
#-----------------------------------------------------------------------

# Função para imprimir o tabuleiro no console
def imprimir_tabuleiro(tabuleiro):
    print("\n")
    for i in range(3):
        print(f" {tabuleiro[i][0]} | {tabuleiro[i][1]} | {tabuleiro[i][2]} ")
        if i < 2:
            print("---|---|---")
    print("\n")

# Função que verifica se há um vencedor (teste de término)
# Retorna 'O' se a IA venceu, 'X' se o Humano venceu, 'empate' ou None se o jogo continua
def verificar_vencedor(tabuleiro):
    # Verificar linhas e colunas
    for i in range(3):
        if tabuleiro[i][0] == tabuleiro[i][1] == tabuleiro[i][2] and tabuleiro[i][0] != ' ':
            return tabuleiro[i][0]
        if tabuleiro[0][i] == tabuleiro[1][i] == tabuleiro[2][i] and tabuleiro[0][i] != ' ':
            return tabuleiro[0][i]

    # Verificar diagonais
    if tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] and tabuleiro[0][0] != ' ':
        return tabuleiro[0][0]
    if tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0] and tabuleiro[0][2] != ' ':
        return tabuleiro[0][2]

    # Verificar empate (se não há mais espaços vazios)
    if all(all(celula != ' ' for celula in linha) for linha in tabuleiro):
        return 'empate'

    return None

# O coração do algoritmo: a função Minimax
# Implementação baseada no pseudocódigo da aula [cite: 997-1012]
def minimax(tabuleiro, profundidade, is_max):
    vencedor = verificar_vencedor(tabuleiro)

    # Casos base (nó terminal): alguém venceu ou deu empate
    if vencedor:
        if vencedor == 'O': # 'O' é a IA (MAX)
            return 1
        elif vencedor == 'X': # 'X' é o Humano (MIN)
            return -1
        else: # Empate
            return 0

    # Turno do Maximizador (IA)
    if is_max:
        melhor_score = -float('inf')
        for i in range(3):
            for j in range(3):
                if tabuleiro[i][j] == ' ':
                    tabuleiro[i][j] = 'O'
                    score = minimax(tabuleiro, profundidade + 1, False)
                    tabuleiro[i][j] = ' ' # Desfaz a jogada
                    melhor_score = max(score, melhor_score)
        return melhor_score
    # Turno do Minimizador (Humano)
    else:
        melhor_score = float('inf')
        for i in range(3):
            for j in range(3):
                if tabuleiro[i][j] == ' ':
                    tabuleiro[i][j] = 'X'
                    score = minimax(tabuleiro, profundidade + 1, True)
                    tabuleiro[i][j] = ' ' # Desfaz a jogada
                    melhor_score = min(score, melhor_score)
        return melhor_score

# Função para a IA encontrar a melhor jogada possível
def encontrar_melhor_jogada(tabuleiro):
    melhor_score = -float('inf')
    jogada = None
    for i in range(3):
        for j in range(3):
            if tabuleiro[i][j] == ' ':
                tabuleiro[i][j] = 'O'
                score = minimax(tabuleiro, 0, False)
                tabuleiro[i][j] = ' ' # Desfaz a jogada
                if score > melhor_score:
                    melhor_score = score
                    jogada = (i, j)
    return jogada

# Loop principal do jogo
def main():
    tabuleiro = [[' ' for _ in range(3)] for _ in range(3)]
    
    print("Bem-vindo ao Jogo da Velha!")
    print("Você é o 'X'. A IA é o 'O'.")
    
    while True:
        imprimir_tabuleiro(tabuleiro)
        
        # Turno do Humano
        while True:
            try:
                linha = int(input("Digite a linha (0, 1, 2): "))
                coluna = int(input("Digite a coluna (0, 1, 2): "))
                if 0 <= linha <= 2 and 0 <= coluna <= 2 and tabuleiro[linha][coluna] == ' ':
                    tabuleiro[linha][coluna] = 'X'
                    break
                else:
                    print("Posição inválida ou já ocupada. Tente novamente.")
            except ValueError:
                print("Entrada inválida. Digite um número.")

        imprimir_tabuleiro(tabuleiro)
        vencedor = verificar_vencedor(tabuleiro)
        if vencedor:
            if vencedor == 'empate':
                print("Deu empate!")
            else:
                print(f"O jogador '{vencedor}' venceu!")
            break
            
        # Turno da IA
        print("IA está pensando...")
        linha, coluna = encontrar_melhor_jogada(tabuleiro)
        tabuleiro[linha][coluna] = 'O'
        
        vencedor = verificar_vencedor(tabuleiro)
        if vencedor:
            imprimir_tabuleiro(tabuleiro)
            if vencedor == 'empate':
                print("Deu empate!")
            else:
                print(f"O jogador '{vencedor}' venceu!")
            break

if __name__ == "__main__":
    main()