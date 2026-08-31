Here is the updated, complete **`README.md`** incorporating the terminal output results and a detailed explanation for each metric line, entirely in English while preserving your original code/output identifiers:

---

# ✈️ Airport Check-in Discrete-Event Simulation (SimPy)

This repository contains a **Discrete-Event Simulation (DES)** model implemented in Python using the **SimPy** library. It is designed to model, analyze, and evaluate the operational capacity of an airport check-in area consisting of **5 counters** served by a single FIFO queue ($M/G/5$ queuing system).

---

## 📐 Simulation Flowchart (Arena-style Representation)

The simulation architecture follows the standard stochastic building-block logic found in tools like Rockwell Arena and Simio:

```text
  +--------------------+         +--------------------+         +-----------------------+         +--------------------+
  |    CREATE BLOCK    |         |    QUEUE BLOCK     |         |     PROCESS BLOCK     |         |    DISPOSE BLOCK   |
  | (Passenger Gen)    | ------> | (Single FIFO Queue)| ------> | (5 Check-in Counters) | ------> | (System Departure  |
  |  Exp(λ = 2 pax/min)|         | Seize Resource(5)  |         | Delay: Tria(1, 2, 5)  |         |   & Log Collector) |
  +--------------------+         +--------------------+         +-----------------------+         +--------------------+
                                                                   ▲   ▲   ▲   ▲   ▲
                                                                   │   │   │   │   │
                                                            [ Counter 1 to 5 (Resource) ]

```

### Module Breakdown:

1. **Create (Entities / Passengers):** Continuous arrival of passenger entities into the terminal following a Poisson arrival process.
2. **Queue (Single Queue):** Buffering of entities in a FIFO (*First In, First Out*) discipline until at least one of the 5 counters becomes available.
3. **Process (Service / Seize-Delay-Release):** Seizing an idle counter resource, applying a stochastic service time duration, and releasing the resource upon completion.
4. **Dispose (Sink & Metrics Logging):** Timestamp recording and event logging for downstream operational performance analysis.

---

## ⚙️ Model Parameters

| Parameter | Value | Description |
| --- | --- | --- |
| `NUM_COUNTERS` | `5` | Number of parallel check-in counters open simultaneously. |
| `TAXA_CHEGADA` ($\lambda$) | `2.0 pax/min` | Mean passenger arrival rate (Exponential distribution, mean inter-arrival time = 0.5 min). |
| `SERVICE_MIN`, `SERVICE_MODE`, `SERVICE_MAX` | `1.0`, `2.0`, `5.0` min | Check-in service time distribution (`random.triangular(1.0, 5.0, 2.0)`). |
| `SIM_TIME` | `180 min` | Total simulation run duration (representing a 3-hour operational peak window). |
| `RANDOM_SEED` | `42` | Pseudo-random number generator seed for reproducibility. |

---

## 📊 Output Data Specification (`output.csv`)

For every passenger processed through the system, the model outputs discrete event timestamps and calculated performance metrics (measured in minutes):

* **`passageiro`**: Unique entity identifier (e.g., `PAX_001`).
* **`chegada`**: Simulation clock timestamp when the passenger arrives at the terminal.
* **`inicio_atendimento`**: Simulation clock timestamp when the passenger seizes an available counter and starts service.
* **`saida`**: Simulation clock timestamp when service ends and the passenger departs the check-in area.
* **`espera_fila`**: Total time spent waiting in the queue prior to service (`inicio_atendimento - chegada`).
* **`duracao_atendimento`**: Net service duration at the check-in desk (`saida - inicio_atendimento`).
* **`tempo_total_sistema`**: Total dwell time of the passenger in the check-in subsystem (`saida - chegada`).

### Sample Output (First 10 Records)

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

## 📈 Terminal Execution & Performance Report

Upon running `main.py`, the simulation consolidates the discrete records and outputs the following operational report:

```text
==================================================
   RELATÓRIO DE PERFORMANCE DO CHECK-IN (5 BALCÕES)
==================================================
Período simulado           : 180 minutos
Passageiros atendidos      : 322
Taxa média de ocupação     : 94.69%
--------------------------------------------------
Tempo de Espera na Fila (min):
  - Média                  : 4.65 min
  - Mediana (P50)          : 1.99 min
  - Percentil 95 (P95)     : 14.55 min
  - Máximo                 : 16.05 min
--------------------------------------------------
Tempo Total no Sistema (Fila + Atendimento):
  - Média                  : 7.29 min
  - Percentil 95 (P95)     : 17.08 min
==================================================

```

### Line-by-Line Metrics Explanation:

* **`Período simulado (180 minutos)`**: Total operational window evaluated (3 hours of continuous airport peak traffic).
* **`Passageiros atendidos (322)`**: Total throughput of completed check-in transactions within the simulation horizon.
* **`Taxa média de ocupação (94.69%)`**: Percentage of total counter capacity utilized ($\frac{\text{Total Service Time}}{\text{Simulation Time} \times \text{NUM\_COUNTERS}}$). A utilization above 90% indicates a system operating close to saturation.
* **`Tempo de Espera na Fila - Média (4.65 min)`**: Arithmetic mean of the waiting time experienced by all passengers before reaching an agent.
* **`Tempo de Espera na Fila - Mediana (P50) (1.99 min)`**: 50th percentile of queue time; half of all passengers waited less than 1.99 minutes, showing that skewed peak queues pull the average upward.
* **`Tempo de Espera na Fila - Percentil 95 (P95) (14.55 min)`**: Level of Service (LoS / SLA) metric indicating that 95% of passengers waited 14.55 minutes or less.
* **`Tempo de Espera na Fila - Máximo (16.05 min)`**: Worst-case queue waiting time observed during the highest arrival wave.
* **`Tempo Total no Sistema - Média (7.29 min)`**: Average end-to-end dwell time spent by a passenger in the subsystem (`espera_fila` + `duracao_atendimento`).
* **`Tempo Total no Sistema - Percentil 95 (P95) (17.08 min)`**: 95% of passengers completed the entire check-in process within 17.08 minutes.

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SEU_USUARIO/sim_airp_prj.git
cd sim_airp_prj

```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate

```

### 3. Install required packages

```bash
pip install simpy pandas numpy

```

### 4. Run the simulation

```bash
python main.py

```
