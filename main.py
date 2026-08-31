import simpy
import random
import numpy as np
import pandas as pd

# ==========================================
# PARÂMETROS DA SIMULAÇÃO
# ==========================================
RANDOM_SEED = 42
NUM_COUNTERS = 5          # Número de balcões abertos
TAXA_CHEGADA = 2.0        # Média de 2 passageiros por minuto (intervalo médio = 0.5 min)
SIM_TIME = 180            # Duração da simulação em minutos (ex: janela de 3 horas de pico)

# Tempo de serviço no check-in (em minutos): min=1.0, moda=2.0, max=5.0
SERVICE_MIN = 1.0
SERVICE_MODE = 2.0
SERVICE_MAX = 5.0

# Armazenamento de dados para análise posterior
logs_passageiros = []


def tempo_servico():
    """Gera o tempo de atendimento do passageiro seguindo uma distribuição triangular."""
    return random.triangular(SERVICE_MIN, SERVICE_MAX, SERVICE_MODE)


def passageiro(env, nome, counters):
    """Processo que representa o ciclo de vida do passageiro no check-in."""
    t_chegada = env.now

    # Passageiro entra na fila e aguarda um balcão livre
    with counters.request() as req:
        yield req

        t_inicio_atendimento = env.now
        t_espera = t_inicio_atendimento - t_chegada

        # Duração do atendimento
        duracao = tempo_servico()
        yield env.timeout(duracao)

        t_saida = env.now
        t_sistema = t_saida - t_chegada

        # Gravação das métricas do passageiro
        logs_passageiros.append({
            'passageiro': nome,
            'chegada': t_chegada,
            'inicio_atendimento': t_inicio_atendimento,
            'saida': t_saida,
            'espera_fila': t_espera,
            'duracao_atendimento': duracao,
            'tempo_total_sistema': t_sistema
        })


def gerador_passageiros(env, counters):
    """Gera passageiros continuamente durante o período da simulação."""
    id_pax = 0
    while True:
        # Intervalo entre chegadas seguindo distribuição exponencial
        intervalo = random.expovariate(TAXA_CHEGADA)
        yield env.timeout(intervalo)

        id_pax += 1
        env.process(passageiro(env, f"PAX_{id_pax:03d}", counters))


# ==========================================
# EXECUÇÃO DO EXPERIMENTO
# ==========================================
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

env = simpy.Environment()
counters = simpy.Resource(env, capacity=NUM_COUNTERS)

# Inicia o processo gerador
env.process(gerador_passageiros(env, counters))

# Executa até o fim da janela estipulada
env.run(until=SIM_TIME)

# ==========================================
# ANÁLISE ESTATÍSTICA E RELATÓRIO
# ==========================================
df = pd.DataFrame(logs_passageiros)

total_atendidos = len(df)
tempo_total_servico_acumulado = df['duracao_atendimento'].sum()
# Ocupação = (tempo total gasto pelos balcões atendendo) / (tempo_total_simulacao * num_balcoes)
taxa_ocupacao = (tempo_total_servico_acumulado / (SIM_TIME * NUM_COUNTERS)) * 100

print(f"==================================================")
print(f"   RELATÓRIO DE PERFORMANCE DO CHECK-IN ({NUM_COUNTERS} BALCÕES)")
print(f"==================================================")
print(f"Período simulado           : {SIM_TIME} minutos")
print(f"Passageiros atendidos      : {total_atendidos}")
print(f"Taxa média de ocupação     : {taxa_ocupacao:.2f}%")
print(f"--------------------------------------------------")
print(f"Tempo de Espera na Fila (min):")
print(f"  - Média                  : {df['espera_fila'].mean():.2f} min")
print(f"  - Mediana (P50)          : {df['espera_fila'].median():.2f} min")
print(f"  - Percentil 95 (P95)     : {df['espera_fila'].quantile(0.95):.2f} min")
print(f"  - Máximo                 : {df['espera_fila'].max():.2f} min")
print(f"--------------------------------------------------")
print(f"Tempo Total no Sistema (Fila + Atendimento):")
print(f"  - Média                  : {df['tempo_total_sistema'].mean():.2f} min")
print(f"  - Percentil 95 (P95)     : {df['tempo_total_sistema'].quantile(0.95):.2f} min")
print(f"==================================================")
