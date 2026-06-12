from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# CONEXION MYSQL

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root123'
app.config['MYSQL_DB'] = 'cecytosweb'

mysql = MySQL(app)

# PAGINA PRINCIPAL

@app.route('/')
def inicio():
    return render_template ('index.html')
# REGISTRO USUARIO

@app.route('/formulario')
def formulario():
    return render_template('formulario.html')


@app.route('/guardar', methods=['POST'])
def guardar():

    nombre = request.form['nombre']
    comunidad = request.form['comunidad']
    servicio = request.form['servicio']
    password = request.form['password']

    cur = mysql.connection.cursor()

    cur.execute("""
    INSERT INTO usuarios(nombre, comunidad, servicio, password)
    VALUES(%s,%s,%s,%s)
    """,(nombre,comunidad,servicio,password))

    mysql.connection.commit()

    return redirect('/informacion')


# INFORMACION

@app.route('/informacion')
def informacion():

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM informacion")

    datos = cur.fetchall()

    return render_template('informacion.html', datos=datos)


# COMENTARIOS

@app.route('/comentario', methods=['POST'])
def comentario():

    usuario = request.form['usuario']
    comentario = request.form['comentario']

    cur = mysql.connection.cursor()

    cur.execute("""
    INSERT INTO comentarios(usuario,comentario)
    VALUES(%s,%s)
    """,(usuario,comentario))

    mysql.connection.commit()

    return redirect('/informacion')


# LOGIN ADMIN

@app.route('/admin')
def admin():
    return render_template('admin_login.html')


@app.route('/validar_admin', methods=['POST'])
def validar_admin():

    nombre = request.form['nombre']
    grupo = request.form['grupo']
    password = request.form['password']
    proyecto = request.form['proyecto']

    if (
        nombre == "Kenia"
        and grupo == "402"
        and password == "070408"
        and proyecto == "CECYTOSWEB"
    ):

        return redirect('/panel')

    elif (
        nombre == "Gabriel"
        and grupo == "402"
        and password == "1234"
        and proyecto == "CECYTOSWEB"
    ):

        return redirect('/panel')

    else:
        return render_template('error.html')

# PANEL ADMIN

@app.route('/panel')
def panel():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM usuarios")
    usuarios = cur.fetchall()

    cur.execute("SELECT * FROM informacion")
    informacion = cur.fetchall()

    cur.execute("SELECT * FROM comentarios")
    comentarios = cur.fetchall()

    return render_template(
        'admin_panel.html',
        usuarios=usuarios,
        informacion=informacion,
        comentarios=comentarios
    )

# ELIMINAR USUARIO

@app.route('/eliminar/<int:id>')
def eliminar(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "DELETE FROM usuarios WHERE id=%s",
        (id,)
    )

    mysql.connection.commit()

    return redirect('/panel')


# EDITAR INFORMACION

@app.route('/editar/<int:id>')
def editar(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "SELECT * FROM informacion WHERE id=%s",
        (id,)
    )

    dato = cur.fetchone()

    return render_template(
        'editar.html',
        dato=dato
    )


@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):

    titulo = request.form['titulo']
    descripcion = request.form['descripcion']

    cur = mysql.connection.cursor()

    cur.execute("""
    UPDATE informacion
    SET titulo=%s,
    descripcion=%s
    WHERE id=%s
    """,(titulo,descripcion,id))

    mysql.connection.commit()

    return redirect('/panel')

@app.route('/eliminar_comentario/<int:id>')
def eliminar_comentario(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "DELETE FROM comentarios WHERE id=%s",
        (id,)
    )

    mysql.connection.commit()

    return redirect('/panel')

@app.route('/eliminar_info/<int:id>')
def eliminar_info(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "DELETE FROM informacion WHERE id=%s",
        (id,)
    )

    mysql.connection.commit()

    return redirect('/panel')

if __name__ == '__main__':
    app.run(debug=True)
