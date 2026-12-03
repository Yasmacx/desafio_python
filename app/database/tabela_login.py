#criar uma tabela separada (credenciais_medicos) com os campos id, medico_id, email, senha_hash e criado_em

#relacionar as duas tabelas e usar FOREIGN KEY

import sqlite3

def conectar_db():
    conectar = sqlite3.connect('smartclinic.db')

    conectar.execute("PRAGMA foreign_keys = ON;")
    return conectar

def create_table():
    conectar = conectar_db()
    cursor = conectar.cursor()

    cursor.execute("""
CREATE TABLE IF NOT EXISTS credenciais_medicos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medico_id INTEGER NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    senha_hash TEXT NOT NULL,
    criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (medico_id) REFERENCES medicos(id)
);
    """)

    conectar.commit()  # grava alterações para sempre no banco de dados, igual github
    conectar.close()  # ppara de conectar o banco de dados no arquivo, por contado uso da memoria temporario


if __name__ == "__main__":
    create_table()
    print("Tabela criada com sucesso!")