# Jeu du plus ou du moins 

import random 

nombre = random.randint(1,100)
proposition = 0
compteur = 0


while proposition != nombre:
    proposition = int(input("Votre proposition : "))
    compteur = compteur + 1
    if proposition < nombre:
        print("C'est plus grand !")
    elif proposition > nombre:
        print("C'est plus petit !")
    else:
        print("Bravo, vous avez trouvé en ", compteur, "essais !")