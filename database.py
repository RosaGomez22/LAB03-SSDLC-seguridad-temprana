import mysql.connector

# Esta función se encarga de conectar a la BD existente
def conectar():
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="usuarios_db"
    )
    return conexion

# Código de inicialización automática que ya tienes
conexion_inicial = mysql.connector.connect(host="localhost", user="root", password="")
cursor = conexion_inicial.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS usuarios_db")
conexion_inicial.database = "usuarios_db"
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(50),
    password VARCHAR(50)
)
""")
cursor.close()
conexion_inicial.close()
print("Base de datos verificada y lista.")