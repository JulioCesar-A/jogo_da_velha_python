from utility import *

jogadores = [{
"nome" : "",
"marcador" : "X",
"pontos" : 0
}, {
"nome" : "",
"marcador" : "O",
"pontos" : 0
}]

while True:

    # Menu do (Jogo em Velha)
    menu_inicial()

    escolha = int(input("-> "))

    match escolha:
        case 1:
            print("Iniciando...")

            # Cadastro dos jogadores
            for indice, jogador in enumerate(jogadores):
                nome_jogador = input(f"Digite o nome do jogador {indice + 1}: ")
                jogadores[indice]["nome"] = nome_jogador


            # Loop das partidas
            while True:
                tabuleiro = [None] * 9
                cont_jogadas = 0
                print(f"Partida iniciada: {jogadores[0]["nome"]} x {jogadores[1]["nome"]}")
                print("Boa sorte")

                                
                # Lógica do jogo
                while None in tabuleiro:

                    mostrar_tabuleiro(tabuleiro)

                    for jogador in jogadores:

                        jogada_valida = False

                        while not jogada_valida:
                            posicao = int(input(
                                f"Jogador {jogador['nome']} escolha uma posição: "
                            ))

                            jogada_valida = realizar_jogada(
                                tabuleiro, posicao, jogador["marcador"]
                            )

                        cont_jogadas += 1

                        if cont_jogadas >= 5:
                            if verificar_vitoria(tabuleiro, jogadores):
                                mostrar_tabuleiro(tabuleiro)
                                break

                        if verificar_empate(tabuleiro):
                            mostrar_tabuleiro(tabuleiro)
                            break

                    else:
                        continue

                    break

                mensagem_resultado(jogadores)
                    
                opcao = ""

                while opcao not in ("1", "2"):
                    print("Deseja iniciar uma nova partida?")
                    print("1 - Sim")
                    print("2 - Não")

                    opcao = input("-> ")

                    if opcao not in ("1", "2"):
                        print("Opção inválida! Tente novamente.")

                match opcao:
                    case "1":
                        print("Revanche confirmada")
                        continue
                    case "2":
                        mensagem_saida(f"Finalizando jogo...\nAté mais!")
                        break
        case 2:
            mensagem_saida("Saindo do jogo, Aguarde.")
            break
        case _:
            print("Opção inválida, por favor escolha uma opção válida.")