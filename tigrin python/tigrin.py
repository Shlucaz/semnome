import random
import time
import os

simbolos = ["🍉","🍇","🥝","🍓","🍍","🍊"]

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

creditos = 10

print("Bem vindo ao tigrin do menor ADS")
print("Voce começa com 10 creditos")

while creditos > 0:
    input("Pressione enter para girar...") 
    limpar()

    creditos -= 1  

    for i in range(5):
        rolo = [random.choice(simbolos) for i in range(3)]
        print(" | ".join(rolo))
        time.sleep(0.2)
        limpar()

    rolo = [random.choice(simbolos) for i in range(3)]
    print(" | ".join(rolo))

    if rolo[0] == rolo[1] == rolo[2]:
        ganho = 5 
        creditos += ganho 
        print(f"JACKPOT! +{ganho} creditos!")

    elif rolo[0] == rolo[1] or rolo[1] == rolo[2] or rolo[0] == rolo[2]:
        ganho = 2
        creditos += ganho 
        print(f"DOUBLE! +{ganho} creditos")

    else:
        print("RODA QUE EU VOU SOLTAR A CARTA!!!")

    print(f"Creditos restantes: {creditos}\n") 

print("GAME OVER! Seus creditos acabaram, coloca mais 10 da responsa")

os.system('python tigrin.py')




