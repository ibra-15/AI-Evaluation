def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Erreur : veuillez saisir un nombre. Réessayez.")


def main():
    operations = {"+", "-", "*", "/", "**"}

    while True:
        print("\nOpérations disponibles : +, -, *, /, **")
        operation = input("Choisissez une opération (q pour quitter) : ").strip().lower()

        if operation == "q":
            break
        if operation not in operations:
            print("Erreur : cette opération n'existe pas. Réessayez.")
            continue

        first_number = read_number("Entrez un nombre : ")
        second_number = read_number("Entrez un deuxième nombre : ")
        if operation == "/" and second_number == 0:
            print("Erreur : la division par zéro est impossible. Réessayez.")
            continue

        if operation == "+":
            result = first_number + second_number
        elif operation == "-":
            result = first_number - second_number
        elif operation == "*":
            result = first_number * second_number
        elif operation == "/":
            result = first_number / second_number
        else:
            result = first_number ** second_number

        print(f"Résultat : {first_number} {operation} {second_number} = {result}")


if __name__ == "__main__":
    main()