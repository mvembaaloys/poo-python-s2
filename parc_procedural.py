def creer_equipement(identifiant,  type_eq, etat="neuf"):
    return{
        "id":identifiant,
        "type": type_eq,
        "etat": etat
    }

# def creer_equipement(identifiant, type_eq, etat="neuf", ram_go=None):
#     equipement = {"id": identifiant, "type": type_eq, "etat": etat}
#     if type_eq == "Ordinateur":
#         equipement["ram_go"] = ram_go
#     return equipement

def ajouter_equipement(parc, equipement):
    parc.append(equipement)

def afficher_equipement(equipement):
    print(f"{equipement['id']}|{equipement['type']}|{equipement['etat']}")

# def afficher_equipement(equipement):
#     ligne = f"{equipement['id']} | {equipement['type']} | {equipement['etat']}"
#     if "ram_go" in equipement:
#         ligne += f" | {equipement['ram_go']} Go"
#     print(ligne)

def afficher_parc(parc):
    for equipement in parc:
        afficher_equipement(equipement)

def chercher_equipement(parc,identifiant):
    for equipement in parc:
        if equipement["id"] == identifiant:
            return equipement
    return None

def changer_etat(parc, identifiant, nouvel_etat):
    equipement = chercher_equipement(parc, identifiant)
    if equipement is None:
        print(f"Équipement {identifiant} introuvable")
    else:
        equipement["etat"] = nouvel_etat

def compter_par_etat(parc):
    compteurs={}
    for equipement in parc:
        etat=equipement["etat"]
        compteurs[etat]=compteurs.get(etat, 0) + 1
    return compteurs

def main():
    parc=[]
    ajouter_equipement(parc, creer_equipement("E01", "Ordinateur","neuf"))
    ajouter_equipement(parc, creer_equipement("E02", "Ordinateur", "en service"))
    ajouter_equipement(parc, creer_equipement("E03", "Imprimante", "en service"))
    ajouter_equipement(parc, creer_equipement("E04", "Routeur", "en service"))

    # ajouter_equipement(parc, creer_equipement("E05", "Routeur", "xyz"))

    # equipement = chercher_equipement(parc, "E02")
    # equipement["etta"] = "en panne"

    # ajouter_equipement(parc, creer_equipement("E01", "climatiseur"))

    print("-Affichage du parc:")
    afficher_parc(parc)

    changer_etat(parc, "E04", "en panne")
    changer_etat(parc, "E70", "en panne")

    print("-nouvelle état du parc:")
    print(afficher_parc(parc))

    print("--stat:")
    print(compter_par_etat(parc))

    # print("fghhhjj;----")
    #print(chercher.equipement(parc, "E01")

    print(afficher_parc(parc))

if __name__ == "__main__":
    main()