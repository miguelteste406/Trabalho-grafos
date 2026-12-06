import heapq

# Grafo ponderado: cidade -> {vizinha: distância em km}
# (distâncias conferidas no Google Maps, arredondadas para km inteiros)
grafo = {
    "Quixadá":        {"Choró": 27, "Itapiúna": 56, "Quixeramobim": 44, "Banabuiú": 56},
    "Choró":          {"Quixadá": 27, "Itapiúna": 55, "Canindé": 73},
    "Itapiúna":       {"Quixadá": 56, "Choró": 55, "Canindé": 74, "Baturité": 33},
    "Baturité":       {"Itapiúna": 33, "Fortaleza": 95},
    "Canindé":        {"Choró": 73, "Itapiúna": 74, "Fortaleza": 117},
    "Fortaleza":      {"Baturité": 95, "Canindé": 117},
    "Quixeramobim":   {"Quixadá": 44, "Banabuiú": 72, "Senador Pompeu": 55},
    "Banabuiú":       {"Quixadá": 56, "Quixeramobim": 72, "Senador Pompeu": 104},
    "Senador Pompeu": {"Quixeramobim": 55, "Banabuiú": 104},
}


def dijkstra(grafo, origem):
    dist = {v: float("inf") for v in grafo}   # distância conhecida até cada cidade
    anterior = {v: None for v in grafo}       # de onde vim (para remontar o caminho)
    dist[origem] = 0
    fila = [(0, origem)]                       # fila de prioridade (heap): menor distância primeiro
    visitados = set()
    passo = 1

    while fila:
        d, atual = heapq.heappop(fila)         # pega a cidade mais próxima ainda não visitada
        if atual in visitados:
            continue
        visitados.add(atual)
        print(f"\n--- Passo {passo}: visitando {atual} (distância {d} km) ---")
        passo += 1

        for vizinho, peso in grafo[atual].items():
            nova = d + peso
            if nova < dist[vizinho]:           # RELAXAMENTO: achei um caminho melhor
                print(f"  {vizinho}: {fmt(dist[vizinho])} -> {nova} km (via {atual})")
                dist[vizinho] = nova
                anterior[vizinho] = atual
                heapq.heappush(fila, (nova, vizinho))

        mostrar_tabela(dist, visitados)

    return dist, anterior


def caminho(anterior, destino):
    c = []
    while destino is not None:
        c.append(destino)
        destino = anterior[destino]
    return list(reversed(c))


def fmt(x):
    return "∞" if x == float("inf") else f"{x} km"


def mostrar_tabela(dist, visitados):
    for v, d in dist.items():
        marca = "✔" if v in visitados else " "
        print(f"    [{marca}] {v:<16} {fmt(d)}")


if __name__ == "__main__":
    origem, destino = "Quixadá", "Fortaleza"
    dist, anterior = dijkstra(grafo, origem)
    print(f"\nMenor caminho {origem} -> {destino}: "
          f"{' -> '.join(caminho(anterior, destino))} ({dist[destino]} km)")
