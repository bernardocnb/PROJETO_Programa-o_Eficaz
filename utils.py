import sqlite3
from pathlib import Path

def cria_banco():
    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS note (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    ''')
    conexao.commit()
    conexao.close()

def load_data():
    cria_banco()

    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()

    cursor.execute('SELECT id, title, content FROM note')
    resultados = cursor.fetchall()

    conexao.close()

    notas = [
        {
            'id': note_id,
            'titulo': title,
            'detalhes': content
        }
        for note_id, title, content in resultados

    ]

    return notas

def load_template(filename: str = 'index.html'):
    path = Path('static/data/templates') / filename
    with path.open('r', encoding='utf_8') as file:
        template = file.read()
    return template 

def adiciona_nota(nova_nota):
    cria_banco()
    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()

    cursor.execute('INSERT INTO note (title, content) VALUES (?, ?)', (nova_nota['titulo'], nova_nota['detalhes']))

    conexao.commit()
    conexao.close()

def apaga_nota(note_id):
    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()

    cursor.execute(
        'DELETE FROM note WHERE id = ?',
        (note_id,)
    )

    conexao.commit()
    conexao.close()