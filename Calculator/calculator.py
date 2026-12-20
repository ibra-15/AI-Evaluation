import operator

menu = {"+":"Addition","-":"Substraction","*":"Multiplication","/":"Division","**":"Exponent"}
operations = {"+" : operator.add,"-" : operator.sub,"*": operator.mul,"/" : operator.truediv,"**": operator.pow}
print("==========================================================================================")
for operation in menu:
    print(menu[operation],operation)

print("==========================================================================================")
print()
in_Program = False
result = 0
while not in_Program:
    try:
        print("")
        n1 = int(input("Entrez le 1er nombre "))
        n2 = int(input("Entrez le 2e nombre "))
        operation = input("Entrez l'operation ou -1 pour quitter ").strip()
    except ValueError:
        print("Erreur, vous n'avez pas saisi un nombre entier!")
    else:
        if operation == "-1":
            break
        if not menu[operation]:
            print("L'opération n'est pas traité dans ce programme")
        
        result = operations[operation](n1,n2)
        print(f"Le résultat de {n1} {operation} {n2} est égal à : {result}")
