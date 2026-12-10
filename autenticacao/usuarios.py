
import sqlite3
import hashlib
import secrets

from database.conexao import conectar


def criar_tabela_usuarios():

    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                senha_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                tipo TEXT NOT NULL DEFAULT 'cliente'
            )
        """)


def gerar_senha(senha):

    salt = secrets.token_hex(16)

    senha_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode(),
        salt.encode(),
        200000
    ).hex()

    return senha_hash, salt


def verificar_senha(senha, senha_hash, salt):

    resultado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode(),
        salt.encode(),
        200000
    ).hex()

    return secrets.compare_digest(resultado, senha_hash)


def cadastrar_cliente(nome, email, senha):

    nome = nome.strip()
    email = email.strip().lower()

    if not nome or not email or not senha:
        raise ValueError("Preencha todos os campos.")

    if len(senha) < 6:
        raise ValueError("A senha precisa ter pelo menos 6 caracteres.")

    senha_hash, salt = gerar_senha(senha)

    try:
        with conectar() as conn:
            conn.execute("""
                INSERT INTO usuarios
                (nome, email, senha_hash, salt, tipo)
                VALUES (?, ?, ?, ?, 'cliente')
            """, (nome, email, senha_hash, salt))

        return True

    except sqlite3.IntegrityError:
        raise ValueError("Este e-mail já está cadastrado.")


def fazer_login(email, senha):

    email = email.strip().lower()

    with conectar() as conn:

        usuario = conn.execute("""
            SELECT id, nome, email, senha_hash, salt, tipo
            FROM usuarios
            WHERE email = ?
        """, (email,)).fetchone()

    if usuario is None:
        return None

    if verificar_senha(senha, usuario[3], usuario[4]):

        return {
            "id": usuario[0],
            "nome": usuario[1],
            "email": usuario[2],
            "tipo": usuario[5],
        }

    return None

def criar_administrador(nome, email, senha):

    nome = nome.strip()
    email = email.strip().lower()

    if not nome or not email or not senha:
        raise ValueError("Preencha todos os campos.")

    senha_hash, salt = gerar_senha(senha)

    with conectar() as conn:

        existente = conn.execute(
            "SELECT id FROM usuarios WHERE email = ?",
            (email,)
        ).fetchone()

        if existente:
            raise ValueError("Este e-mail já está cadastrado.")

        conn.execute("""
            INSERT INTO usuarios
            (nome, email, senha_hash, salt, tipo)
            VALUES (?, ?, ?, ?, 'admin')
        """, (nome, email, senha_hash, salt))
