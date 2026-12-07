import time

# a. Cria a variável do tipo lista
palavras = list()

# b, c, d. Lê o arquivo txt linha a linha, separa as palavras com split e adiciona à lista
with open("loremipsum.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        for palavra in linha.split():
            palavras.append(palavra)

# e, f, g. Ordena utilizando o método nativo sort() (melhor performance) e mede o tempo
inicio = time.perf_counter()
palavras.sort()
fim = time.perf_counter()

print("Palavras ordenadas:", palavras)
print(f"Tempo de execução (sort nativo): {fim - inicio:.6f} segundos")

# i. Cria um novo arquivo txt contendo as palavras ordenadas
with open("palavras_ordenadas.txt", "w", encoding="utf-8") as arquivo_saida:
    for palavra in palavras:
        arquivo_saida.write(palavra + "\n")

print("Arquivo 'palavras_ordenadas.txt' gerado com sucesso!")