from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('main.html')

@app.route('/exercise1', methods=['GET', 'POST'])
def exercise1():
    result = None
    error = False
    message = None

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        age = request.form.get('age', '').strip()
        tins = request.form.get('tins', '').strip()

        if not name or not age or not tins:
            error = True
            message = "Error: Todos los campos son obligatorios. Por favor, complete el formulario."
        else:
            try:
                age = int(age)
                tins = int(tins)

                if age <= 0 or tins <= 0:
                    error = True
                    message = "Error: La edad y la cantidad de tarros deben ser mayores a cero."
                else:
                    total_without_discount = tins * 9000
                    if 18 <= age <= 30:
                        total_with_discount = int(total_without_discount * 0.85)
                    elif age > 30:
                        total_with_discount = int(total_without_discount * 0.75)
                    else:
                        total_with_discount = total_without_discount

                    result = {
                        'name': name,
                        'total_without_discount': total_without_discount,
                        'total_with_discount': total_with_discount
                    }
            except ValueError:
                error = True
                message = "Error: Edad y tarros de pintura deben ser números enteros."

    return render_template('exercise1.html', result=result, error=error, message=message)

@app.route('/exercise2', methods=['GET', 'POST'])
def exercise2():
    message = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        if username == 'juan' and password == 'admin':
            message = 'Bienvenido administrador {}'.format(username)
        elif username == 'pepe' and password == 'user':
            message = 'Bienvenido usuario {}'.format(username)
        else:
            message = 'Usuario o contraseña incorrectos'
    return render_template('exercise2.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)