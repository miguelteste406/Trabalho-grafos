# Grafos Ponderados – Caminho Mínimo (Dijkstra)

Trabalho final de Estruturas de Dados – Unicatólica (Sistemas de Informação).
Dupla: Miguel Lima Almeida e Dávide de Lima Almeida.

O trabalho mostra como achar o caminho mais curto entre duas cidades usando um grafo ponderado e o algoritmo de Dijkstra.

## Arquivos

- `index.html` – ferramenta usada na demonstração. Abre no navegador, não precisa de internet.
- `dijkstra.py` – o mesmo algoritmo em Python, mostrando cada passo no terminal.

## Como usar a ferramenta

Abra o `index.html` no navegador.

- **Próximo / Anterior** (ou as setas ← →) andam um passo do algoritmo.
- **Executar tudo** vai direto pro resultado.
- **Interditar Baturité–Fortaleza** remove uma estrada e recalcula a rota.
- Dá pra inserir e remover cidades e estradas, e mudar os pesos (clicando na estrada).
- **Exemplo pequeno (A–F)** é o grafo usado nos slides.

## Rodar o script em Python

```bash
python3 dijkstra.py
```

Resultado: Quixadá → Itapiúna → Baturité → Fortaleza = 184 km.
