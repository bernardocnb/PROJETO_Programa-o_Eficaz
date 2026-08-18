import json
from pathlib import Path

def load_data(filename: str = 'notes.json', data_dir: str = 'static/data'):
    path = Path(data_dir) / filename
    with path.open('r', encoding='utf_8') as file:
        data = json.load(file)
    return data 
def load_template(filename: str = 'index.html'):
    path = Path('static/data/templates') / filename
    with path.open('r', encoding='utf_8') as file:
        template = file.read()
    return template 
def adiciona_nota(nova_nota):
    path = Path('static/data') / 'notes.json'

    notas = load_data('notes.json')
    notas.append(nova_nota)

    with path.open('w', encoding='utf_8') as file:
        json.dump(notas, file)
