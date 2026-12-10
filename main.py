import flet as ft

from database import (
    criar_banco,
    listar_produtos,
    registrar_venda,
)
from database.produtos import (
    obter_resumo,
    listar_estoque_baixo,
    cadastrar_produto,
    atualizar_produto,
    excluir_produto,
)
from telas.dashboard import criar_cabecalho

from autenticacao import criar_tabela_usuarios

from autenticacao.telas import (
    criar_tela_inicial,
    criar_tela_login,
    criar_tela_cadastro,
    criar_tela_admin,
)


def main(page: ft.Page):

    # CONFIGURAÇÕES DA JANELA
    page.title = "KS Store | Papelaria Virtual"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#A9BFDF"
    page.padding = 20
    

    # VARIÁVEIS
    carrinho = {}
    termo_busca = ""
    mensagem = ""
    carrinho_aberto = False
    atualizar_carrinho_ui = None
    categoria_selecionada = "Todos"

    # CONTROLE DE AUTENTICAÇÃO
    usuario_logado = None

        # TELA INICIAL DE ACESSO
    def mostrar_inicio():

        page.clean()

        page.add(
        criar_tela_inicial(
        abrir_login_cliente,
        abrir_login_admin,
        entrar_visitante,
    )

        )


    # LOGIN DO CLIENTE
    def abrir_login_cliente():

        page.clean()

        page.add(
            criar_tela_login(
                ao_entrar,
                abrir_cadastro,
                mostrar_inicio,
            )
        )
       # ENTRAR COMO VISITANTE
    def entrar_visitante(e=None):

            nonlocal usuario_logado

            usuario_logado = None

            montar_tela()

    

    # CADASTRO DO CLIENTE
    def abrir_cadastro():

        page.clean()

        page.add(
            criar_tela_cadastro(
                ao_entrar,
                abrir_login_cliente,
            )
        )


    # LOGIN DO ADMINISTRADOR
    def abrir_login_admin():

            page.clean()

            page.add(
                criar_tela_admin(
                    ao_entrar,
                    mostrar_inicio,
                )
            )


        # APÓS O LOGIN
        
        # APÓS O LOGIN
    def ao_entrar(usuario):

            nonlocal usuario_logado

            usuario_logado = usuario

            if usuario["tipo"] == "cliente":
                montar_tela()

            elif usuario["tipo"] == "admin":
                mostrar_painel_admin(usuario)
                


    
    # PAINEL ADMINISTRATIVO
    def mostrar_painel_admin(usuario):
        
        page.clean()
        
   
        # BUSCAR INFORMAÇÕES DO BANCO
        resumo = obter_resumo()

        # CRIAR CARTÕES
        def criar_cartao(titulo, valor, icone, cor):

            return ft.Container(
                content=ft.Column(
                    [
                        ft.Icon(
                            icone,
                            size=30,
                            color=cor,
                        ),

                        ft.Text(
                            titulo,
                            size=14,
                            color="#666666",
                        ),

                        ft.Text(
                            valor,
                            size=24,
                            weight=ft.FontWeight.BOLD,
                            color=cor,
                        ),
                    ],
                    spacing=8,
                ),
                bgcolor="#FFFFFF",
                padding=20,
                border_radius=15,
                width=220,
            )

        # CARTÕES DO PAINEL
        cartoes = ft.Row(
            [
                criar_cartao(
                    "Faturamento total",
                    f"R$ {resumo['faturamento']:.2f}",
                    ft.Icons.ACCOUNT_BALANCE_WALLET,
                    "#061B36",
                ),

                criar_cartao(
                    "Vendas realizadas",
                    str(resumo["vendas"]),
                    ft.Icons.SHOPPING_CART,
                    "#16A34A",
                ),

                criar_cartao(
                    "Produtos cadastrados",
                    str(resumo["produtos"]),
                    ft.Icons.INVENTORY_2,
                    "#EA580C",
                ),

                criar_cartao(
                    "Estoque baixo",
                    str(resumo["estoque_baixo"]),
                    ft.Icons.WARNING_AMBER,
                    "#DC2626",
                ),
            ],
            wrap=True,
            spacing=15,
            run_spacing=15,
        )

        page.add(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "KS STORE",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color="#061B36"
                        ),

                        ft.Text(
                            "Painel Administrativo",
                            size=22,
                            weight=ft.FontWeight.BOLD,
                        ),

                        ft.Text(
                            f"Bem-vindo, {usuario['nome']}!"
                        ),

                        ft.Divider(),

                        ft.Text(
                            "Visão geral da papelaria",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                        ),

                        cartoes,

                        ft.Divider(),

                        ft.Text(
                            "Gerenciamento de estoque",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                        ),

                        ft.Button(
                            "Ver estoque baixo",
                            icon=ft.Icons.WARNING_AMBER,
                            on_click=lambda e: mostrar_estoque_baixo(usuario),
                        ),
                        ft.Button(
                            "Gerenciar produtos",
                            icon=ft.Icons.INVENTORY_2,
                            on_click=lambda e: mostrar_gerenciar_produtos(usuario),
                        ),

                        ft.Divider(),

                        ft.TextButton(
                            "Sair da conta",
                            icon=ft.Icons.LOGOUT,
                            on_click=lambda e: sair_da_conta(),
                        ),
                    ],
                    spacing=18,
                    scroll=ft.ScrollMode.AUTO,
                ),
                expand=True,
                padding=20,
                bgcolor="#F3F4F8",
            )
        )

    
    # VISUALIZAR ESTOQUE BAIXO
    def mostrar_estoque_baixo(usuario):

        page.clean()

        produtos = listar_estoque_baixo()

        linhas = []

        for produto in produtos:

            linhas.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(
                                        produto["nome"],
                                        weight=ft.FontWeight.BOLD,
                                        size=15,
                                    ),

                                    ft.Text(
                                        produto["categoria"],
                                        size=12,
                                        color="#777777",
                                    ),
                                ],
                                expand=True,
                                spacing=4,
                            ),

                            ft.Container(
                                content=ft.Text(
                                    f"{produto['estoque']} un.",
                                    color="#DC2626",
                                    weight=ft.FontWeight.BOLD,
                                ),
                                bgcolor="#FEE2E2",
                                padding=10,
                                border_radius=8,
                            ),
                        ],
                    ),
                    bgcolor="#FFFFFF",
                    padding=15,
                    border_radius=10,
                )
            )

        if not linhas:
            linhas.append(
                ft.Text(
                    "Nenhum produto com estoque baixo!",
                    color="#15803D",
                    weight=ft.FontWeight.BOLD,
                )
            )

        page.add(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "Controle de estoque",
                            size=25,
                            weight=ft.FontWeight.BOLD,
                            color="#061B36",
                        ),

                        ft.Text(
                            "Produtos com 5 unidades ou menos"
                        ),

                        ft.Divider(),

                        *linhas,

                        ft.Button(
                            "Voltar ao painel",
                            icon=ft.Icons.ARROW_BACK,
                            on_click=lambda e: mostrar_painel_admin(usuario),
                        ),
                    ],
                    spacing=15,
                    scroll=ft.ScrollMode.AUTO,
                ),
                padding=20,
                expand=True,
                bgcolor="#F2F5FA",
            )
        )

    # GERENCIAR PRODUTOS
    def mostrar_gerenciar_produtos(usuario):

        page.clean()

        produtos = listar_produtos()

        linhas = []

        for produto in produtos:

            linhas.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(
                                        produto["nome"],
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Text(
                                        produto["categoria"],
                                        size=12,
                                        color="#777777",
                                    ),
                                    ft.Text(
                                        f"R$ {produto['preco']:.2f} | Estoque: {produto['estoque']}"
                                    ),
                                ],
                                expand=True,
                            ),

                            ft.IconButton(
                                icon=ft.Icons.EDIT,
                                tooltip="Editar",
                                on_click=lambda e, p=produto: abrir_formulario_produto(usuario, p),
                            ),

                            ft.IconButton(
                                icon=ft.Icons.DELETE,
                                tooltip="Excluir",
                                icon_color="#DC2626",
                                on_click=lambda e, p=produto: confirmar_exclusao(usuario, p),
                            ),
                        ]
                    ),
                    bgcolor="#FFFFFF",
                    padding=12,
                    border_radius=10,
                )
            )

        if not linhas:
            linhas.append(ft.Text("Nenhum produto cadastrado."))

        page.add(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "Gerenciar produtos",
                            size=25,
                            weight=ft.FontWeight.BOLD,
                            color="#061B36",
                        ),

                        ft.Button(
                            "Cadastrar produto",
                            icon=ft.Icons.ADD,
                            on_click=lambda e: abrir_formulario_produto(usuario),
                        ),

                        ft.Divider(),

                        *linhas,

                        ft.Button(
                            "Voltar ao painel",
                            icon=ft.Icons.ARROW_BACK,
                            on_click=lambda e: mostrar_painel_admin(usuario),
                        ),
                    ],
                    spacing=15,
                    scroll=ft.ScrollMode.AUTO,
                ),
                padding=20,
                expand=True,
                bgcolor="#F3F4F8",
            )
        )


    
    # FORMULÁRIO PARA CADASTRAR OU EDITAR PRODUTO
    def abrir_formulario_produto(usuario, produto=None):

        page.clean()

        titulo = "Editar produto" if produto else "Cadastrar produto"

        campo_nome = ft.TextField(
            label="Nome do produto",
            value=produto["nome"] if produto else "",
        )

        # BUSCAR CATEGORIAS EXISTENTES
        categorias = sorted(
            {
                p["categoria"].strip()
                for p in listar_produtos()
                if p["categoria"].strip()
            },
            key=str.lower,
        )

        opcoes_categoria = [
            ft.dropdown.Option(categoria)
            for categoria in categorias
        ]

        opcoes_categoria.append(
            ft.dropdown.Option(
                key="__nova__",
                text="➕ Nova categoria",
            )
        )

        campo_categoria = ft.Dropdown(
            label="Categoria",
            options=opcoes_categoria,
            value=produto["categoria"] if produto else None,
        )

        campo_nova_categoria = ft.TextField(
    label="Digite o nome da nova categoria",
    visible=True,
    read_only=False,
    disabled=False,
    autofocus=False,
)


                # MOSTRAR CAMPO DE NOVA CATEGORIA
        def selecionar_categoria(e):

            if campo_categoria.value == "__nova__":

                campo_nova_categoria.read_only = False
                campo_nova_categoria.focus()

            else:

                campo_nova_categoria.read_only = True
                campo_nova_categoria.value = ""

            page.update()

        campo_categoria.on_change = selecionar_categoria

        campo_preco = ft.TextField(
            label="Preço",
            value=str(produto["preco"]) if produto else "",
            keyboard_type=ft.KeyboardType.NUMBER,
        )

        campo_estoque = ft.TextField(
            label="Quantidade em estoque",
            value=str(produto["estoque"]) if produto else "",
            keyboard_type=ft.KeyboardType.NUMBER,
        )

        mensagem = ft.Text(color=ft.Colors.RED)

        # SALVAR PRODUTO
        def salvar(e):

            try:

                nome = campo_nome.value.strip()

                if campo_categoria.value == "__nova__":
                    categoria = campo_nova_categoria.value.strip()
                else:
                    categoria = (
                        campo_categoria.value.strip()
                        if campo_categoria.value else ""
                    )

                if not nome or not categoria:
                    mensagem.value = "Preencha o nome e a categoria."
                    page.update()
                    return

                preco = float(
                    (campo_preco.value or "").replace(",", ".")
                )

                estoque = int(campo_estoque.value or "")

                if preco < 0 or estoque < 0:
                    mensagem.value = "Valores não podem ser negativos."
                    page.update()
                    return

                if produto:

                    atualizar_produto(
                        produto["id"],
                        nome,
                        categoria,
                        preco,
                        estoque,
                    )

                else:

                    cadastrar_produto(
                        nome,
                        categoria,
                        preco,
                        estoque,
                    )

                mostrar_gerenciar_produtos(usuario)

            except ValueError:

                mensagem.value = "Informe preço e estoque válidos."
                page.update()

            except Exception as erro:

                mensagem.value = f"Erro ao salvar: {erro}"
                page.update()

        # EXIBIR FORMULÁRIO
        page.add(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            titulo,
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color="#061B36",
                        ),

                        campo_nome,
                        campo_categoria,
                        campo_nova_categoria,
                        campo_preco,
                        campo_estoque,
                        mensagem,

                        ft.Row(
                            [
                                ft.Button(
                                    "Salvar produto",
                                    icon=ft.Icons.SAVE,
                                    on_click=salvar,
                                ),

                                ft.OutlinedButton(
                                    "Voltar",
                                    on_click=lambda e: mostrar_gerenciar_produtos(usuario),
                                ),
                            ],
                            wrap=True,
                        ),
                    ],
                    spacing=15,
                    width=450,
                ),
                padding=20,
                expand=True,
            )
        )




    # CONFIRMAR EXCLUSÃO DE PRODUTO
    def confirmar_exclusao(usuario, produto):

        def excluir(e):

            try:
                excluir_produto(produto["id"])

                page.close(dialogo)

                mostrar_gerenciar_produtos(usuario)

            except Exception:
                mensagem.value = (
                    "Não foi possível excluir este produto. "
                    "Ele pode possuir vendas registradas."
                )
                page.update()

        mensagem = ft.Text(
            "Essa ação não poderá ser desfeita.",
            color=ft.Colors.RED,
        )

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text("Excluir produto?"),
            content=ft.Column(
                [
                    ft.Text(
                        f"Deseja realmente excluir {produto['nome']}?"
                    ),
                    mensagem,
                ],
                tight=True,
            ),
            actions=[
                ft.TextButton(
                    "Cancelar",
                    on_click=lambda e: page.close(dialogo),
                ),
                ft.TextButton(
                    "Excluir",
                    on_click=excluir,
                ),
            ],
        )

        page.show_dialog(dialogo)

    # SAIR DA CONTA
    def sair_da_conta():

        nonlocal usuario_logado

        usuario_logado = None

        mostrar_inicio()

    # ADICIONAR PRODUTO
    
    def adicionar(produto):

        pid = produto["id"]
        quantidade = carrinho.get(pid, 0)

        if quantidade >= produto["estoque"]:
            atualizar("Estoque insuficiente!")
            return

        carrinho[pid] = quantidade + 1

        if atualizar_carrinho_ui:
            atualizar_carrinho_ui()
        else:
            atualizar()


    # REMOVER PRODUTO
    def remover(pid):

        if pid in carrinho:

            carrinho[pid] -= 1

            if carrinho[pid] <= 0:
                del carrinho[pid]

        if atualizar_carrinho_ui:
            atualizar_carrinho_ui()
        else:
            atualizar()

    
    
    # FINALIZAR VENDA
    def finalizar(e):

        nonlocal usuario_logado

        # VERIFICAR SE ESTÁ LOGADO
        if usuario_logado is None:

            abrir_login_cliente()
            return

        # GARANTIR QUE SEJA CLIENTE
        if usuario_logado["tipo"] != "cliente":
            atualizar("Apenas clientes podem realizar compras.")
            return

        if not carrinho:
            atualizar("Seu carrinho está vazio!")
            return

        try:

            resultado = registrar_venda(carrinho.copy())

            carrinho.clear()

            mostrar_confirmacao(
                resultado["total"],
                resultado["numero_pedido"],
            )

        except Exception as erro:

            atualizar(f"Erro ao finalizar venda: {erro}")


        except Exception as erro:

            atualizar(f"Erro ao finalizar venda: {erro}")


        except Exception as erro:

            atualizar(f"Erro ao finalizar venda: {erro}")
    
    # TELA DE CONFIRMAÇÃO DO PEDIDO
    def mostrar_confirmacao(total, numero_pedido):

        page.clean()

        page.add(
            ft.Container(
                content=ft.Container(
                    content=ft.Column(
                        [
                            ft.Icon(
                                ft.Icons.CHECK_CIRCLE,
                                color="#16A34A",
                                size=85,
                            ),

                            ft.Text(
                                "Pedido confirmado!",
                                size=28,
                                weight=ft.FontWeight.BOLD,
                                color="#222222",
                                text_align=ft.TextAlign.CENTER,
                            ),

                            ft.Text(
                                "Sua compra foi realizada com sucesso!",
                                size=15,
                                color="#666666",
                                text_align=ft.TextAlign.CENTER,
                            ),

                            ft.Divider(),

                            # NÚMERO DO PEDIDO
ft.Container(
    content=ft.Column(
        [
            ft.Text(
                "NÚMERO DO PEDIDO",
                size=13,
                color="#666666",
                weight=ft.FontWeight.BOLD,
            ),

            ft.Text(
                numero_pedido,
                size=23,
                weight=ft.FontWeight.BOLD,
                color="#061B36",
            ),

            ft.Text(
                "Apresente este número ao vendedor para retirar sua compra.",
                size=12,
                color="#666666",
                text_align=ft.TextAlign.CENTER,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=8,
    ),
    bgcolor="#EEF2FF",
    padding=18,
    border_radius=12,
    width=350,
),

                            ft.Text(
                                f"R$ {total:.2f}",
                                size=30,
                                weight=ft.FontWeight.BOLD,
                                color="#061B36",
                            ),

                            ft.Text(
                                "Agradecemos por comprar na KS STORE!",
                                size=14,
                                color="#666666",
                                text_align=ft.TextAlign.CENTER,
                            ),

                            ft.Button(
                                "Voltar para a loja",
                                icon=ft.Icons.SHOPPING_BAG,
                                on_click=lambda e: montar_tela(),
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=18,
                        tight=True,
                    ),
                    bgcolor="#FFFFFF",
                    padding=35,
                    border_radius=20,
                    width=430,
                ),
                expand=True,
                alignment=ft.Alignment.CENTER,
            )
        )


    # ATUALIZAR TELA
    def atualizar(msg=""):

        nonlocal mensagem

        mensagem = msg

        montar_tela()

    # MONTAR TELA
    def montar_tela():
        nonlocal atualizar_carrinho_ui

        page.clean()

        # CABEÇALHO DA LOJA
        cabecalho = criar_cabecalho()

        # PESQUISA
        pesquisa = ft.TextField(
    label="Pesquisar produto...",
    value=termo_busca,
    prefix_icon=ft.Icons.SEARCH,
    width=320,
    height=50,
)

        # TOPO FIXO: CABEÇALHO E PESQUISA
        topo_fixo = ft.Row(
            [
                ft.Container(
                    content=cabecalho,
                    expand=True,
                ),
                pesquisa,
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        
    
        # LISTA DE PRODUTOS
        lista_produtos_view = ft.Column(spacing=10)

        # BUSCAR CATEGORIAS CADASTRADAS
        todos_produtos = listar_produtos()

        categorias = sorted(
            {
                p["categoria"].strip()
                for p in todos_produtos
                if p["categoria"]
            },
            key=str.casefold,
        )

        categoria_botoes = []

        # LINHA DE CATEGORIAS
        linha_categorias = ft.Row(
            wrap=True,
            spacing=8,
        )

        # ATUALIZAR PRODUTOS
        def atualizar_produtos(e=None):

            nonlocal termo_busca

            termo_busca = pesquisa.value or ""

            produtos = listar_produtos(termo_busca)

            if categoria_selecionada != "Todos":
                produtos = [
                    p for p in produtos
                    if p["categoria"].strip().casefold()
                    == categoria_selecionada.casefold()
                ]

            novos_cards = []

            for produto in produtos:

                card = ft.Container(
                    content=ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(
                                        produto["nome"],
                                        size=16,
                                        weight=ft.FontWeight.BOLD,
                                    ),

                                    ft.Text(
                                        produto["categoria"],
                                        size=12,
                                        color="#777777",
                                    ),

                                    ft.Text(
                                        f"R$ {produto['preco']:.2f}",
                                        size=17,
                                        weight=ft.FontWeight.BOLD,
                                        color="#061B36",
                                    ),

                                    ft.Text(
                                        f"Estoque: {produto['estoque']}"
                                    ),
                                ],
                                expand=True,
                            ),

                            ft.Button(
                                "Adicionar",
                                icon=ft.Icons.ADD_SHOPPING_CART,
                                on_click=lambda e, p=produto: adicionar(p),
                                disabled=produto["estoque"] <= 0,
                            ),
                        ]
                    ),
                    bgcolor="#FFFFFF",
                    padding=15,
                    border_radius=12,
                )

                novos_cards.append(card)

            if not novos_cards:
                novos_cards.append(
                    ft.Text("Nenhum produto encontrado.")
                )

            lista_produtos_view.controls = novos_cards
            lista_produtos_view.update()

        # SELECIONAR CATEGORIA
        def selecionar_categoria(categoria):

            nonlocal categoria_selecionada

            categoria_selecionada = categoria

            for nome, botao in categoria_botoes:

                selecionado = nome == categoria

                botao.bgcolor = (
                    "#061B36" if selecionado else "#FFFFFF"
                )

                botao.content.color = (
                    "#FFFFFF" if selecionado else "#333333"
                )

                botao.update()

            atualizar_produtos()

        # CRIAR BOTÕES
        for categoria in ["Todos"] + categorias:

            botao = ft.Container(
                content=ft.Text(
                    categoria,
                    color=(
                        "#FFFFFF"
                        if categoria == "Todos"
                        else "#333333"
                    ),
                    weight=ft.FontWeight.BOLD,
                    size=13,
                ),
                bgcolor=(
                    "#061B36"
                    if categoria == "Todos"
                    else "#FFFFFF"
                ),
                padding=12,
                border_radius=20,
                on_click=lambda e, c=categoria: selecionar_categoria(c),
                ink=True,
            )

            categoria_botoes.append((categoria, botao))
            linha_categorias.controls.append(botao)

        # PESQUISA EM TEMPO REAL
        pesquisa.on_change = atualizar_produtos


        # CARRINHO
        total = 0
        itens = []

        todos_produtos = listar_produtos()

        for pid, quantidade in carrinho.items():

            produto = next(
                (
                    p for p in todos_produtos
                    if p["id"] == pid
                ),
                None,
            )

            if produto is None:
                continue

            subtotal = produto["preco"] * quantidade

            total += subtotal

            itens.append(
                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    produto["nome"],
                                    weight=ft.FontWeight.BOLD,
                                ),

                                ft.Text(
                                    f"{quantidade} x R$ {produto['preco']:.2f}"
                                ),
                            ],
                            expand=True,
                        ),

                        ft.Text(
                            f"R$ {subtotal:.2f}",
                            weight=ft.FontWeight.BOLD,
                        ),

                        ft.IconButton(
                            icon=ft.Icons.REMOVE_CIRCLE_OUTLINE,
                            on_click=lambda e, i=pid: remover(i),
                        ),
                    ]
                )
            )

        painel_carrinho = ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        "Meu carrinho",
                        size=21,
                        weight=ft.FontWeight.BOLD,
                    ),

                    ft.Text(
                        f"{sum(carrinho.values())} item(ns)"
                    ),

                    *itens,

                    ft.Divider(),

                    ft.Text(
                        f"TOTAL: R$ {total:.2f}",
                        size=22,
                        weight=ft.FontWeight.BOLD,
                        color="#061B36",
                    ),

                    
                ],
                spacing=12,
                tight=True,
            ),
            bgcolor="#FFFFFF",
            padding=18,
            border_radius=14,
        )

        # CONTEÚDO PRINCIPAL
        conteudo = ft.Column(
            controls=[

                ft.Text(
                    "Nossos produtos",
                    size=23,
                    weight=ft.FontWeight.BOLD,
                ),
                linha_categorias,

                lista_produtos_view,

                ft.Text(
                    mensagem,
                    color="#15803D",
                    weight=ft.FontWeight.BOLD,
                ),
            ],
            spacing=15,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )

        # TOTAL DO CARRINHO
        total_barra = sum(
            produto["preco"] * quantidade
            for pid, quantidade in carrinho.items()
            for produto in todos_produtos
            if produto["id"] == pid
        )

       
        # ALTERNAR DETALHES DO CARRINHO
        def alternar_carrinho(e):
            nonlocal carrinho_aberto
            carrinho_aberto = not carrinho_aberto
            montar_tela()


        
        # ÍCONE PARA ABRIR E FECHAR O CARRINHO
        icone_seta = ft.Icon(
            ft.Icons.KEYBOARD_ARROW_UP
            if carrinho_aberto
            else ft.Icons.KEYBOARD_ARROW_DOWN,
            color="#061B36",
        )

        # PAINEL DE DETALHES DO CARRINHO
        painel_carrinho_flutuante = ft.Container(
            content=ft.Container(
                content=painel_carrinho,
                width=320,
                padding=5,
                bgcolor="#FFFFFF",
                border_radius=12,
            ),
            visible=carrinho_aberto,
        )

        # ALTERNAR SEM RECONSTRUIR A PÁGINA
        def alternar_carrinho(e):
            nonlocal carrinho_aberto

            carrinho_aberto = not carrinho_aberto

            painel_carrinho_flutuante.visible = carrinho_aberto

            icone_seta.name = (
                ft.Icons.KEYBOARD_ARROW_UP
                if carrinho_aberto
                else ft.Icons.KEYBOARD_ARROW_DOWN
            )

            barra_carrinho.update()

        # RESUMO COMPACTO DO CARRINHO
        resumo_carrinho = ft.Container(
            content=ft.Row(
                [
                    ft.Icon(
                        ft.Icons.SHOPPING_CART,
                        color="#061B36",
                        size=22,
                    ),
                    ft.Column(
                        [
                            ft.Text(
                                f"{sum(carrinho.values())} produto(s)",
                                size=12,
                                color="#666666",
                            ),
                            ft.Text(
                                f"R$ {total_barra:.2f}",
                                size=19,
                                weight=ft.FontWeight.BOLD,
                                color="#061B36",
                            ),
                        ],
                        spacing=2,
                    ),
                    icone_seta,
                ],
                spacing=10,
            ),
            padding=10,
            bgcolor="#FFFFFF",
            border_radius=12,
            on_click=alternar_carrinho,
            ink=True,
        )

        # BARRA FLUTUANTE DO CARRINHO
        barra_carrinho = ft.Container(
            content=ft.Column(
                controls=[
                    painel_carrinho_flutuante,
                    ft.Row(
                        [
                            resumo_carrinho,
                            ft.Button(
                                "Finalizar",
                                icon=ft.Icons.SHOPPING_CART_CHECKOUT,
                                on_click=finalizar,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.END,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                    ),
                ],
                spacing=8,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.END,
            ),
            padding=8,
            alignment=ft.Alignment.BOTTOM_RIGHT,
        )


        # ATUALIZAR SOMENTE O CARRINHO
        def atualizar_carrinho_local():

            produtos_atualizados = listar_produtos()

            novos_itens = []
            novo_total = 0

            for pid, quantidade in carrinho.items():

                produto = next(
                    (
                        p for p in produtos_atualizados
                        if p["id"] == pid
                    ),
                    None,
                )

                if produto is None:
                    continue

                subtotal = produto["preco"] * quantidade
                novo_total += subtotal

                novos_itens.append(
                    ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(
                                        produto["nome"],
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Text(
                                        f"{quantidade} x R$ {produto['preco']:.2f}"
                                    ),
                                ],
                                expand=True,
                            ),

                            ft.Text(
                                f"R$ {subtotal:.2f}",
                                weight=ft.FontWeight.BOLD,
                            ),

                            ft.IconButton(
                                icon=ft.Icons.REMOVE_CIRCLE_OUTLINE,
                                on_click=lambda e, i=pid: remover(i),
                            ),
                        ]
                    )
                )

            painel_carrinho.content = ft.Column(
                [
                    ft.Text(
                        "Meu carrinho",
                        size=21,
                        weight=ft.FontWeight.BOLD,
                    ),

                    ft.Text(
                        f"{sum(carrinho.values())} item(ns)"
                    ),

                    *novos_itens,

                    ft.Divider(),

                    ft.Text(
                        f"TOTAL: R$ {novo_total:.2f}",
                        size=22,
                        weight=ft.FontWeight.BOLD,
                        color="#061B36",
                    ),
                ],
                spacing=12,
                tight=True,
            )

            resumo_carrinho.content = ft.Row(
                [
                    ft.Icon(
                        ft.Icons.SHOPPING_CART,
                        color="#061B36",
                        size=22,
                    ),

                    ft.Column(
                        [
                            ft.Text(
                                f"{sum(carrinho.values())} produto(s)",
                                size=12,
                                color="#666666",
                            ),

                            ft.Text(
                                f"R$ {novo_total:.2f}",
                                size=19,
                                weight=ft.FontWeight.BOLD,
                                color="#061B36",
                            ),
                        ],
                        spacing=2,
                    ),

                    icone_seta,
                ],
                spacing=10,
            )

            barra_carrinho.update()

        atualizar_carrinho_ui = atualizar_carrinho_local



                
       # ESTRUTURA PRINCIPAL
        
# ESTRUTURA PRINCIPAL COM CARRINHO FLUTUANTE

        
        page.add(
            ft.Stack(
                expand=True,
                controls=[
                    # ÁREA PRINCIPAL COM ROLAGEM
                    ft.Column(
                        controls=[
                            topo_fixo,

                            ft.Container(
                                content=conteudo,
                                expand=True,
                            ),
                        ],
                        expand=True,
                        spacing=8,
                    ),

                    # CARRINHO FLUTUANTE
                    ft.Container(
                    content=barra_carrinho,
                    width=350,
                    alignment=ft.Alignment.BOTTOM_RIGHT,
                    padding=10,
                    expand=False,
                    right=0,
                    bottom=0,
                ),
                ],
            )
        )



        # CARREGAR PRODUTOS
        atualizar_produtos()

    # INICIALIZAÇÃO
    criar_banco()
    criar_tabela_usuarios()

    mostrar_inicio()


if __name__ == "__main__":
    ft.run(main)
