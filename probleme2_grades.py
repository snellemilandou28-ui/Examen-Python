students = [
    ("Ali", 12),
    ("Fatou", 17),
    ("Moussa", 9),
    ("Awa", 14),
    ("Ibrahima", 4)
]

def calculer_statistiques(liste_etudiants):
    """Calcule la moyenne, le max, le min et filtre les étudiants."""
    notes = [s[1] for s in liste_etudiants]
    
    stats = {
        "moyenne": sum(notes) / len(notes),
        "max": max(notes),
        "min": min(notes),
        "admis": [n for n, nt in liste_etudiants if nt >= 10],
        "ajournes": [n for n, nt in liste_etudiants if nt < 10]
    }
    return stats

def afficher_rapport(liste_etudiants):
    """Gère l'affichage et contient la logique conditionnelle."""
    stats = calculer_statistiques(liste_etudiants)
    
    print("--- Rapport de Classe ---")
    for nom, note in liste_etudiants:
        statut = ""
        if note < 5:
            statut = "(Attention : Niveau très insuffisant)"
        elif note < 10:
            statut = "(Ajourné)"
        else:
            statut = "(Admis)"
            
        print("Etudiant: {nom:10} | Note: {note}/20 {statut}")

    print("\n--- Résumé ---")
    print("Moyenne générale : {stats['moyenne']:.2f}")
    print("Meilleure note    : {stats['max']}")
    print("Note la plus basse: {stats['min']}")
    print("Admis            : {', '.join(stats['admis'])}")
    print("Ajournés         : {', '.join(stats['ajournés'])}")


afficher_rapport(students)