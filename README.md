Documento Descritivo – Simulação Round Robin

Projeto: Simulação de Escalonamento de Processos com Round Robin  
Linguagem: Python

1. Descrição do Funcionamento do Programa

O programa tem como objetivo simular o funcionamento do algoritmo de escalonamento Round Robin, utilizando um quantum fixo de 2 unidades de tempo.

Os processos são inseridos no código como uma lista de dicionários, onde cada dicionário contém:
- Um identificador (`id`) do processo, como "P1", "P2", "P3".
- O tempo total de execução necessário (`tempo_restante`) para o processo ser finalizado.

Cenário de simulação: 
○ Processo 1: tempo total necessário = 10 unidades de tempo. 
○ Processo 2: tempo total necessário = 5 unidades de tempo. 
○ Processo 3: tempo total necessário = 8 unidades de tempo.

Execução

Todos os processos são colocados em uma fila circular (FIFO) usando a estrutura deque.

A cada ciclo de execução:

O processo que está no início da fila é retirado para execução.

Ele é executado por no máximo 2 unidades de tempo (valor do quantum).

Se ainda precisar de mais tempo, ele é reenfileirado ao final da fila.

Se terminar, é considerado finalizado e não retorna mais à fila.

O programa exibe, a cada passo, qual processo está sendo executado, por quanto tempo e quando ele é finalizado.

Finalização

A simulação continua até que todos os processos tenham sido finalizados (tempo restante igual a zero). Ao final, o programa mostra o tempo total decorrido desde o início da execução até a finalização do último processo.

Explicação do Algoritmo Round Robin

Definição

O Round Robin é um algoritmo de escalonamento de processos baseado em divisão equitativa do tempo de CPU entre os processos ativos. É amplamente utilizado em sistemas operacionais multitarefa, especialmente onde o tempo de resposta e a equidade entre processos são prioridades.

Funcionamento Geral

Cada processo recebe uma fatia de tempo (quantum) para ser executado.

Se o processo não concluir sua tarefa nesse tempo, ele é preemptado e colocado no final da fila.

O próximo processo na fila é então executado.

Esse ciclo se repete até que todos os processos tenham sido completamente executados.

Características
✅ Justiça

Todos os processos têm oportunidades iguais de acesso à CPU, sem que nenhum monopolize o sistema. Isso evita fome de processos (starvation).

🔁 Preempção

Se um processo ainda tiver tempo restante após o fim de seu quantum, ele é interrompido (preemptado) e volta ao fim da fila. Essa característica garante resposta rápida a processos mais curtos ou novos.

⏱️ Tempo de Resposta

Por permitir que cada processo seja executado em curtos intervalos, o Round Robin garante que nenhum processo fique muito tempo sem ser atendido, tornando-o ideal para sistemas interativos ou de tempo real leve.

📉 Simplicidade

O algoritmo é simples de implementar e não depende de prioridades, tempos de chegada, ou cálculos complexos — apenas da fila e do quantum.

| PID | Chegada | Duração | Término | Turnaround Time | Wait Time |
| --- | ------- | ------- | ------- | --------------- | --------- |
| P1  | 0       | 10      | 23      | 23              | 13        |
| P2  | 0       | 5       | 15      | 15              | 10        |
| P3  | 0       | 8       | 21      | 21              | 13        |

Tempo médio de resposta: 19.67
Tempo médio de espera: 12