from flask import Flask, render_template_string, request, redirect
import views


app = Flask(__name__)

app.static_folder = 'static'

@app.route('/submit', methods=['POST'])
def submit_form():
    titulo = request.form.get('titulo')
    detalhes = request.form.get('detalhes')

    views.submit(titulo, detalhes)
    return redirect('/')

@app.route('/')
def index():

    return views.index()


if __name__ == '__main__':
    app.run(debug=True)