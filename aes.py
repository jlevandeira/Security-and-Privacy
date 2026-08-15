# código para a alínea B (AES)

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from os import urandom
import timeit
import os
import random
import string

# função para ler o conteúdo de um ficheiro
# retorna os dados ou none se houver erro
def read_file(file_path):
    try:
        with open(file_path, "rb") as file:
            data = file.read()
    except FileNotFoundError:
        print(f"Erro: O ficheiro {file_path} não foi encontrado.")
        return None
    return data

# funcao que realiza a cifragem AES em modo CTR
def encrypt(key, nonce, plaintext):
    cipher = Cipher(algorithms.AES(key), modes.CTR(nonce))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(plaintext) + encryptor.finalize()
    return ciphertext

# funcao que realiza a decifragem AES em modo CTR
def decrypt(key, nonce, ciphertext):
    cipher = Cipher(algorithms.AES(key), modes.CTR(nonce))
    decryptor = cipher.decryptor()
    plaintext = decryptor.update(ciphertext) + decryptor.finalize()
    return plaintext

# função que mede os tempos médios de cifragem e decifragem de um texto dado
# parametro 'repeticoes' indica quantas vezes o teste sera executado para obter media
def benchmark_aes(texto, repeticoes):
    key = urandom(32)  # chave AES de 256 bits
    nonce = urandom(16)  # nonce para modo CTR

    tempo_cifragem_total = 0
    tempo_decifragem_total = 0

    for _ in range(repeticoes):
        # medição tempo de cifragem
        tempo_cifragem = timeit.timeit(lambda: encrypt(key, nonce, texto), number=1)
        tempo_cifragem_total += tempo_cifragem

        # cifrar
        texto_cifrado = encrypt(key, nonce, texto)

        # tempo de decifragem
        tempo_decifragem = timeit.timeit(lambda: decrypt(key, nonce, texto_cifrado), number=1)
        tempo_decifragem_total += tempo_decifragem

    # médias dos tempos
    media_cifragem = tempo_cifragem_total / repeticoes
    media_decifragem = tempo_decifragem_total / repeticoes

    return media_cifragem * 1e6, media_decifragem *1e6

# realizar testes com ficheiros pré-criados
# considera-se 1000 testes suficientes para garantir resultados estatisticamente significativos
def teste_aes():
    diretorio_atual = os.getcwd()
    tamanho_ficheiro = 8

    tempos_cifragem = []
    tempos_decifragem = []

    while tamanho_ficheiro <= 2097152:
        nome_ficheiro = f"{tamanho_ficheiro}.txt"
        caminho_ficheiro = os.path.join(diretorio_atual, "test-files", nome_ficheiro)

        texto = read_file(caminho_ficheiro)
        if texto is None:
            return

        tempo_enc, tempo_dec = benchmark_aes(texto, 1000)

        tempos_cifragem.append(tempo_enc)
        tempos_decifragem.append(tempo_dec)

        tamanho_ficheiro *= 8

    gerar_graficos(tempos_cifragem, tempos_decifragem)

# gerar graficos dos tempos medios
def gerar_graficos(tempos_enc, tempos_dec):
    tamanhos = [8, 64, 512, 4096, 32768, 262144, 2097152]

    # gráfico dos tempos de cifragem
    plt.figure(figsize=(10, 5))
    plt.plot(tamanhos, tempos_enc, '-o', color='blue')
    plt.xlabel('Tamanho do ficheiro (bytes)')
    plt.ylabel('Tempo médio de cifragem (ms)')
    plt.xscale('log')
    plt.xticks(tamanhos, [str(t) for t in tamanhos])
    plt.grid(True)
    plt.title('Tempo médio de cifragem AES')
    plt.savefig('grafico_encryptAES.png')
    plt.show()

    # gráfico dos tempos de decifragem
    plt.figure(figsize=(10, 5))
    plt.plot(tamanhos, tempos_dec, '-o', color='green')
    plt.xlabel('Tamanho do ficheiro (bytes)')
    plt.ylabel('Tempo médio de decifragem (ms)')
    plt.xscale('log')
    plt.xticks(tamanhos, [str(t) for t in tamanhos])
    plt.grid(True)
    plt.title('Tempo médio de decifragem AES')
    plt.savefig('grafico_decryptAES.png')
    plt.show()

# funcao para gerar texto aleatorio para testes
def gerar_texto_aleatorio(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation + ' '
    texto = ''.join(random.choices(caracteres, k=tamanho))
    return texto.encode('utf-8')

# testes AES com textos gerados aleatoriamente
def testes_aleatorios_aes():
    tamanho = 8
    tempos_enc, tempos_dec = [], []

    while tamanho <= 2097152:
        tempo_enc_total, tempo_dec_total = 0, 0

        for _ in range(100):
            texto = gerar_texto_aleatorio(tamanho)
            tempo_enc, tempo_dec = benchmark_aes(texto, 1)
            tempo_enc_total += tempo_enc
            tempo_dec_total += tempo_dec

        tempos_enc.append(tempo_enc_total / 100)
        tempos_dec.append(tempo_dec_total / 100)

        tamanho *= 8

    gerar_graficos(tempos_enc, tempos_dec)

# testes com ficheiros pré-existentes
teste_aes()
