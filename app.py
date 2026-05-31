from flask import Flask, request
from database import conectar

app = Flask(__name__)

# 🌟 RUTA RAÍZ: Muestra el formulario cuando entras a http://127.0.0.1:5000/
@app.route('/', methods=['GET'])
def login():
    return '''
    <h2>Login SSDLC - Laboratorio 03</h2>
    <form method="POST" action="/ingresar">
        Usuario: <input type="text" name="usuario"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Ingresar">
    </form>
    '''

# RUTA DE DESTINO: Procesa los datos del formulario de manera segura
@app.route('/ingresar', methods=['POST'])
def ingresar():
    usuario = request.form['usuario']
    password = request.form['password']

    conexion = conectar()
    cursor = conexion.cursor()

    # Consulta segura usando marcadores de posición %s
    consulta = "SELECT * FROM usuarios WHERE usuario=%s AND password=%s"
    cursor.execute(consulta, (usuario, password))
    
    resultado = cursor.fetchone()
    conexion.close()

    if resultado:
        return "<h1>✅ Acceso concedido</h1>"
    else:
        return "<h1>❌ Acceso denegado</h1>"

if __name__ == "__main__":
    app.run(debug=True)