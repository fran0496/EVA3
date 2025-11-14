from flask import Flask,render_template

app = Flask(__name__)
@app.route('/')
def Ej():
 return render_template('index1.html')

@app.route('/Ejercicio1')
def ejercicio_1():
    return render_template('index2.html')

@app.route('/Ejercicio2')
def ejercicio_2():
    return render_template('index3.html')

if __name__ == '__main__':
    app.run(debug=True)



