from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    # Caso 1: Formulario sin sanitizar
    username = request.form['username']
    password = request.form['password']
    
    db = sqlite3.connect('database.db')
    cursor = db.cursor()

    # ESTA ES LA LÍNEA QUE SONARCLOUD MARCARÁ COMO VULNERABLE:
    # El uso de '+' para unir el nombre de usuario es lo que permite el ataque jayesh'; delete...
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    
    cursor.execute(query)
    user = cursor.fetchone()
    
    if user:
        return "Bienvenido"
    else:
        return "Login fallido"

if __name__ == '__main__':
    app.run(debug=True)