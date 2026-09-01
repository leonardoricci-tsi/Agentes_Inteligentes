from semaforo import AmbienteSemaforo, agente_semaforo
from navegacao import (
    AmbienteMapa,
    agente_baseado_objetivo,
    agente_com_obstaculos,
    mover,
)
from utilidade import rotas, agente_baseado_utilidade, utilidade
from vaga import vagas, agente_baseado_utilidade_vaga


def meta_agente(cenario, percepcao=None, **kwargs):
    """Direciona a percepção para o sub-agente correto de cada cenário."""
    if cenario == 'transito':
        # Tipo de agente: reativo simples — decide só pela percepção do
        # ciclo atual (tamanho das duas filas), sem estado interno nem
        # objetivo declarado.
        return agente_semaforo(percepcao)

    elif cenario == 'navegacao':
        # Tipo de agente: baseado em objetivos — a ação é escolhida para
        # reduzir a distância até um objetivo explícito guardado na
        # percepção `(posicao, objetivo)`.
        #
        # Desafio integrado (Aula 6, Exercício 6.2): se `obstaculos` for
        # passado, o meta-agente troca o agente "ingênuo" pelo
        # `agente_com_obstaculos`, que desvia de uma parede parcial em vez
        # de travar.
        obstaculos = kwargs.get('obstaculos')
        if obstaculos is not None:
            tamanho = kwargs.get('tamanho', 5)
            return agente_com_obstaculos(percepcao, obstaculos, tamanho)
        return agente_baseado_objetivo(percepcao)

    elif cenario == 'escolha_rota':
        # Tipo de agente: baseado em utilidade — existe mais de uma rota
        # válida até o destino, então a escolha combina tempo e pedágio
        # numa função de utilidade escalar (`agente_baseado_utilidade`)
        # em vez de só testar se chegou a um objetivo.
        return agente_baseado_utilidade(rotas, **kwargs)['nome']

    elif cenario == 'estacionamento':
        # Tipo de agente: baseado em utilidade — mesma lógica da escolha de
        # rota, agora comparando vagas por distância, preço e cobertura.
        return agente_baseado_utilidade_vaga(vagas, **kwargs)['nome']

    else:
        raise ValueError('Cenário desconhecido')


def cenario_transito():
    print("=== Cenário: transito (agente reativo) ===")
    ambiente = AmbienteSemaforo()
    print('Estado inicial:', ambiente.carros)
    for ciclo in range(1, 6):
        percepcao = ambiente.perceber()
        acao = meta_agente('transito', percepcao)
        ambiente.executar(acao)
        print(f'Ciclo {ciclo}: percebeu {percepcao} -> abre para {acao} | novo estado: {ambiente.carros}')
    print()


def cenario_navegacao():
    print("=== Cenário: navegacao (agente baseado em objetivos) ===")
    ambiente = AmbienteMapa()
    print('Início:', ambiente.posicao, '-> Objetivo:', ambiente.objetivo)
    for passo in range(1, 12):
        percepcao = ambiente.perceber()
        acao = meta_agente('navegacao', percepcao)
        if acao == 'Parar':
            print(f'Passo {passo}: chegou ao objetivo em {ambiente.posicao}')
            break
        ambiente.executar(acao)
        print(f'Passo {passo}: ação {acao} -> nova posição {ambiente.posicao}')

    # Mesmo cenário, agora com o desafio de obstáculos (Aula 6, Ex. 6.2)
    # integrado ao meta_agente() via os kwargs `obstaculos`/`tamanho`.
    print("\n-- Desafio integrado: navegação com obstáculos --")
    tamanho = 5
    obstaculos = [(2, 0), (2, 1), (2, 2)]
    posicao = (0, 0)
    objetivo = (4, 4)
    print('Obstáculos:', obstaculos)
    print(f'Início: {posicao} -> Objetivo: {objetivo}')
    for passo in range(1, 15):
        acao = meta_agente('navegacao', (posicao, objetivo), obstaculos=obstaculos, tamanho=tamanho)
        if acao == 'Parar':
            print(f'{passo}. preso em {posicao} (nenhum eixo preferido livre)')
            break
        posicao = mover(posicao, acao)
        print(f'{passo}. {acao} -> {posicao}')
        if posicao == objetivo:
            print('chegou ao objetivo!')
            break
    print()


def cenario_escolha_rota():
    print("=== Cenário: escolha_rota (agente baseado em utilidade) ===")
    for r in rotas:
        print(r['nome'], '-> utilidade:', round(utilidade(r), 1))
    escolhida = meta_agente('escolha_rota')
    print('Rota escolhida:', escolhida)
    print()


def cenario_estacionamento():
    print("=== Cenário: estacionamento (agente baseado em utilidade) ===")
    for v in vagas:
        print(f"{v['nome']} -> distância={v['distancia_m']}m, preço=R${v['preco']}, coberta={v['coberta']}")

    configuracoes = [
        (
            "Padrão (sem valorizar cobertura)",
            {'peso_distancia': 1.0, 'peso_preco': 1.0, 'bonus_coberta': 0.0},
            "vence a vaga mais barata e mais perto da entrada, porque nada compensa a distância/preço maiores das outras duas",
        ),
        (
            "Cobertura vale a pena",
            {'peso_distancia': 1.0, 'peso_preco': 1.0, 'bonus_coberta': 20.0},
            "a vaga coberta perto da entrada passa a vencer, porque o bônus de cobertura compensa seu preço mais alto",
        ),
        (
            "Cobertura muito valorizada, distância irrelevante",
            {'peso_distancia': 0.0, 'peso_preco': 1.0, 'bonus_coberta': 50.0},
            "a vaga coberta longe da entrada vence, porque sem penalidade de distância ela é a coberta mais barata",
        ),
    ]

    for titulo, pesos, explicacao in configuracoes:
        escolhida = meta_agente('estacionamento', **pesos)
        print(f'--- {titulo} ---')
        print(f'   pesos: {pesos}')
        print(f'   >> vencedora: {escolhida}')
        print(f'   >> por quê: {explicacao}\n')


def main():
    cenario_transito()
    cenario_navegacao()
    cenario_escolha_rota()
    cenario_estacionamento()


if __name__ == "__main__":
    main()
