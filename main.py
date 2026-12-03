taches = []
etats = []

while True:
    print("=== GESTION DES TACHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    match choix:
        case "1":
            print("Ajouter une tâche")
            tt=""
            while (tt.strip()==""):
                tt=input("donner le  titre de la tache")
                if tt.strip()=="":
                    print("error")
            else:
                taches.append(tt)
                print("taches ajouter ")
            


        case "2":
            print("Afficher les tâches")
            if not taches:
                print("aucun elements enregistrer")
            else:
                for i in range (len(taches)):
                    print(i+1,"-",taches[i])
                
        case "3":
            print("Rechercher une tâche")
            mot=input("donner le cle ").strip()
            if mot =="":
                print("veuillez ecrire un mot")
            else:
                trouve=False
                for i in range (len(taches)):
                    if mot.lower() in taches[i].lower():
                        print (i+1,"-",taches[i])
                        trouve=True
                if trouve==False:
                    print("there nothing")
        case "4":
            print("Modifier une tâche")
            if not taches:
                print("aucune tache a modifier")
            else:
                for i in range(len(taches)):
                    print(i+1, "-", taches[i])
                try:
                    num = int(input("numero de la tache : "))
                    if 1 <= num <= len(taches):
                        nouveau = input("nouveau titre : ").strip()
                        if nouveau == "":
                            print("le titre ne peut pas etre vide")
                        else:
                            taches[num-1] = nouveau
                            print("tache modifiee")
                    else:
                        print("numero inexistant")
                except ValueError:
                    print("veuillez entrer un nombre")
        case "5":
            print("Supprimer une tâche")
            if not taches:
                print("aucune tache a supprimer")
            else:
                for i in range(len(taches)):
                    print(i+1, "-", taches[i])
                try:
                    num = int(input("numero de la tache : "))
                    if 1 <= num <= len(taches):
                        conf = input("confirmer la suppression (o/n) : ").strip().lower()
                        if conf == "o":
                            taches.pop(num-1)
                            print("tache supprimee")
                        else:
                            print("suppression annulee")
                    else:
                        print("numero inexistant")
                except ValueError:
                    print("veuillez entrer un nombre")
        case "6":
            print("Marquer une tâche comme terminée")
            if not taches:
                print("aucune tache")
            else:
                for i in range(len(taches)):
                    print(i+1, "-", taches[i], "[", etats[i], "]")
                try:
                    num = int(input("numero de la tache : "))
                    if 1 <= num <= len(taches):
                        etats[num-1] = "Terminée"
                        print("tache terminee")
                    else:
                        print("numero inexistant")
                except ValueError:
                    print("veuillez entrer un nombre")
        case "0":
            print("Au revoir !")
            break

        case _:
            print("Choix invalide")