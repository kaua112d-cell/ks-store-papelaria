
from datetime import datetime
from .conexao import conectar


def registrar_venda(itens):
    with conectar() as con:
        total = 0
        dados = []

        for produto_id, quantidade in itens.items():
            produto = con.execute("""
                SELECT nome, preco, estoque
                FROM produtos WHERE id = ?
            """, (produto_id,)).fetchone()

            if produto is None:
                raise ValueError("Produto não encontrado.")

            if quantidade <= 0 or produto["estoque"] < quantidade:
                raise ValueError(
                    f"Estoque insuficiente para {produto['nome']}."
                )

            subtotal = produto["preco"] * quantidade
            total += subtotal

            dados.append((
                produto_id,
                quantidade,
                produto["preco"]
            ))

            cursor = con.execute("""
            INSERT INTO vendas (data, total)
            VALUES (?, ?)
        """, (datetime.now().strftime("%d/%m/%Y %H:%M"), total))

        venda_id = cursor.lastrowid

        numero_pedido = f"KS-{datetime.now().strftime('%Y%m%d')}-{venda_id:06d}"

        con.execute("""
            UPDATE vendas
            SET numero_pedido = ?
            WHERE id = ?
        """, (numero_pedido, venda_id))

        for produto_id, quantidade, preco in dados:
            con.execute("""
                INSERT INTO itens_venda
                (venda_id, produto_id, quantidade, preco_unitario)
                VALUES (?, ?, ?, ?)
            """, (venda_id, produto_id, quantidade, preco))

            con.execute("""
                UPDATE produtos
                SET estoque = estoque - ?
                WHERE id = ?
            """, (quantidade, produto_id))

        return {
        "total": total,
        "numero_pedido": numero_pedido
    }


def obter_relatorio_vendas():
    with conectar() as con:
        resultado = con.execute("""
            SELECT
                SUBSTR(data, 1, 10) AS dia,
                SUM(total) AS faturamento,
                COUNT(*) AS quantidade_vendas
            FROM vendas
            GROUP BY SUBSTR(data, 1, 10)
            ORDER BY MIN(id)
        """).fetchall()

        return [dict(r) for r in resultado]
