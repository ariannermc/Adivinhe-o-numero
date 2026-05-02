import random 

#usuário que escolhe o número e o computador que tem que adivinhar

def comp_guess(x):
    
    baixo = 1
    alto = x
    feedback = ' '
    
    while feedback != 'c':
        if baixo != alto:
            guess: int = random.randint(baixo, alto)
        else:
            guess = baixo  #pode ser alto também!!
        feedback = input(f'{guess} é muito alto (A), muito baixo (B), ou está correto (C)? ').lower()
        if feedback == 'a':
            alto = guess - 1
        elif feedback == 'b':
            baixo = guess + 1
        
    print(f"Ebaa, o computador acertou o número {guess} corretamente !!\n")

comp_guess(50)