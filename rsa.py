# código para a alínea C (RSA)
# o tempo que a chave privada leva a ser gerada não conta!

import matplotlib.pyplot as plt
import seaborn as sns
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
import os
import timeit

# read os dados do ficheiro e devolve
def read_file(nome_ficheiro):
    try:
        with open(nome_ficheiro, "rb") as ficheiro:
            dados = ficheiro.read()
    except FileNotFoundError:
        print(f"Oops! Parece que o ficheiro {nome_ficheiro} fugiu.")
        return None
    return dados

# gerador da chave privada RSA
def gerar_chave_privada():
    chave_privada = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048  # Sim, somos pessoas seguras e responsaveis.
    )
    return chave_privada

# encripta a mensagem com a chave publica
def cifrar(chave_publica, mensagem):
    texto_cifrado = chave_publica.encrypt(
        mensagem,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return texto_cifrado

# desencripta o texto com a chave privada correspondente
def decifrar(chave_privada, texto_cifrado):
    texto = chave_privada.decrypt(
        texto_cifrado,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return texto

# Mede tempos medios para cifragem e decifragem, n vezes
def medir_RSA(nome_ficheiro, repeticoes):
    mensagem = read_file(nome_ficheiro)
    if mensagem is None:
        return

    tempo_cifrar = 0
    tempo_decifrar = 0

    for _ in range(repeticoes):
        # tempo para cifrarrr
        tempo_cif = timeit.timeit(lambda: cifrar(chave_publica, mensagem), number=1)
        tempo_cifrar += tempo_cif

        # (cifratings)
        texto_cifrado = cifrar(chave_publica, mensagem)

        # (decifrar)
        tempo_decif = timeit.timeit(lambda: decifrar(chave_privada, texto_cifrado), number=1)
        tempo_decifrar += tempo_decif

    # Média dos tempos 
    media_cifrar = tempo_cifrar / repeticoes
    media_decifrar = tempo_decifrar / repeticoes

    return media_cifrar * 1e6, media_decifrar *1e6

# graficos bonitos
def desenhar_graficos(tempos_cifrar, tempos_decifrar):
    tamanhos = [2, 4, 8, 16, 32, 64, 128]

    # Grafico dos tempos de cifragem
    plt.figure(figsize=(10, 5))
    plt.plot(tamanhos, tempos_cifrar, '-o', color='red')
    plt.xlabel('Tamanho da Mensagem (bytes)')
    plt.ylabel('Tempo médio para encriptar (ms)')
    plt.title('Tempo médio de cifragem RSA')
    plt.xticks(tamanhos, tamanhos)
    plt.grid(True)
    plt.savefig('grafico_encryptRSA.png')
    plt.show()

    # Grafico dos tempos de decifragem
    plt.figure(figsize=(10, 5))
    plt.plot(tamanhos, tempos_decifrar, '-o', color='blue')
    plt.xlabel('Tamanho da Mensagem (bytes)')
    plt.ylabel('Tempo médio para desencriptar (ms)')
    plt.title('Tempo médio de decifragem RSA')
    plt.xticks(tamanhos, tamanhos)
    plt.grid(True)
    plt.savefig('grafico_decryptRSA.png')
    plt.show()

# teste completo do RSA
def teste_RSA():
    pasta_atual = os.getcwd()
    tamanho = 2

    tempos_cifrar = []
    tempos_decifrar = []

    while tamanho <= 128:
        nome_ficheiro = f"{tamanho}.txt"
        caminho_ficheiro = os.path.join(pasta_atual, "test-files", nome_ficheiro)

        #benchmark do RSA com muitas repetições 
        tempo_cif, tempo_decif = medir_RSA(caminho_ficheiro, 1000)

        tempos_cifrar.append(tempo_cif)
        tempos_decifrar.append(tempo_decif)

        tamanho *= 2  # stonks

    desenhar_graficos(tempos_cifrar, tempos_decifrar)

# Gerar as chaves RSA
chave_privada = gerar_chave_privada()
chave_publica = chave_privada.public_key()

# se der errado nao fui eu que fiz :)
teste_RSA()
