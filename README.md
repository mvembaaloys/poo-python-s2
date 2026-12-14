#POO Python - séance 2 

## Observations
1. `Equipement()` sans arguments provoque une TypeError immédiate ; un dictionnaire incomplet se crée sans erreur.
2. `pc.etatt` donne une "AttributeError" claire, plus indicatif qu'une KeyError. Avec indication d'une alternative 
3. `pc.etta = "en panne"` une erreur de frappe ne provoque aucune erreur et un nouvel attribut est créé et aucune modification n'a été effectuer.
4. `pc.etat = "xyz"` est accepté sans problème.

## Ce que la classe apporte
- Tous les équipements ont la même structure.
- Les données et les actions (changer_etat, anciennete...) sont regroupées dans un seul objet.
- Une lecture d'attribut mal écrite donne une erreur claire.

## Ce qui reste à résoudre
- Une valeur invalide est acceptée comme valeur et les faute de frappe sont acceptés sans erreur.
- Ordinateur, Serveur et Imprimante ne sont que des textes, sans comportement propre.
- Le parc est une simple liste gérée par des fonctions extérieures à la classe.