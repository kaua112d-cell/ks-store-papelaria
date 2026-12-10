
from database.conexao import conectar

con = conectar()

print("===== PRODUTOS =====")

produtos = con.execute(
    "SELECT * FROM produtos"
).fetchall()

for produto in produtos:
    print(dict(produto))


print("\n===== VENDAS =====")

vendas = con.execute(
    "SELECT * FROM vendas"
).fetchall()

for venda in vendas:
    print(dict(venda))


print("\n===== ITENS DAS VENDAS =====")

itens = con.execute(
    "SELECT * FROM itens_venda"
).fetchall()

for item in itens:
    print(dict(item))


con.close()
print("\nTESTE FINALIZADO!")
