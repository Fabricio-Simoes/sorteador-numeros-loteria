from loto import *
from sena import *
from cabecalho import *
from time import sleep

while True:
    resp = menu(['Lotofácil', 'Mega-Sena', 'Sair do Sistema'])
    if resp == 1:
        loto()
        sleep(1)
    elif resp == 2:
        sena()
        sleep(1)
    elif resp == 3:
        cabecalho('\033[0;31mSaindo do sistema... até logo\033[m')
        break
    else:
        print('\033[0;31mERRO: Digite uma opção válida\033[m')
    sleep(2)