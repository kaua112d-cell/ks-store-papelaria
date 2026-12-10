
import flet as ft

from .usuarios import cadastrar_cliente, fazer_login


COR_PRIMARIA = "#061B36"
COR_DESTAQUE = "#00AEEF"
COR_AMARELA = "#FFD400"


def criar_cartao(conteudo):

    return ft.Container(
        content=conteudo,
        width=430,
        padding=30,
        bgcolor="#FFFFFF",
        border_radius=20,
        shadow=ft.BoxShadow(
            blur_radius=20,
            color="#00000012",
            offset=ft.Offset(0, 5),
        ),
    )


def criar_botao(texto, icone, acao):

    return ft.Button(
        texto,
        icon=icone,
        width=350,
        on_click=acao,
        bgcolor="#061B36",
        color="#FFFFFF",
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=10),
        ),
    )


# ESCOLHA DO TIPO DE ACESSO

def criar_tela_inicial(ao_cliente, ao_admin, ao_visitante):

    conteudo = ft.Column(
        [
            ft.Icon(
                ft.Icons.STORE,
                size=65,
                color=COR_DESTAQUE,
            ),

            ft.Text(
                "KS STORE",
                size=32,
                weight=ft.FontWeight.BOLD,
                color=COR_DESTAQUE,
            ),

            ft.Text(
                "Papelaria Virtual",
                color="#777777",
            ),

            ft.Container(height=15),

            ft.Text(
                "Bem-vindo!",
                size=23,
                weight=ft.FontWeight.BOLD,
            ),

            ft.Text(
                "Escolha como deseja acessar.",
                color="#777777",
            ),

            ft.Container(height=15),

            criar_botao(
                "Acessar como cliente",
                ft.Icons.PERSON,
                lambda e: ao_cliente(),
            ),

            criar_botao(
                "Acessar como administrador",
                ft.Icons.ADMIN_PANEL_SETTINGS,
                lambda e: ao_admin(),
            ),

            ft.Divider(),

            ft.Text(
                "Ou deseja apenas conhecer nossa loja?",
                size=12,
                color="#777777",
            ),

            ft.TextButton(
                "Continuar como visitante",
                on_click=lambda e: ao_visitante(),
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15,
        tight=True,
    )

    return ft.Container(
        content=criar_cartao(conteudo),
        expand=True,
        alignment=ft.Alignment.CENTER,
    )

color=COR_AMARELA,

# LOGIN DO CLIENTE
def criar_tela_login(ao_entrar, ao_cadastro, ao_voltar):

    email = ft.TextField(
        label="E-mail",
        prefix_icon=ft.Icons.EMAIL,
        height=55,
    )

    senha = ft.TextField(
        label="Senha",
        prefix_icon=ft.Icons.LOCK,
        password=True,
        can_reveal_password=True,
        height=55,
    )

    mensagem = ft.Text("", color="#DC2626", size=13)

    def entrar(e):

        usuario = fazer_login(
            email.value or "",
            senha.value or "",
        )

        if usuario is None:
            mensagem.value = "E-mail ou senha incorretos."
            mensagem.update()
            return

        if usuario["tipo"] != "cliente":
            mensagem.value = "Esta conta não é de cliente."
            mensagem.update()
            return

        ao_entrar(usuario)

    conteudo = ft.Column(
        [
            ft.Icon(
                ft.Icons.PERSON,
                size=55,
                color=COR_DESTAQUE,
            ),

            ft.Text(
                "Login do Cliente",
                size=25,
                weight=ft.FontWeight.BOLD,
                color=COR_DESTAQUE,
            ),

            email,
            senha,
            mensagem,

            criar_botao(
                "Entrar",
                ft.Icons.LOGIN,
                entrar,
            ),

            ft.Text("Ainda não tem uma conta?"),

            ft.TextButton(
                "Criar minha conta",
                on_click=lambda e: ao_cadastro(),
            ),

            ft.TextButton(
                "Voltar",
                on_click=lambda e: ao_voltar(),
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15,
        tight=True,
    )

    return ft.Container(
        content=criar_cartao(conteudo),
        expand=True,
        alignment=ft.Alignment.CENTER,
    )


# CADASTRO DO CLIENTE
def criar_tela_cadastro(ao_entrar, ao_voltar):

    nome = ft.TextField(
        label="Nome completo",
        prefix_icon=ft.Icons.PERSON,
        height=55,
    )

    email = ft.TextField(
        label="E-mail",
        prefix_icon=ft.Icons.EMAIL,
        height=55,
    )

    senha = ft.TextField(
        label="Criar senha",
        prefix_icon=ft.Icons.LOCK,
        password=True,
        can_reveal_password=True,
        height=55,
    )

    mensagem = ft.Text("", size=13, color="#DC2626")

    def cadastrar(e):

        try:

            cadastrar_cliente(
                nome.value or "",
                email.value or "",
                senha.value or "",
            )

            usuario = fazer_login(
                email.value or "",
                senha.value or "",
            )

            if usuario is not None:
                ao_entrar(usuario)

        except ValueError as erro:

            mensagem.value = str(erro)
            mensagem.update()

        except Exception as erro:

            mensagem.value = f"Erro ao cadastrar: {erro}"
            mensagem.update()

    conteudo = ft.Column(
        [
            ft.Icon(
                ft.Icons.PERSON_ADD,
                size=55,
                color=COR_DESTAQUE,
            ),

            ft.Text(
                "Criar minha conta",
                size=25,
                weight=ft.FontWeight.BOLD,
                color=COR_DESTAQUE,
            ),

            nome,
            email,
            senha,
            mensagem,

            criar_botao(
                "Cadastrar",
                ft.Icons.PERSON_ADD,
                cadastrar,
            ),

            ft.TextButton(
                "Voltar para o login",
                on_click=lambda e: ao_voltar(),
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15,
        tight=True,
    )

    return ft.Container(
        content=criar_cartao(conteudo),
        expand=True,
        alignment=ft.Alignment.CENTER,
    )


# LOGIN DO ADMINISTRADOR
def criar_tela_admin(ao_entrar, ao_voltar):

    email = ft.TextField(
        label="E-mail administrativo",
        prefix_icon=ft.Icons.EMAIL,
        height=55,
    )

    senha = ft.TextField(
        label="Senha administrativa",
        prefix_icon=ft.Icons.LOCK,
        password=True,
        can_reveal_password=True,
        height=55,
    )

    mensagem = ft.Text("", color="#DC2626", size=13)

    def entrar(e):

        usuario = fazer_login(
            email.value or "",
            senha.value or "",
        )

        if usuario is None or usuario["tipo"] != "admin":
            mensagem.value = "Acesso administrativo inválido."
            mensagem.update()
            return

        ao_entrar(usuario)

    conteudo = ft.Column(
        [
            ft.Icon(
                ft.Icons.ADMIN_PANEL_SETTINGS,
                size=55,
                color=COR_DESTAQUE,
            ),

            ft.Text(
                "Área Administrativa",
                size=24,
                weight=ft.FontWeight.BOLD,
                color=COR_DESTAQUE,
            ),

            ft.Text(
                "Acesso exclusivo do administrador.",
                color="#777777",
                size=13,
            ),

            email,
            senha,
            mensagem,

            criar_botao(
                "Entrar no painel",
                ft.Icons.LOGIN,
                entrar,
            ),

            ft.TextButton(
                "Voltar",
                on_click=lambda e: ao_voltar(),
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15,
        tight=True,
    )

    return ft.Container(
        content=criar_cartao(conteudo),
        expand=True,
        alignment=ft.Alignment.CENTER,
    )
