# Inteligência Artificial: Fundamentos e História

Repositório de estudos e materiais da disciplina de Inteligência Artificial, com foco em seus fundamentos teóricos e na evolução histórica da área.

## 📖 Sobre o Repositório

Este repositório reúne anotações, resumos, exercícios, slides, artigos e demais materiais produzidos e utilizados ao longo da disciplina de IA no curso. O objetivo é centralizar o conteúdo estudado, servindo como referência para revisão e consulta.

## 🎯 Objetivos

- Compreender os conceitos fundamentais da Inteligência Artificial
- Conhecer a trajetória histórica da área, desde suas origens até os dias atuais
- Explorar os principais paradigmas, abordagens e escolas de pensamento em IA
- Relacionar marcos históricos com os avanços tecnológicos que eles impulsionaram

## 🗂️ Arquivos da Unidade 1 — Tipos de agente

Código Python (convertido dos notebooks das aulas) que implementa e compara os quatro cenários de agente da unidade. Cada arquivo de agente pode ser executado sozinho (roda a demonstração da respectiva aula) ou importado sem efeitos colaterais — a demonstração de cada um fica protegida por `if __name__ == '__main__':`.

| Arquivo | Aula / origem | Tipo de agente | O que mostra |
|---|---|---|---|
| `semaforo.py` | Aula 5 | Reativo (simples e baseado em modelo) | Simulador de semáforo: `agente_semaforo` decide só pela fila atual; `AgenteSemaforoComMargem` guarda estado interno (ciclos no sinal atual) para evitar trocas por ruído de curto prazo. |
| `navegacao.py` | Aula 6 | Baseado em objetivos | Navegação em uma grade 5×5 até um objetivo `(gx, gy)`; inclui também `agente_com_obstaculos`, que desvia de uma parede parcial em vez de travar. |
| `utilidade.py` | Aula 7 | Baseado em utilidade | Escolha de rota entre alternativas, comparando tempo, pedágio e (na v2) segurança através de uma função de utilidade escalar. |
| `vaga.py` | Cenário extra | Baseado em utilidade | Escolha de vaga de estacionamento comparando distância até a entrada, preço e se é coberta. |
| `principal_unidade1.py` | Aula 8 — Desafio da unidade | Meta-agente (une os quatro acima) | Importa os quatro módulos e expõe `meta_agente(cenario, percepcao, **pesos)`, que direciona a percepção para o sub-agente correto de cada cenário (`transito`, `navegacao`, `escolha_rota`, `estacionamento`). Roda os quatro em sequência, já com o desafio de obstáculos (Aula 6) integrado ao cenário de navegação. |

## ▶️ Como rodar a demonstração completa

Requer apenas Python 3 (sem dependências externas). Na raiz do repositório:

```bash
python3 principal_unidade1.py
```

Isso roda os quatro cenários em sequência, cada um passando pela `meta_agente()`, e imprime o resultado de cada um no terminal — incluindo três configurações de peso diferentes para o cenário de estacionamento, com uma frase explicando por que a vaga escolhida muda em cada uma.

Para rodar a demonstração de um arquivo isoladamente:

```bash
python3 semaforo.py     # Aula 5 — semáforo reativo
python3 navegacao.py    # Aula 6 — navegação em grade (com e sem obstáculos)
python3 utilidade.py    # Aula 7 — escolha de rota por utilidade
python3 vaga.py         # Cenário extra — escolha de vaga de estacionamento
```

