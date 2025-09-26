from collections import deque

QUANTUM = 2

processos = [
    {"id": "P1", "tempo_restante": 10},
    {"id": "P2", "tempo_restante": 5},
    {"id": "P3", "tempo_restante": 8},
]

fila = deque(processos)

tempo_total = 0

print("Iniciando simulação do Round Robin...\n")

while fila:
    processo = fila.popleft()
    
    tempo_execucao = min(QUANTUM, processo["tempo_restante"])

    print(f"Tempo {tempo_total} - Executando {processo['id']} por {tempo_execucao} unidades de tempo.")
    tempo_total += tempo_execucao
    processo["tempo_restante"] -= tempo_execucao

    if processo["tempo_restante"] > 0:
        fila.append(processo)
    else:
        print(f"Tempo {tempo_total} - {processo['id']} finalizado.")

print(f"\nTodos os processos foram concluídos em {tempo_total} unidades de tempo.")
