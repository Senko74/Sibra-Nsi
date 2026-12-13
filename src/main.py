from requetesPython.arrets import rechercher_arrets,lignes_par_arret
from requetesPython.connection import connecter_bdd
from requetesPython.prochains_departs import prochains_departs

def main():
    connection = connecter_bdd()
    # print(rechercher_arrets(connection, "ALERY B. DE FRANCE"))
    # print(prochains_departs(connection, "ALERY B. DE FRANCE", "10:30:00"))
    # print(rechercher_arrets(connection, "GARE"))
    print(lignes_par_arret(connection, "GARENNES"))
main()


