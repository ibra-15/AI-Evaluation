import random
max = 100
min = 0
random_num = random.randrange(min,max)
trouve = False

while not trouve:
    try:
        guess_n = int(input(f"Guess a number between {max} and {min} : "))
    except TypeError:
        continue
    else:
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