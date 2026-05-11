from flask import Flask, render_template, request

app = Flask(__name__)


# MENU PRINCIPAL
@app.route('/')
def index():
    return render_template('index.html')


# EJERCICIO 1
@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')


@app.route('/resultado1', methods=['POST'])
def resultado1():

    nota1 = int(request.form['nota1'])
    nota2 = int(request.form['nota2'])
    nota3 = int(request.form['nota3'])
    asistencia = int(request.form['asistencia'])

    promedio = (nota1 + nota2 + nota3) / 3

    if promedio >= 40 and asistencia >= 75:
        estado = "APROBADO"
    else:
        estado = "REPROBADO"

    return render_template(
        'resultado1.html',
        promedio=promedio,
        estado=estado
    )


# EJERCICIO 2
@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')


@app.route('/resultado2', methods=['POST'])
def resultado2():

    nombre1 = request.form['nombre1']
    nombre2 = request.form['nombre2']
    nombre3 = request.form['nombre3']

    nombres = [nombre1, nombre2, nombre3]

    nombre_largo = max(nombres, key=len)

    cantidad = len(nombre_largo)

    return render_template(
        'resultado2.html',
        nombre=nombre_largo,
        cantidad=cantidad
    )


if __name__ == '__main__':
    app.run(debug=True)