from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = 'clave_secreta'  # Necesaria para usar flash

# Conexión a la base de datos
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="autoservicio"
)
cursor = db.cursor()

# Ruta principal
@app.route('/')
def index():
    return render_template('index.html')


# 🚗 AUTOMOVILES CRUD

@app.route('/automoviles')
def automoviles():
    cursor.execute("SELECT * FROM Automoviles")
    automoviles = cursor.fetchall()
    return render_template('automoviles.html', automoviles=automoviles)


@app.route('/agregar_automovil', methods=['POST'])
def agregar_automovil():
    marca = request.form['marca']
    modelo = request.form['modelo']
    año = request.form['año']
    placa = request.form['placa']
    propietario_id = request.form['propietario']
    cursor.execute("""
        INSERT INTO Automoviles (Marca, Modelo, Año, Placa, PropietarioID)
        VALUES (%s, %s, %s, %s, %s)
    """, (marca, modelo, año, placa, propietario_id))
    db.commit()
    return redirect('/automoviles')


@app.route('/editar_automovil/<int:id>', methods=['GET', 'POST'])
def editar_automovil(id):
    if request.method == 'POST':
        marca = request.form['marca']
        modelo = request.form['modelo']
        año = request.form['año']
        placa = request.form['placa']
        propietario_id = request.form['propietario']
        cursor.execute("""
            UPDATE Automoviles
            SET Marca=%s, Modelo=%s, Año=%s, Placa=%s, PropietarioID=%s
            WHERE AutomovilID=%s
        """, (marca, modelo, año, placa, propietario_id, id))
        db.commit()
        return redirect('/automoviles')

    cursor.execute("SELECT * FROM Automoviles WHERE AutomovilID = %s", (id,))
    automovil = cursor.fetchone()
    cursor.execute("SELECT * FROM Propietarios")
    propietarios = cursor.fetchall()
    return render_template('editar_automovil.html', automovil=automovil, propietarios=propietarios)


@app.route('/eliminar_automovil/<int:id>')
def eliminar_automovil(id):
    try:
        # Primero eliminar los arreglos relacionados
        cursor.execute("DELETE FROM Arreglos WHERE AutomovilID = %s", (id,))
        # Luego eliminar el automóvil
        cursor.execute("DELETE FROM Automoviles WHERE AutomovilID = %s", (id,))
        db.commit()
    except mysql.connector.IntegrityError:
        flash("❌ No se puede eliminar el automóvil porque tiene arreglos registrados.")
    return redirect('/automoviles')

# *Propietarios CRUD*

@app.route('/propietarios')
def propietarios():
    cursor.execute("SELECT * FROM Propietarios")
    propietarios = cursor.fetchall()
    return render_template('propietarios.html', propietarios=propietarios)

@app.route('/agregar_propietarios', methods=['POST'])
def agregar_propietarios():
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    correo = request.form['correo']
    #propietario_id= request.form ['propietario']
    cursor.execute("INSERT INTO Propietarios (Nombre, Telefono, Correo) VALUES (%s, %s, %s)", 
               (nombre, telefono, correo))

    db.commit()
    return redirect('/propietarios')

@app.route('/editar_propietarios/<int:id>', methods=['GET', 'POST'])
def editar_propietarios(id):
    if request.method == 'POST':
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        correo = request.form['correo']

        cursor.execute("""
            UPDATE Propietarios 
            SET Nombre = %s, Telefono = %s, Correo = %s 
            WHERE PropietarioID = %s
        """, (nombre, telefono, correo, id))
        db.commit()
        return redirect('/propietarios')
    
    # GET: mostrar formulario con datos actuales
    cursor.execute("SELECT * FROM Propietarios WHERE PropietarioID = %s", (id,))
    propietario = cursor.fetchone()
    return render_template('editar_propietarios.html', propietario=propietario)


    

@app.route('/eliminar_propietarios/<int:id>')
def eliminar_propietarios(id):
    try:
        cursor.execute("DELETE FROM Propietarios WHERE PropietarioID = %s", (id,))
        db.commit()
    except mysql.connector.IntegrityError:
        flash("❌ No se puede eliminar el propietario porque tiene automóviles registrados.")
    return redirect('/propietarios')


# *Arreglos CRUD*

