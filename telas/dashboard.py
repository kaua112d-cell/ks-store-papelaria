
import flet as ft


COR_PRIMARIA = "#061B36"
COR_DESTAQUE = "#00AEEF"
COR_AMARELA = "#FFD400"
COR_FUNDO = "#F2F5FA"


def criar_cabecalho():
    return ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "KS STORE",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
                ft.Text(
                    "Sua papelaria virtual",
                    size=15,
                    color="#DCEBFA",
                ),
            ],
            spacing=3,
        ),
        bgcolor=COR_PRIMARIA,
        padding=22,
        border_radius=16,
    )


def criar_indicadores(resumo):

    def criar_indicador(titulo, valor, icone, cor):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(
                                icone,
                                color=cor,
                                size=25,
                            ),
                            ft.Text(
                                titulo,
                                size=13,
                                color="#666666",
                            ),
                        ]
                    ),
                    ft.Text(
                        str(valor),
                        size=25,
                        weight=ft.FontWeight.BOLD,
                        color=COR_PRIMARIA,
                    ),
                ],
                spacing=12,
            ),
            bgcolor="#FFFFFF",
            padding=18,
            border_radius=14,
            width=230,
        )

    return ft.Row(
        [
            criar_indicador(
                "Produtos",
                resumo["produtos"],
                ft.Icons.INVENTORY_2,
                COR_DESTAQUE,
            ),
            criar_indicador(
                "Vendas",
                resumo["vendas"],
                ft.Icons.SHOPPING_BAG,
                COR_PRIMARIA,
            ),
            criar_indicador(
                "Faturamento",
                f"R$ {resumo['faturamento']:.2f}",
                ft.Icons.ATTACH_MONEY,
                COR_AMARELA,
            ),
            criar_indicador(
                "Estoque baixo",
                resumo["estoque_baixo"],
                ft.Icons.WARNING_AMBER,
                "#DC2626",
            ),
        ],
        spacing=10,
        wrap=True,
    )


def criar_grafico_vendas(relatorio):

    if not relatorio:
        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        "Faturamento por dia",
                        size=17,
                        weight=ft.FontWeight.BOLD,
                        color=COR_PRIMARIA,
                    ),
                    ft.Text(
                        "Ainda não existem vendas registradas.",
                        color="#777777",
                        size=12,
                    ),
                ],
                spacing=8,
            ),
            bgcolor="#FFFFFF",
            padding=14,
            border_radius=14,
            width=480,
        )

    maior_valor = max(
        registro["faturamento"] for registro in relatorio
    )

    barras = []

    for registro in relatorio:

        valor = registro["faturamento"]

        percentual = (
            valor / maior_valor * 100
            if maior_valor > 0 else 0
        )

        barras.append(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            f"R$ {valor:.2f}",
                            size=10,
                            weight=ft.FontWeight.BOLD,
                            color=COR_PRIMARIA,
                        ),

                        ft.Container(
                            height=max(percentual * 0.8, 4),
                            width=25,
                            bgcolor=COR_DESTAQUE,
                            border_radius=5,
                        ),

                        ft.Text(
                            registro["dia"],
                            size=10,
                            color=COR_PRIMARIA,
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    alignment=ft.MainAxisAlignment.END,
                    spacing=4,
                ),
                expand=True,
                alignment=ft.Alignment.BOTTOM_CENTER,
            )
        )

    grafico = ft.Container(
        content=ft.Row(
            controls=barras,
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            vertical_alignment=ft.CrossAxisAlignment.END,
            scroll=ft.ScrollMode.AUTO,
        ),
        height=125,
        padding=5,
    )

    return ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "Faturamento por dia",
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color=COR_PRIMARIA,
                ),
                grafico,
            ],
            spacing=8,
        ),
        bgcolor="#FFFFFF",
        padding=14,
        border_radius=14,
        width=480,
    )
