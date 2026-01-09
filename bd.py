import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="universite"
    )

def executer_requete(requete, valeurs=None):
    conn = get_connection()
    try:
        with conn.cursor() as curseur:
            if valeurs is not None:
                curseur.execute(requete, valeurs)
            else:
                curseur.execute(requete)

            # 👉 Si c'est un SELECT
            if requete.strip().lower().startswith("select"):
                return curseur.fetchall()
            else:
                conn.commit()
                return True
    finally:
        conn.close()
