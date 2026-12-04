from requetesPython.arrets import rechercher_arrets,lignes_par_arret
from requetesPython.connection import connecter_bdd
from requetesPython.prochains_departs import prochains_departs
from requetesPython.trajet_direct import trajet_direct

def main():
    connection = connecter_bdd()
    print(rechercher_arrets(connection, "ALERY B. DE FRANCE"))

main()


