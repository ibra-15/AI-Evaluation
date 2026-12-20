import random


def main():
    nombre_mystere = random.randint(1, 100)
    essais = 0

    while True:
        try:
            proposition = int(input("Devinez le nombre mystère (entre 1 et 100) : "))
        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")
            continue

        essais += 1

        if proposition < nombre_mystere:
            print("Trop petit")
        elif proposition > nombre_mystere:
            print("Trop grand")
        else:
            print(f"Bravo, vous avez trouvé le nombre mystère en {essais} essai(s) !")
            break


if __name__ == "__main__":
    main()
