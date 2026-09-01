def utilidade(rota, peso_tempo=1.0, peso_pedagio=2.0):
    custo = peso_tempo * rota['tempo_min'] + peso_pedagio * rota['pedagio']
    return -custo


def agente_baseado_utilidade(rotas, **pesos):
    return max(rotas, key=lambda r: utilidade(r, **pesos))


def utilidade_v2(rota, peso_tempo=1.0, peso_pedagio=2.0, peso_seguranca=2.0):
    custo = peso_tempo * rota['tempo_min'] + peso_pedagio * rota['pedagio']
    beneficio_seguranca = peso_seguranca * rota['nivel_seguranca']
    return beneficio_seguranca - custo


def agente_utilidade_v2(rotas, **pesos):
    return max(rotas, key=lambda r: utilidade_v2(r, **pesos))


rotas = [
    {'nome': 'Avenida Central', 'tempo_min': 28, 'pedagio': 0},
    {'nome': 'Marginal', 'tempo_min': 22, 'pedagio': 4.5},
    {'nome': 'Bairro Industrial', 'tempo_min': 35, 'pedagio': 0},
]


if __name__ == '__main__':
    escolhida = agente_baseado_utilidade(rotas)
    for r in rotas:
        print(r['nome'], '-> utilidade:', round(utilidade(r), 1))
    print('\nRota escolhida:', escolhida['nome'])

    

    configuracoes = [
        {'peso_tempo': 1, 'peso_pedagio': 56},
        {'peso_tempo': 5, 'peso_pedagio': 6},
        {'peso_tempo': 0.8, 'peso_pedagio': 0.9},
    ]

    for pesos in configuracoes:
        valores = {r['nome']: round(utilidade(r, **pesos), 2) for r in rotas}
        vencedora = agente_baseado_utilidade(rotas, **pesos)['nome']
        print(f"pesos={pesos}")
        for nome, v in valores.items():
            print(f'   {nome}: {v}')
        print(f'   >> vencedora: {vencedora}\n')


    ## 3. Exercício 7.2 — Adicionando o critério de segurança (resolução)

    rotas_v2 = [
        {'nome': 'Avenida Central',   'tempo_min': 28, 'pedagio': 0,   'nivel_seguranca': 4},
        {'nome': 'Marginal',          'tempo_min': 22, 'pedagio': 4.5, 'nivel_seguranca': 3},
        {'nome': 'Bairro Industrial', 'tempo_min': 35, 'pedagio': 0,   'nivel_seguranca': 5},
    ]

    cenarios = [
        ("Padrão (sem valorizar segurança)",           {'peso_tempo': 1,   'peso_pedagio': 2, 'peso_seguranca': 0}),
        ("Segurança em alta (Industrial deve vencer)", {'peso_tempo': 0.3, 'peso_pedagio': 1, 'peso_seguranca': 6}),
        ("Sem pedágio pesando (Marginal deve vencer)", {'peso_tempo': 1,   'peso_pedagio': 0, 'peso_seguranca': 0}),
    ]

    for titulo, pesos in cenarios:
        valores = {r['nome']: round(utilidade_v2(r, **pesos), 2) for r in rotas_v2}
        vencedora = agente_utilidade_v2(rotas_v2, **pesos)['nome']
        print(f'--- {titulo} ---')
        print(f'   pesos: {pesos}')
        for nome, v in valores.items():
            print(f'   {nome}: {v}')
        print(f'   >> vencedora: {vencedora}\n')
