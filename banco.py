import mysql.connector

def conectar_banco():
    try:
        return mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="sua_senha",
            port=3306,
            database="db_smartpark"
        )
    except mysql.connector.Error as erro:
        print(erro)