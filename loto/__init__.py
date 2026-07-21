from random import randint

def loto():
    jogos = []

    quant = int(input('Quantos jogos quer fazer? '))

    for _ in range(quant):
        lista = []

        while len(lista) < 15:
            num = randint(1, 25)
            if num not in lista:
                lista.append(num)

        lista.sort()
        jogos.append(lista[:])

    print('-=' * 20)

    for i, jogo in enumerate(jogos, 1):
        print(f'Jogo {i}: {jogo}')