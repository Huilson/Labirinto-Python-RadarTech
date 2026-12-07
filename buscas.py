from collections import deque
import heapq


def obter_vizinhos(labirinto, posicao):
    linha, coluna = posicao
    vizinhos = []
    for dl, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        l, c = linha + dl, coluna + dc
        if 0 <= l < len(labirinto) and 0 <= c < len(labirinto[0]):
            if labirinto[l][c] == 0:
                vizinhos.append((l, c))
    return vizinhos


def reconstruir_caminho(anteriores, destino):
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anteriores[atual]
    return caminho[::-1]


def heuristica(atual, destino):
    return abs(atual[0] - destino[0]) + abs(atual[1] - destino[1])


# Cada busca deve retornar (caminho, explorados): duas listas de coordenadas.
# Se não existir caminho, retorne uma lista vazia para caminho.
# explorados deve conter as posições processadas, na ordem da busca.


def bfs(labirinto, inicio, destino):
    # TODO: implementar utilizando deque.
    raise NotImplementedError("Implemente a busca em largura em buscas.py.")


def dfs(labirinto, inicio, destino):
    # TODO: implementar utilizando uma pilha (lista).
    raise NotImplementedError("Implemente a busca em profundidade em buscas.py.")


def a_estrela(labirinto, inicio, destino):
    # TODO: implementar utilizando heapq e a heurística.
    raise NotImplementedError("Implemente a busca A* em buscas.py.")
