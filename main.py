# Menu do (Jogo em Velha) usuario:
while True:

    jogadores = [{
    "nome" : "",
    "marcador" : "X",
    "pontos" : 0
    }, {
    "nome" : "",
    "marcador" : "O",
    "pontos" : 0
    }]

    print("1 - Iniciar Jogo")
    print("2 - Sair do jogo")

    escolha = int(input("-> "))

    match escolha:
        case 1:
            print("Iniciando...")
            for indice, jogador in enumerate(jogadores):
                nome_jogador = input(f"Digite o nome do jogador {indice + 1}: ")
                jogadores[indice]["nome"] = nome_jogador

            print(f"Partida iniciada: {jogadores[0]["nome"]} x {jogadores[1]["nome"]}")
            print("Boa sorte")

            #Lógica do jogo


            #Placar de fim de jogo


            print("Deseja iniciar uma nova partida?")
            print("1 - Sim")
            print("2 - Não")

            opcao = int(input("-> "))

            match opcao:
                case 1:
                    print("Revanche confirmada")

                case 2:
                    print(f"Finalizando jogo...\nAté mais!")
                    break
                case _:
                    print("Opção inválida!, Tente novamente")

        case 2:
            print("Saindo do jogo, Aguarde.")
            break
        case _:
            print("Opção inválida, por favor escolha uma opção válida.")