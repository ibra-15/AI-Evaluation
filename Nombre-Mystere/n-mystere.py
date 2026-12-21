import random
max = 101
min = 1
random_num = random.randrange(min,max)
trouve = False
n_essai = 0
while not trouve:
    try:
        guess_n = int(input(f"Guess a number between {max-1} and {min} : "))
        
    except ValueError:
        print(f"Choisissez une valeur approprié (entre {max-1} et {min})")
        continue
    else:
        n_essai += 1
        if guess_n > random_num:
            print("The number is smaller! ")
            continue
        elif guess_n < random_num:
            print("The number is bigger! ")
            continue
        if guess_n == random_num:
            trouve = True

if trouve:
    print("Vous avez trouvez le nombre mystère")
    print(f"Vous avez pris {n_essai} essai(s)")