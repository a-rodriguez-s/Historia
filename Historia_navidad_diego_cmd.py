print("Así empieza la historia navideña")
print("Es medianoche y escuchas ruido en el salón")
decision = input("¿Qué haces? (mirar/nada): ")

if decision == "mirar":
    print("Bajas despacio las escaleras y ves una sombra junto al árbol de Navidad.")
    print("¡Es Papá Noel dejando un paquete brillante bajo las ramas!")
    accion = input("¿Le hablas o te escondes? (hablar/esconderse): ")
    if accion == "hablar":
        print("Sonríe, te guiña un ojo y te regala un bastón de caramelo mágico. ¡Feliz Navidad!")
    else:
        print("Te escondes tras el sofá hasta que desaparece por la chimenea dejando un regalo con tu nombre.")
else:
    print("Decides taparte hasta arriba y seguir durmiendo.")
    print("A la mañana siguiente, el salón está lleno de regalos y hay huellas de nieve junto a la chimenea.")