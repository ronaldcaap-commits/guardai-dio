"""Busca local de perfil fictício. Não autentica nem armazena senhas."""
import sqlite3

def laboratorio():
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE perfis (nome TEXT UNIQUE, setor TEXT)')
    db.executemany('INSERT INTO perfis VALUES (?, ?)',
                   [('Ana', 'Suporte'), ("D’Ávila", 'Redes'), ("O'Neil", 'TI')])
    return db

def setor(db, nome):
    row = db.execute('SELECT setor FROM perfis WHERE nome = ?', (nome,)).fetchone()
    return row[0] if row else None

if __name__ == '__main__':
    db = laboratorio()
    try:
        print(setor(db, "O'Neil"))
    finally:
        db.close()
