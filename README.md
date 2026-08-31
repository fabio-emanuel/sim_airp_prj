# ✈️ Airport Check-in Discrete-Event Simulation (SimPy)

Este repositório contém um modelo de **Simulação de Eventos Discretos (DES)** desenvolvido em Python com a biblioteca **SimPy**, projetado para analisar e dimensionar a capacidade de uma área de check-in aeroportuária composta por **5 balcões de atendimento (*counters*)** compartilhados por uma fila única.

---

## 📐 Esquema do Modelo (Visual Arena Flowchart)

O fluxo da simulação segue a lógica clássica de blocos de modelagem estocástica (padrão Rockwell Arena / Simio), operando como uma fila de múltiplos servidores $M/G/k$ ($M/G/5$):

```text
  +------------------+         +--------------------+         +---------------------+         +------------------+
  |   CREATE BLOCK   |         |    QUEUE BLOCK     |         |    PROCESS BLOCK    |         |   DISPOSE BLOCK  |
  | (Gerador de Pax) | ------> | (Fila Única FIFO)  | ------> | (5 Balcões Check-in)| ------> | (Saída do Sistema|
  |  Exp(λ = 2 pax)  |         | Seize Resource(5)  |         | Delay: Tria(1, 2, 5)|         |   & Gravação Log)|
  +------------------+         +--------------------+         +---------------------+         +------------------+
                                                                 ▲   ▲   ▲   ▲   ▲
                                                                 │   │   │   │   │
                                                            [ Balcão 1 a 5 (Recurso) ]

```

### Detalhamento dos Módulos do Sistema:

1. **Create (Entidades / Passageiros):** Geração contínua de passageiros no terminal segundo um processo estocástico de Poisson.
2. **Queue (Fila Única):** Retenção das entidades até que pelo menos 1 dos 5 recursos fique disponível (*First In, First Out*).
3. **Process (Atendimento / Seize-Delay-Release):** Alocação da entidade ao balcão livre, aplicação do tempo de serviço estocástico e liberação do recurso.
4. **Dispose (Saída & Métricas):** Registro pontual dos timestamps e métricas de desempenho para posterior análise estatística.

---

## ⚙️ Parâmetros Operacionais da Simulação

| Parâmetro | Valor | Descrição |
| --- | --- | --- |
| `NUM_COUNTERS` | `5` | Número de balcões físicos em operação simultânea. |
| `TAXA_CHEGADA` ($\lambda$) | `2.0 pax/min` | Taxa média de chegada de passageiros (Distribuição Exponencial). |
| `TEMPO_SERVICO` | `Triangular(1.0, 2.0, 5.0)` | Duração do atendimento em minutos ($mínimo=1.0$, $moda=2.0$, $máximo=5.0$). |
| `SIM_TIME` | `180 min` | Janela temporal da simulação (equivalente a 3 horas de pico). |
| `RANDOM_SEED` | `42` | Semente pseudoaleatória para reprodutibilidade dos resultados. |

---

## 📊 Estrutura dos Dados de Saída (`output.csv`)

A cada passageiro processado, o modelo registra todos os marcos temporais e métricas de eficiência operacional calculadas em minutos:

* **`passageiro`**: Identificador único da entidade gerada (ex: `PAX_001`).
* **`chegada`**: Timestamp (tempo do relógio da simulação) em que o passageiro chegou ao terminal.
* **`inicio_atendimento`**: Timestamp em que o passageiro foi alocado a um balcão vago.
* **`saida`**: Timestamp em que o atendimento foi concluído e o balcão liberado.
* **`espera_fila`**: Tempo decorrido em fila até o início do atendimento (`inicio_atendimento - chegada`).
* **`duracao_atendimento`**: Tempo gasto estritamente no balcão de check-in (`saida - inicio_atendimento`).
* **`tempo_total_sistema`**: Tempo total de permanência do passageiro no subsistema de check-in (`saida - chegada`).

### Amostra do Arquivo de Log (Primeiros 10 Registros)

| id | passageiro | chegada (min) | inicio_atendimento (min) | saida (min) | espera_fila (min) | duracao_atendimento (min) | tempo_total_sistema (min) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | PAX_001 | 0.5100 | 0.5100 | 2.5605 | 0.0000 | 2.0505 | 2.0505 |
| 1 | PAX_005 | 1.2591 | 1.2591 | 3.1942 | 0.0000 | 1.9352 | 1.9352 |
| 2 | PAX_004 | 1.2136 | 1.2136 | 3.5798 | 0.0000 | 2.3662 | 2.3662 |
| 3 | PAX_002 | 0.5227 | 0.5227 | 3.7444 | 0.0000 | 3.2217 | 3.2217 |
| 4 | PAX_007 | 1.6261 | 3.1942 | 4.3555 | 1.5681 | 1.1612 | 2.7293 |
| 5 | PAX_006 | 1.2742 | 2.5605 | 4.4995 | 1.2863 | 1.9390 | 3.2254 |
| 6 | PAX_003 | 0.6490 | 0.6490 | 4.5115 | 0.0000 | 3.8625 | 3.8625 |
| 7 | PAX_011 | 2.6688 | 4.4995 | 6.1086 | 1.8307 | 1.6091 | 3.4398 |
| 8 | PAX_012 | 3.1137 | 4.5115 | 6.1335 | 1.3978 | 1.6220 | 3.0198 |
| 9 | PAX_010 | 2.2752 | 4.3555 | 6.5340 | 2.0803 | 2.1785 | 4.2588 |

---

## 🚀 Como Executar Localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU_USUARIO/sim_airp_prj.git
cd sim_airp_prj

```

### 2. Criar e ativar o ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate

```

### 3. Instalar dependências

```bash
pip install simpy pandas numpy

```

### 4. Executar a simulação

```bash
python main.py

```
