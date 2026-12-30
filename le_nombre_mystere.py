secret = 37
essai = 0
while True:
    nombre = int(input("donner un nombre:"))
    essai += 1
    if nombre == secret:
        print(f"Bravo, trouvé en {essai} essais")
        break
    elif nombre < secret:
        print("Trop petit")
    else:
        print("Trop grand")
         