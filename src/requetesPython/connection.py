import sqlite3

def connecter_bdd():
    """Établit la connexion avec la base SQLite et active les clés étrangères."""
    connexion = sqlite3.connect("data/sibra.db")
    connexion.execute("PRAGMA foreign_keys = ON;")
    return connexion
