import sqlite3
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Note:
    id: int
    title: str
    content: str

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
def busca_nota(note_id):
    cria_banco()

    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()

    cursor.execute(
        'SELECT id, title, content FROM note WHERE id = ?',
        (note_id,)
    )
    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return Note(id=resultado[0], title=resultado[1], content=resultado[2])
    return None

def atualiza_nota(note_id, titulo, detalhes):
    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()

    cursor.execute(
        '''
        UPDATE note
        SET title = ?, content = ?
        WHERE id = ?
        ''',
        (titulo, detalhes, note_id)
    )

    conexao.commit()
    conexao.close()