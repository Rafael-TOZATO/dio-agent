"""Demonstração local de autenticação SQLite para estudo de AppSec.

O banco é criado em memória e não há servidor de rede nem persistência de dados.
Use a função secure_login como referência para consultas SQL com entrada externa.
"""

import sqlite3


def create_demo_database():
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT PRIMARY KEY, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("aluno", "dio-lab"),
    )
    return connection


def vulnerable_login(connection, username, password):
    query = (
        "SELECT 1 FROM users "
        "WHERE username = '" + username + "' AND password = '" + password + "' "
        "LIMIT 1"
    )
    return connection.execute(query).fetchone() is not None


def secure_login(connection, username, password):
    row = connection.execute(
        "SELECT 1 FROM users WHERE username = ? AND password = ? LIMIT 1",
        (username, password),
    ).fetchone()
    return row is not None


def main():
    connection = create_demo_database()
    try:
        cases = (
            ("credenciais válidas", "aluno", "dio-lab"),
            ("senha incorreta", "aluno", "senha-incorreta"),
        )
        for label, username, password in cases:
            vulnerable_result = vulnerable_login(connection, username, password)
            secure_result = secure_login(connection, username, password)
            print(f"{label}: vulnerável={vulnerable_result}, corrigida={secure_result}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
