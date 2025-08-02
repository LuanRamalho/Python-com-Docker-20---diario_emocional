import sqlite3

def init_db():
    conn = sqlite3.connect("diario.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS entradas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT,
            texto TEXT,
            emocao TEXT
        )
    """)
    conn.commit()
    conn.close()

def salvar_entrada(data, texto, emocao):
    conn = sqlite3.connect("diario.db")
    c = conn.cursor()
    c.execute("INSERT INTO entradas (data, texto, emocao) VALUES (?, ?, ?)", (data, texto, emocao))
    conn.commit()
    conn.close()

def obter_entradas():
    conn = sqlite3.connect("diario.db")
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM entradas ORDER BY id DESC")
    entradas = c.fetchall()
    conn.close()
    return entradas

def obter_entrada_por_id(entrada_id):
    conn = sqlite3.connect("diario.db")
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM entradas WHERE id = ?", (entrada_id,))
    entrada = c.fetchone()
    conn.close()
    return entrada

def atualizar_entrada(entrada_id, texto, emocao):
    conn = sqlite3.connect("diario.db")
    c = conn.cursor()
    c.execute("UPDATE entradas SET texto = ?, emocao = ? WHERE id = ?", (texto, emocao, entrada_id))
    conn.commit()
    conn.close()

def deletar_entrada(entrada_id):
    conn = sqlite3.connect("diario.db")
    c = conn.cursor()
    c.execute("DELETE FROM entradas WHERE id = ?", (entrada_id,))
    conn.commit()
    conn.close()
