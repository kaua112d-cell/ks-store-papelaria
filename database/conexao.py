
import sqlite3
from pathlib import Path

# Caminho do banco de dados
PASTA = Path(__file__).parent
DB_PATH = PASTA / "papelaria.db"


def conectar():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def criar_banco():
    with conectar() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                categoria TEXT NOT NULL,
                preco REAL NOT NULL,
                estoque INTEGER NOT NULL DEFAULT 0
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS vendas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero_pedido TEXT,
                data TEXT NOT NULL,
                total REAL NOT NULL
            )
        """)

        # Verificar se a coluna já existe
        colunas = [
            coluna["name"]
            for coluna in con.execute(
                "PRAGMA table_info(vendas)"
            ).fetchall()
        ]

        # Adicionar coluna em bancos antigos
        if "numero_pedido" not in colunas:
            con.execute("""
                ALTER TABLE vendas
                ADD COLUMN numero_pedido TEXT
            """)

        # Identificar vendas antigas
        con.execute("""
            UPDATE vendas
            SET numero_pedido = 'KS-ANTIGO-' || printf('%06d', id)
            WHERE numero_pedido IS NULL
        """)

        # Garantir que cada pedido tenha um código exclusivo
        con.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_vendas_numero_pedido
            ON vendas(numero_pedido)
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS itens_venda (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                venda_id INTEGER NOT NULL,
                produto_id INTEGER NOT NULL,
                quantidade INTEGER NOT NULL,
                preco_unitario REAL NOT NULL,
                FOREIGN KEY (venda_id) REFERENCES vendas(id),
                FOREIGN KEY (produto_id) REFERENCES produtos(id)
            )
        """)

        quantidade = con.execute(
            "SELECT COUNT(*) FROM produtos"
        ).fetchone()[0]

        if quantidade == 0:
            produtos = [
                ("Caderno 10 Matérias", "Cadernos", 25.00, 20),
                ("Caneta Azul", "Escrita", 1.50, 100),
                ("Lápis de Cor", "Escolar", 12.00, 30),
                ("Borracha Branca", "Escolar", 1.00, 50),
                ("Apontador", "Escolar", 2.00, 40),
                ("Cola Branca", "Materiais", 4.50, 25),
                ("Tesoura Escolar", "Materiais", 6.00, 15),
                ("Papel A4 - Pacote", "Papelaria", 25.00, 30),
            ]

            con.executemany("""
                INSERT INTO produtos
                (nome, categoria, preco, estoque)
                VALUES (?, ?, ?, ?)
            """, produtos)
