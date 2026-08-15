# código utilizado para a alínea D (SHA-256)
# fml :))

import matplotlib.pyplot as plt
from cryptography.hazmat.primitives import hashes
import os
import timeit

# função para ler o conteúdo do ficheiro
# retorna os dados ou nada se algo correr mal
def read_file(nome_ficheiro):
    try:
        with open(nome_ficheiro, "rb") as f:
            dados = f.read()
    except FileNotFoundError:
        print(f"não encontrei o ficheiro {nome_ficheiro}")
        return None
    return dados

# gera o hash SHA-256 da mensagem dada
def gerar_sha256(mensagem):
    digest = hashes.Hash(hashes.SHA256())
    digest.update(mensagem.encode("utf-8"))  # suporte para muitos caracteres fixes, não apenas ascii!
    valor_hash = digest.finalize()
    return valor_hash.hex()

# mede os tempos médios da geração das hashes
# recebe nome do ficheiro e numero de repeticoes
def testar_sha256(nome_ficheiro, repeticoes):
    mensagem_bytes = read_file(nome_ficheiro)
    if mensagem_bytes is None:
        return

    mensagem = mensagem_bytes.decode()  # converte para string legivel 

    tempo_total_geracao = 0

    for _ in range(repeticoes):
        # Vamos ver quanto tempo leva a gerar este hash incrivel!
        tempo_geracao = timeit.timeit(lambda: gerar_sha256(mensagem), number=1)
        tempo_total_geracao += tempo_geracao

    # calcula a media 
    media_tempo_geracao = tempo_total_geracao / repeticoes

    return media_tempo_geracao * 1e6

# grafico para mostrar o desempenho espetacular das hashes
def gerar_grafico_sha256(tempos_geracao):
    tamanhos = [8, 64, 512, 4096, 32768, 262144, 2097152]

    plt.figure(figsize=(10, 5))
    plt.plot(tamanhos, tempos_geracao, '-o', color='purple')
    plt.xlabel('Tamanho do ficheiro (bytes)')
    plt.ylabel('Tempo médio para gerar a hash (ms)')
    plt.xscale('log')
    plt.xticks(tamanhos, tamanhos)
    plt.title('SHA-256')
    plt.grid(True)
    plt.savefig('grafico_SHA.png')
    plt.show()

# inicia a festa dos testes SHA-256!
def iniciar_testes_sha256():
    diretorio_atual = os.getcwd()
    tamanho = 8

    tempos_geracao = []

    while tamanho <= 2097152:
        nome_ficheiro = f"{tamanho}.txt"
        caminho_ficheiro = os.path.join(diretorio_atual, "test-files", nome_ficheiro)

        # medir o desempenho
        tempo_geracao = testar_sha256(caminho_ficheiro, 1000)
        tempos_geracao.append(tempo_geracao)

        tamanho *= 8  # aumentar o tamanho 

    gerar_grafico_sha256(tempos_geracao)

# start the testsss
iniciar_testes_sha256()
