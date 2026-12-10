from database.conexao import conectar

with conectar() as con:

    tabelas = con.execute("""
        SELECT name FROM sqlite_master
        WHERE type = 'table'
    """).fetchall()

    for tabela in tabelas:

        nome = tabela["name"]

        print("\n" + "=" * 40)
        print("TABELA:", nome)
        print("=" * 40)

        registros = con.execute(
            f"SELECT * FROM {nome}"
        ).fetchall()

        for registro in registros:
            print(dict(registro))