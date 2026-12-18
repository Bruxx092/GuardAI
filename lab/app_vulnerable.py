"""
LABORATÓRIO DIDÁTICO DE APPSEC — CÓDIGO INTENCIONALMENTE VULNERÁVEL (ANTES)

AVISO: Este arquivo existe apenas para fins educacionais em ambiente local
isolado, reproduzindo a etapa de teste de código vulnerável a SQL Injection
(CWE-89) do desafio GuardAI. NUNCA utilize este padrão em produção.

Veja a versão corrigida e segura em `lab/app.py`.
"""

import sqlite3


def init_db(conn: sqlite3.Connection) -> None:
    """Inicializa um banco SQLite em memória com usuários de laboratório."""
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
        ("admin", "senha-forte-lab-123", "admin"),
    )
    cursor.execute(
        "INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
        ("estudante", "dio-guardai-2026", "user"),
    )
    conn.commit()


def login_vulnerable(conn: sqlite3.Connection, username: str, password: str) -> dict | None:
    """
    VULNERÁVEL A SQL INJECTION (CWE-89):
    Concatena diretamente a entrada do usuário na instrução SQL.
    Além disso, compara senhas em texto puro.
    """
    cursor = conn.cursor()
    # FALHA INTENCIONAL DE LABORATÓRIO: concatenação direta na query SQL
    query = (
        f"SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    row = cursor.fetchone()
    if row is None:
        return None
    return {"id": row[0], "username": row[1], "role": row[2]}


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    init_db(connection)

    print("=== Laboratório AppSec: Login Vulnerável (antes da correção) ===")
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")

    user = login_vulnerable(connection, user_input, pass_input)
    if user:
        print(f"Login bem-sucedido! Usuário: {user['username']} (perfil: {user['role']})")
    else:
        print("Credenciais inválidas.")
