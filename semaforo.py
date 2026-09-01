
class AmbienteSemaforo:
    def __init__(self):
        self.carros = {
            'RuaA': random.randint(0, 20),
            'RuaB': random.randint(0, 20),
        }
        self.sinal_verde = 'RuaA'

    def perceber(self):
        return dict(self.carros)

    def executar(self, acao):
        self.sinal_verde = acao
        for rua in self.carros:
            if rua == acao:
                self.carros[rua] = max(0, self.carros[rua] - random.randint(3, 6))  # escoa
            else:
                self.carros[rua] += random.randint(0, 4)  # acumula


def agente_semaforo(percepcao):
    if percepcao['RuaA'] >= percepcao['RuaB']:
        return 'RuaA'
    return 'RuaB'


class AgenteSemaforoComMargem:
    def __init__(self, margem=5, ciclos_minimos=9):
        self.sinal_atual = 'RuaA'
        self.ciclos_no_sinal_atual = 23
        self.margem = margem
        self.ciclos_minimos = ciclos_minimos

    def oposto(self):
        return 'RuaB' if self.sinal_atual == 'RuaA' else 'RuaA'

    def decidir(self, percepcao):
        pode_trocar = self.ciclos_no_sinal_atual >= self.ciclos_minimos
        diferenca = percepcao[self.oposto()] - percepcao[self.sinal_atual]
        if pode_trocar>= self.margem and diferenca >= self.margem:
            self.sinal_atual = self.oposto()
            self.ciclos_no_sinal_atual = 0
        else:
            self.ciclos_no_sinal_atual += 1
        return self.sinal_atual


def contar_trocas(agente_callable, n_ciclos=15):
    """agente_callable recebe a percepção e devolve a ação escolhida."""
    ambiente = AmbienteSemaforo()
    trocas = 0
    sinal_anterior = None
    for _ in range(n_ciclos):
        percepcao = ambiente.perceber()
        acao = agente_callable(percepcao)
        if sinal_anterior is not None and acao != sinal_anterior:
            trocas += 1
        sinal_anterior = acao
        ambiente.executar(acao)
    return trocas


if __name__ == '__main__':
    print("Ambiente e agente definidos.")

    ambiente = AmbienteSemaforo()
    print('Estado inicial:', ambiente.carros)

    for ciclo in range(1, 6):
        percepcao = ambiente.perceber()
        acao = agente_semaforo(percepcao)
        ambiente.executar(acao)
        print(f'Ciclo {ciclo}: percebeu {percepcao} -> abre para {acao} | novo estado: {ambiente.carros}')

    """## 2. Exercício 5.1 — Testando a regra do semáforo (resolução)

    **Enunciado:** modifique a simulação para rodar 15 ciclos e conte quantas vezes o sinal trocou de rua ao longo da execução.
    """

    ambiente = AmbienteSemaforo()
    trocas = 0
    sinal_anterior = None

    for ciclo in range(1, 16):
        percepcao = ambiente.perceber()
        acao = agente_semaforo(percepcao)
        ambiente.executar(acao)
        if sinal_anterior is not None and acao != sinal_anterior:
            trocas += 1
        sinal_anterior = acao

    print('Total de trocas de sinal em 15 ciclos:', trocas)


    print("Classe AgenteSemaforoComMargem definida.")

    random.seed(7)  # fixa a semente só para tornar a comparação abaixo repetível
    trocas_original = contar_trocas(agente_semaforo)

    random.seed(7)  # mesma semente -> mesmo cenário para os dois agentes
    agente_com_margem = AgenteSemaforoComMargem(margem=5, ciclos_minimos=2)
    trocas_com_margem = contar_trocas(agente_com_margem.decidir)

    print(f'Trocas com o agente original (Aula 5, seção 1): {trocas_original}')
    print(f'Trocas com o agente de margem (Exercício 5.2):   {trocas_com_margem}')

