
class AmbienteMapa:
    def __init__(self, tamanho=5, posicao_inicial=(0, 0)):
        self.tamanho = tamanho
        self.posicao = posicao_inicial
        self.objetivo = (tamanho - 1, tamanho - 1)

    def perceber(self):
        return self.posicao, self.objetivo

    def executar(self, acao):
        x, y = self.posicao
        if acao == 'Direita' and x < self.tamanho - 1:
            x += 1
        elif acao == 'Esquerda' and x > 0:
            x -= 1
        elif acao == 'Baixo' and y < self.tamanho - 1:
            y += 1
        elif acao == 'Cima' and y > 0:
            y -= 1
        self.posicao = (x, y)


def agente_baseado_objetivo(percepcao):
    (x, y), (gx, gy) = percepcao
    if x < gx:
        return 'Direita'
    if x > gx:
        return 'Esquerda'
    if y < gy:
        return 'Baixo'
    if y > gy:
        return 'Cima'
    return 'Parar'


def rodar_ate_objetivo(posicao_inicial, tamanho=5, max_passos=20, verboso=True):
    ambiente = AmbienteMapa(tamanho=tamanho, posicao_inicial=posicao_inicial)
    if verboso:
        print(f'--- Início em {posicao_inicial} ---')
    for passo in range(1, max_passos + 1):
        percepcao = ambiente.perceber()
        acao = agente_baseado_objetivo(percepcao)
        if acao == 'Parar':
            if verboso:
                print(f'  chegou ao objetivo em {ambiente.posicao} após {passo - 1} passos')
            return passo - 1
        ambiente.executar(acao)
    if verboso:
        print('  não chegou dentro do limite de passos (inesperado em grade vazia)')
    return None


def posicao_livre(pos, obstaculos, tamanho):
    x, y = pos
    if x < 0 or x >= tamanho or y < 0 or y >= tamanho:
        return False
    return pos not in obstaculos


def agente_com_obstaculos(percepcao, obstaculos, tamanho):
    (x, y), (gx, gy) = percepcao
    if x < gx and posicao_livre((x + 1, y), obstaculos, tamanho):
        return 'Direita'
    if x > gx and posicao_livre((x - 1, y), obstaculos, tamanho):
        return 'Esquerda'
    if y < gy and posicao_livre((x, y + 1), obstaculos, tamanho):
        return 'Baixo'
    if y > gy and posicao_livre((x, y - 1), obstaculos, tamanho):
        return 'Cima'
    return 'Parar'


def mover(pos, acao):
  if acao == 'Direita':
    x, y = pos
    x += 1
    return (x, y)
  if acao == 'Esquerda':
    x, y = pos
    x -= 1
    return (x, y)
  if acao == 'Baixo':
    x, y = pos
    y += 1
    return (x, y)
  if acao == 'Cima':
    x, y = pos
    y -= 1
  return (x, y)


if __name__ == '__main__':
    print("Ambiente e agente definidos.")

    """### Rodando a simulação"""

    ambiente = AmbienteMapa()
    print('Início:', ambiente.posicao, '-> Objetivo:', ambiente.objetivo)

    for passo in range(1, 12):
        percepcao = ambiente.perceber()
        acao = agente_baseado_objetivo(percepcao)
        if acao == 'Parar':
            print(f'Passo {passo}: chegou ao objetivo em {ambiente.posicao}')
            break
        ambiente.executar(acao)
        print(f'Passo {passo}: ação {acao} -> nova posição {ambiente.posicao}')


    pontos_de_partida = [(0, 0), (3, 1), (4, 2), (4,4)]  # (4,2): x já igual ao objetivo, y além
    for p in pontos_de_partida:
        rodar_ate_objetivo(p)


    print("Funções definidas.")

    tamanho = 5
    obstaculos = [(2, 0), (2, 1), (2, 2)]
    posicao = (0, 0)
    objetivo = (4, 4)

    print('Obstáculos:', obstaculos)
    print(f'Início: {posicao} -> Objetivo: {objetivo}\n')

    for passo in range(1, 15):
        acao = agente_com_obstaculos((posicao, objetivo), obstaculos, tamanho)
        if acao == 'Parar':
            print(f'{passo}. preso em {posicao} (nenhum eixo preferido livre)')
            break
        nova_posicao = mover(posicao, acao)
        print(f'{passo}. {acao} -> {nova_posicao}')
        posicao = nova_posicao
        if posicao == objetivo:
            print('chegou ao objetivo!')
            break

