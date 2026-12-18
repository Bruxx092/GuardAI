"""
LABORATÓRIO DIDÁTICO DE APPSEC — CÓDIGO CORRIGIDO E VALIDADO (DEPOIS)

Mitigações aplicadas após análise com o GuardAI:
1. Consulta parametrizada (Prepared Statement com `?`), eliminando SQL Injection (CWE-89).
2. Armazenamento de senhas com hash forte (`hashlib.scrypt`) + salt aleatório por usuário.
3. Comparação de hash em tempo constante (`hmac.compare_digest`).
4. Validação básica de tipo e tamanho das entradas no servidor.
"""

import hashlib
import hmac
import os
import sqlite3

MAX_USERNAME_LEN = 64
MAX_PASSWORD_LEN = 128


def hash_password(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    """Gera (salt, hash) usando scrypt da biblioteca padrão do Python."""
    if salt is None:
        salt = os.urandom(16)
    derived = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
        dklen=32,
    )
    return salt, derived


def verify_password(password: str, salt: bytes, expected_hash: bytes) -> bool:
    """Verifica senha com comparação em tempo constante."""
    _, candidate_hash = hash_password(password, salt=salt)
    return hmac.compare_digest(candidate_hash, expected_hash)


def init_db(conn: sqlite3.Connection) -> None:
    """Inicializa banco SQLite em memória com senhas armazenadas com hash + salt."""
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            role TEXT NOT NULL
        )
        """
    )

    seed_users = [
        ("admin", "senha-forte-lab-123", "admin"),
        ("estudante", "dio-guardai-2026", "user"),
    ]
    for username, plain_password, role in seed_users:
        salt, pw_hash = hash_password(plain_password)
        cursor.execute(
            """
            INSERT OR IGNORE INTO users (username, password_salt, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (username, salt, pw_hash, role),
        )
    conn.commit()


def login_secure(conn: sqlite3.Connection, username: str, password: str) -> dict | None:
    """
    Autenticação segura:
    - Valida formato/tamanho das entradas.
    - Usa consulta parametrizada (`?`), separando completamente código SQL de dados.
    - Valida a senha via hash scrypt + comparação em tempo constante.
    """
    if not isinstance(username, str) or not isinstance(password, str):
        return None
    username = username.strip()
    if not username or not password:
        return None
    if len(username) > MAX_USERNAME_LEN or len(password) > MAX_PASSWORD_LEN:
        return None

    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, password_salt, password_hash, role FROM users WHERE username = ?",
        (username,),
    )
    row = cursor.fetchone()
    if row is None:
        return None

    user_id, db_username, salt, expected_hash, role = row
    if not verify_password(password, salt, expected_hash):
        return None

    return {"id": user_id, "username": db_username, "role": role}


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    init_db(connection)

    print("=== Laboratório AppSec: Login Seguro (após correção) ===")
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")

    user = login_secure(connection, user_input, pass_input)
    if user:
        print(f"Login bem-sucedido! Usuário: {user['username']} (perfil: {user['role']})")
    else:
        print("Credenciais inválidas.")
