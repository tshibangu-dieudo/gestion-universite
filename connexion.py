# auth.py
from bd import executer_requete

def connexion():
    print("\n=== CONNEXION ===")
    username = input("Nom d'utilisateur : ").upper()
    password = input("Mot de passe : ")

    sql = """
    SELECT id_user, role
    FROM users
    WHERE username = %s AND password = %s
    """
    resultat = executer_requete(sql, (username, password))

    if resultat:
        print("Connexion réussie ✅")
        return True
    else:
        print("❌ Nom d'utilisateur ou mot de passe incorrect")
        return False
