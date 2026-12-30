Hauteur = int(input("donner l'hauteur du sapin: "))
for i in range(Hauteur):
    print(" " * (Hauteur - i) + "*" * (2 * i +1))