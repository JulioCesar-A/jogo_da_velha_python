combinacoes =  [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (6,4,2)]

def verificar_vitoria(tabuleiro : list, jogadores : list[dict]):
  
  for a, b, c in combinacoes:
    if tabuleiro[a] == tabuleiro[b] == tabuleiro[c] and tabuleiro[a] is not None:
      for i, jogador in enumerate(jogadores):
        if jogador['marcador'] == tabuleiro[a]:
          print(f"Jogador {i + 1} - {jogador['nome']}")
          return True
        
  return False

def verificar_empate(tabuleiro : list):
  if tabuleiro.count(None) == 0:
    print("Empate! Ninguém venceu")
    return True
  
  return False
