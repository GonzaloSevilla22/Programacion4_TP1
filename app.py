from flask import Flask, request, jsonify, render_template
from db import get_connection

app = Flask(__name__)

# LOGIN
@app.route('/login')
def login():
    user = request.args.get('user')
    password = request.args.get('pass')

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios_utn WHERE usuario=%s AND clave=%s",
        (user, password)
    )

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result:
        return jsonify({
            "respuesta": "OK",
            "mje": f"Ingreso Valido. Usuario {user}"
        })
    else:
        return jsonify({
            "respuesta": "ERROR",
            "mje": "Ingreso Invalido, usuario y/o clave incorrecta"
        })


# LISTAR / BUSCAR / BLOQUEAR
@app.route('/lista')
def lista():
    action = request.args.get('action')
    usuario = request.args.get('usuario')

    conn = get_connection()
    cursor = conn.cursor()

    # BUSCAR
    if action == "BUSCAR":
        if usuario:
            cursor.execute(
                "SELECT id, usuario, bloqueado, apellido, nombre FROM usuarios_utn WHERE usuario LIKE %s",
                (f"%{usuario}%",)
            )
        else:
            cursor.execute(
                "SELECT id, usuario, bloqueado, apellido, nombre FROM usuarios_utn"
            )

        rows = cursor.fetchall()

        data = []
        for row in rows:
            data.append({
                "id": row[0],
                "usuario": row[1],
                "bloqueado": row[2],
                "apellido": row[3],
                "nombre": row[4]
            })

        cursor.close()
        conn.close()
        return jsonify(data)

    # BLOQUEAR / DESBLOQUEAR
    elif action == "BLOQUEAR":
        idUser = request.args.get('idUser')
        estado = request.args.get('estado')

        try:
            cursor.execute(
                "UPDATE usuarios_utn SET bloqueado=%s WHERE id=%s",
                (estado, idUser)
            )
            conn.commit()

            return jsonify({
                "respuesta": "OK",
                "mje": "Bloqueo Exitoso"
            })
        except Exception as e:
            return jsonify({
                "respuesta": "ERROR",
                "mje": str(e)
            })
        finally:
            cursor.close()
            conn.close()


# PÁGINAS
@app.route('/')
def home():
    return render_template('login.html')

@app.route('/lista.html')
def lista_html():
    return render_template('lista.html')


if __name__ == '__main__':
    app.run(debug=True)