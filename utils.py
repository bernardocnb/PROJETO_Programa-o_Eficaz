import sqlite3
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Note:
    id: int
    title: str
    content: str
    favorite: bool = False

def cria_banco():
    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS note (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            favorite INTEGER NOT NULL DEFAULT 0
        )
    ''')
    cursor.execute('PRAGMA table_info(note)')
    colunas = [coluna[1] for coluna in cursor.fetchall()]

    if 'favorite' not in colunas:
        cursor.execute('ALTER TABLE note ADD COLUMN favorite INTEGER NOT NULL DEFAULT 0')

    conexao.commit()
    conexao.close()

def load_data():
    cria_banco()

    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()

    cursor.execute('SELECT id, title, content, favorite FROM note ORDER BY favorite DESC, id ASC')
    resultados = cursor.fetchall()

    conexao.close()

    notas = [
        {
            'id': note_id,
            'titulo': title,
            'detalhes': content,
            'favorita': bool(favorite)
        }
        for note_id, title, content, favorite in resultados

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
        'SELECT id, title, content, favorite FROM note WHERE id = ?',
        (note_id,)
    )
    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return Note(id=resultado[0], title=resultado[1], content=resultado[2], favorite=bool(resultado[3]))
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

def alterna_favorita(note_id):
    cria_banco()

    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()

    cursor.execute('''
        UPDATE note
        SET favorite = CASE
            WHEN favorite = 1 THEN 0
            ELSE 1
        END
        WHERE id = ?
    ''', (note_id,))

    conexao.commit()
    conexao.close()