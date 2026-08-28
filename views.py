from utils import load_data, load_template, adiciona_nota, apaga_nota
from flask import render_template_string

def index():
    note_template = load_template('components/note.html')

    cores = ['amarelo', 'azul', 'rosa','verde','laranja']

    notes_li = [
        note_template.format(id=dados['id'],title=dados['titulo'], details=dados['detalhes'],color=cores[i%len(cores)]
                             )
        for i, dados in enumerate(load_data())
    ]
    notes = '\n'.join(notes_li)

    response = load_template('index.html')      
    return render_template_string(response, notes=notes)

def submit(titulo, detalhes):
    params = {'titulo': titulo, 'detalhes': detalhes}
    adiciona_nota(params)
    return params

def delete(note_id):
    apaga_nota(note_id)