@app.route('/arreglos')
def arreglos():
    cursor.execute("""
        SELECT A.ArregloID, AU.Placa, M.Nombre, A.Fecha, A.Descripcion, A.Costo
        FROM Arreglos A
        JOIN Automoviles AU ON A.AutomovilID = AU.AutomovilID
        JOIN Mecanicos M ON A.MecanicoID = M.MecanicoID
    """)
    arreglos = cursor.fetchall()

    cursor.execute("SELECT AutomovilID, Placa FROM Automoviles")
    automoviles = cursor.fetchall()

    cursor.execute("SELECT MecanicoID, Nombre FROM Mecanicos")
    mecanicos = cursor.fetchall()

    return render_template('arreglos.html', arreglos=arreglos, automoviles=automoviles, mecanicos=mecanicos)


@app.route('/agregar_arreglo', methods=['POST'])
def agregar_arreglo():
    automovil_id = request.form['automovil']
    mecanico_id = request.form['mecanico']
    fecha = request.form['fecha']
    descripcion = request.form['descripcion']
    costo = request.form['costo']

    cursor.execute("""
        INSERT INTO Arreglos (AutomovilID, MecanicoID, Fecha, Descripcion, Costo)
        VALUES (%s, %s, %s, %s, %s)
    """, (automovil_id, mecanico_id, fecha, descripcion, costo))
    db.commit()
    return redirect('/arreglos')


@app.route('/editar_arreglo/<int:id>', methods=['GET', 'POST'])
def editar_arreglo(id):
    if request.method == 'POST':
        automovil_id = request.form['automovil']
        mecanico_id = request.form['mecanico']
        fecha = request.form['fecha']
        descripcion = request.form['descripcion']
        costo = request.form['costo']

        cursor.execute("""
            UPDATE Arreglos
            SET AutomovilID=%s, MecanicoID=%s, Fecha=%s, Descripcion=%s, Costo=%s
            WHERE ArregloID=%s
        """, (automovil_id, mecanico_id, fecha, descripcion, costo, id))
        db.commit()
        return redirect('/arreglos')

    cursor.execute("SELECT * FROM Arreglos WHERE ArregloID = %s", (id,))
    arreglo = cursor.fetchone()

    cursor.execute("SELECT AutomovilID, Placa FROM Automoviles")
    automoviles = cursor.fetchall()

    cursor.execute("SELECT MecanicoID, Nombre FROM Mecanicos")
    mecanicos = cursor.fetchall()

    return render_template('editar_arreglo.html', arreglo=arreglo, automoviles=automoviles, mecanicos=mecanicos)


@app.route('/eliminar_arreglo/<int:id>')
def eliminar_arreglo(id):
    cursor.execute("DELETE FROM Arreglos WHERE ArregloID = %s", (id,))
    db.commit()
    return redirect('/arreglos')

# *Mecánicos CRUD*

@app.route('/mecanicos')
def mecanicos():
    cursor.execute("SELECT * FROM Mecanicos")
    mecanicos = cursor.fetchall()
    return render_template('mecanicos.html', mecanicos=mecanicos)


@app.route('/agregar_mecanico', methods=['POST'])
def agregar_mecanico():
    nombre = request.form['nombre']
    especialidad = request.form['especialidad']
    telefono = request.form['telefono']
    cursor.execute("""
        INSERT INTO Mecanicos (Nombre, Especialidad, Telefono)
        VALUES (%s, %s, %s)
    """, (nombre, especialidad, telefono))
    db.commit()
    return redirect('/mecanicos')


@app.route('/editar_mecanico/<int:id>', methods=['GET', 'POST'])
def editar_mecanico(id):
    if request.method == 'POST':
        nombre = request.form['nombre']
        especialidad = request.form['especialidad']
        telefono = request.form['telefono']
        cursor.execute("""
            UPDATE Mecanicos
            SET Nombre=%s, Especialidad=%s, Telefono=%s
            WHERE MecanicoID=%s
        """, (nombre, especialidad, telefono, id))
        db.commit()
        return redirect('/mecanicos')

    cursor.execute("SELECT * FROM Mecanicos WHERE MecanicoID = %s", (id,))
    mecanico = cursor.fetchone()
    return render_template('editar_mecanico.html', mecanico=mecanico)


@app.route('/eliminar_mecanico/<int:id>')
def eliminar_mecanico(id):
    try:
        cursor.execute("DELETE FROM Mecanicos WHERE MecanicoID = %s", (id,))
        db.commit()
    except mysql.connector.IntegrityError:
        flash("❌ No se puede eliminar el mecánico porque tiene arreglos registrados.")
    return redirect('/mecanicos')




if __name__ == '__main__':
    app.run(debug=True)
