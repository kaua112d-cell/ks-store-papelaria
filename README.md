# KS STORE | Papelaria Virtual

## 1. Apresentação

O KS STORE é um sistema de loja virtual desenvolvido como projeto acadêmico do curso de Análise e Desenvolvimento de Sistemas (ADS).

O sistema foi desenvolvido com o objetivo de oferecer uma plataforma digital para a comercialização de produtos de papelaria, permitindo que os clientes consultem produtos, realizem pesquisas, adicionem itens ao carrinho e finalizem suas compras.

A aplicação também possui funcionalidades administrativas destinadas ao gerenciamento dos produtos, acompanhamento das vendas e controle de estoque.

## 2. Objetivo do Projeto

Desenvolver uma aplicação de comércio eletrônico que facilite o processo de compra e venda de produtos de papelaria, utilizando tecnologias de desenvolvimento de software e banco de dados para garantir a organização e o armazenamento das informações.

## 3. Funcionalidades

### Área do Cliente
- Visualização dos produtos disponíveis.
- Pesquisa de produtos em tempo real.
- Filtro de produtos por categoria.
- Adição e remoção de produtos do carrinho.
- Verificação de disponibilidade em estoque.
- Finalização de compras mediante autenticação.
- Geração automática de número do pedido.
- Acesso à loja como visitante.

### Área Administrativa
- Autenticação de administradores.
- Cadastro de produtos.
- Edição e exclusão de produtos.
- Gerenciamento de categorias.
- Controle de estoque.
- Identificação de produtos com estoque baixo.
- Acompanhamento do faturamento.
- Consulta à quantidade de vendas realizadas.

## 4. Tecnologias Utilizadas

- **Python:** linguagem de programação utilizada no desenvolvimento da aplicação.
- **Flet:** framework utilizado para construção da interface gráfica.
- **SQLite:** banco de dados utilizado para armazenamento das informações.
- **Git e GitHub:** ferramentas utilizadas para controle de versão e hospedagem do código-fonte.

## 5. Estrutura do Projeto

```text
KS STORE/
│
├── database/
│   ├── __init__.py
│   ├── conexao.py
│   ├── produtos.py
│   └── vendas.py
│
├── telas/
│   └── dashboard.py
│
├── main.py
├── requirements.txt
├── verificar_dados.py
├── visualizar_banco.py
└── README.md
```

## 6. Instalação e Execução

Para executar o projeto localmente, é necessário possuir Python instalado no computador.

**1. Clonar o repositório:**

```bash
git clone https://github.com/kaua112d-cell/ks-store-papelaria.git
```

**2. Acessar a pasta do projeto:**

```bash
cd ks-store-papelaria
```

**3. Criar um ambiente virtual:**

```bash
python -m venv .venv
```

**4. Ativar o ambiente virtual no Windows:**

```bash
.venv\Scripts\activate
```

**5. Instalar as dependências:**

```bash
pip install -r requirements.txt
```

**6. Executar a aplicação:**

```bash
python main.py
```

## 7. Banco de Dados

O projeto utiliza SQLite para armazenar os dados da aplicação.

O banco de dados é responsável pelo armazenamento de informações relacionadas aos produtos, vendas e itens comercializados.

## 8. Considerações Finais

O desenvolvimento do KS STORE proporciona a aplicação prática dos conhecimentos adquiridos durante o curso de Análise e Desenvolvimento de Sistemas, envolvendo programação, desenvolvimento de interfaces, manipulação de banco de dados e controle de versão.

O projeto busca demonstrar a aplicação de conceitos fundamentais da área de desenvolvimento de software na construção de uma solução voltada ao comércio eletrônico.

---

**Projeto acadêmico — Análise e Desenvolvimento de Sistemas (ADS).**
