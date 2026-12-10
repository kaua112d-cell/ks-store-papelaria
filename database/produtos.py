
from .conexao import conectar


def listar_produtos(busca=""):
    with conectar() as con:
        produtos = con.execute("""
            SELECT * FROM produtos
            WHERE nome COLLATE NOCASE LIKE ?
            OR categoria COLLATE NOCASE LIKE ?
            ORDER BY nome
        """, (f"%{busca}%", f"%{busca}%")).fetchall()

        return [dict(p) for p in produtos]


def obter_resumo():
    with conectar() as con:
        total_produtos = con.execute("""
            SELECT COUNT(*) FROM produtos
        """).fetchone()[0]

        total_vendas = con.execute("""
            SELECT COUNT(*) FROM vendas
        """).fetchone()[0]

        faturamento = con.execute("""
            SELECT COALESCE(SUM(total), 0) FROM vendas
        """).fetchone()[0]

        estoque_baixo = con.execute("""
            SELECT COUNT(*) FROM produtos
            WHERE estoque <= 5
        """).fetchone()[0]

        return {
            "produtos": total_produtos,
            "vendas": total_vendas,
            "faturamento": faturamento,
            "estoque_baixo": estoque_baixo
        }


def listar_estoque_baixo():
    with conectar() as con:
        resultado = con.execute("""
            SELECT * FROM produtos
            WHERE estoque <= 5
            ORDER BY estoque ASC
        """).fetchall()

        return [dict(p) for p in resultado]


# CADASTRAR PRODUTO
def cadastrar_produto(nome, categoria, preco, estoque):

    with conectar() as con:

        con.execute("""
            INSERT INTO produtos
            (nome, categoria, preco, estoque)
            VALUES (?, ?, ?, ?)
        """, (nome, categoria, preco, estoque))


# EDITAR PRODUTO
def atualizar_produto(produto_id, nome, categoria, preco, estoque):

    with conectar() as con:

        con.execute("""
            UPDATE produtos
            SET nome = ?,
                categoria = ?,
                preco = ?,
                estoque = ?
            WHERE id = ?
        """, (nome, categoria, preco, estoque, produto_id))



def excluir_produto(produto_id):

    with conectar() as con:

        venda_registrada = con.execute(
            """
            SELECT id
            FROM itens_venda
            WHERE produto_id = ?
            LIMIT 1
            """,
            (produto_id,)
        ).fetchone()

        if venda_registrada:
            raise ValueError(
                "Este produto possui vendas registradas."
            )

        con.execute(
            "DELETE FROM produtos WHERE id = ?",
            (produto_id,)
        )

