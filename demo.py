from datetime import date
from equipement import Equipement
parc=[
    Equipement("E01", "Ordinateur",date(2023, 3, 15),"neuf"),
    Equipement("E02", "Serveur", date(2021, 9, 1), "en service"),
    Equipement("E03", "Imprimante", date(2025, 6, 20), "neuf"),
    Equipement("E04", "Ordinateur", date(2024, 11, 5), "en service")
    
    # Equipement()
    ]
    
def chercher_equipement(parc, identifiant):
    for equipement in parc:
        if equipement.identifiant==identifiant:
            return equipement
    return None
    
def compter_par_etat(parc):
    compteurs = {}
    for equipement in parc:
        compteurs[equipement.etat] = compteurs.get(equipement.etat, 0) + 1
    return compteurs
    
def main ():
    ref = date(2026, 12, 1)
    
    print("--- Parc ---")
    for equipement in parc:
        print(equipement)
        
    print()
    e03 = chercher_equipement(parc, "E03")
    e03.changer_etat("en panne")
    print(e03, "--> en panne ?", e03.est_en_panne())
    
    print()
    print("------Garantie expirée au 2026-12-01------")
    for equipement in parc:
        if equipement.garantie_expiree(ref):
            print (f"{equipement.identifiant} : {equipement.anciennete(ref)} jours")
    
    print()
    print("--- Compteurs ---")
    print(compter_par_etat(parc))
    
if __name__ == "__main__":
    main()