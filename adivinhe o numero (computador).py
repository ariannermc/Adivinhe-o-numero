import random

#computador que escolhe o número e o usuário que tem que adivinhar

def guess(x):
    random_number = random.randint(1, x)
    guess = 0
    while guess != random_number:
        guess = int(input(f'Adivinhe o número entre 1 e {x}: '))
        if guess < random_number:
            print("Que pena, foi muito baixo !\n")
        elif guess > random_number:
            print("Que pena, foi muito alto !\n")
        
    print(f"Eba, você acertou o número {random_number} corretamente!!!\n")


guess(50)