# Pão & Prosa

> **Tradição, sabor e praticidade em cada pedido.**

![Python](https://img.shields.io/badge/Python-backend-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2.20-092E20?logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)

## Apresentação

O **Pão & Prosa** é um sistema web de padaria desenvolvido com Python e Django. A aplicação reúne páginas institucionais, catálogo de produtos e recursos de conta e carrinho em uma única experiência.

O projeto busca facilitar a consulta de produtos e preços e permitir que clientes selecionem itens sem depender de um atendimento presencial para conhecer o catálogo. A área administrativa do Django permite manter categorias, produtos, perfis de cliente e mensagens de contato.

O sistema foi desenvolvido como atividade acadêmica da disciplina **Construção de Backend** do **Instituto de Educação Superior de Brasília (IESB)**. Seu objetivo acadêmico é aplicar conceitos de desenvolvimento web em uma situação prática de comércio.

> **Escopo atual:** o catálogo, as contas de usuário, o formulário de contato e o carrinho em sessão estão implementados. A finalização e persistência de pedidos ainda não estão implementadas; portanto, o fluxo não deve ser entendido como uma loja pronta para receber pedidos ou pagamentos reais.

## Demonstração

O repositório ainda não contém capturas de tela da aplicação. Os caminhos abaixo ficam reservados para adicionar imagens reais após executar o projeto:

| Tela | Caminho reservado |
| --- | --- |
| Página inicial | `docs/images/home.png` |
| Cardápio | `docs/images/cardapio.png` |
| Detalhe do produto | `docs/images/produto.png` |
| Carrinho | `docs/images/carrinho.png` |
| Login e cadastro | `docs/images/autenticacao.png` |
| Página institucional | `docs/images/sobre.png` |
| Contato | `docs/images/contato.png` |
| Administração | `docs/images/admin.png` |

## Funcionalidades implementadas

### Área pública

- Página inicial, página “Sobre nós” e página de contato.
- Formulário de contato com validação e armazenamento das mensagens no banco de dados.
- Consulta ao cardápio com pesquisa por nome ou descrição, filtro por categoria e ordenação por preço ou nome.
- Página de detalhes de cada produto, incluindo preço, descrição, categoria e disponibilidade.
- Adição de produtos disponíveis ao carrinho sem exigir login.

### Conta do cliente

- Cadastro com nome, sobrenome, e-mail, nome de usuário e senha.
- Verificação de duplicidade de e-mail e nome de usuário no backend.
- Login com nome de usuário ou e-mail.
- Perfil associado à conta, com campos de telefone e endereço.
- Acesso à área “Minha conta” e encerramento de sessão.

### Carrinho

- Carrinho mantido na sessão do navegador, sem registro de pedido no banco.
- Inclusão, alteração e remoção de itens.
- Quantidades limitadas de 1 a 99 unidades por produto.
- Cálculo de subtotais e total com base nos preços atuais do catálogo.

### Administração

- Interface padrão do Django em `/admin/`, acessível a usuários com permissão administrativa.
- Gerenciamento de categorias e produtos, incluindo disponibilidade e destaque.
- Consulta e pesquisa de mensagens enviadas pelo formulário de contato.
- Consulta de perfis de clientes.

## Funcionalidades ainda não implementadas

- **Checkout:** a rota `/checkout/` apenas apresenta uma página inicial e exige login. Não coleta dados de entrega nem cria um pedido.
- **Pedidos:** não há modelo persistente de pedido ou itens de pedido. “Meus pedidos” é uma página inicial sem histórico carregado.
- **Confirmação:** a página de confirmação recebe um identificador pela URL, mas não consulta um pedido persistido.
- **Painel próprio:** `/painel/` apresenta somente uma tela inicial, sem operações administrativas implementadas e sem proteção de login própria. Para gerenciar os dados atualmente disponíveis, use `/admin/`.
- **Pagamentos, envio e notificações:** não há integração implementada com gateways de pagamento, serviços de entrega ou envio de e-mail.
- **Dados institucionais:** os dados de contato são definidos estaticamente em `core/views.py`; o bloco de localização da página se identifica como fictício e configurável. Confirme e configure esses dados antes de qualquer uso real. O horário do rodapé também está escrito diretamente no template.

## Tecnologias

- **Python** — linguagem da aplicação.
- **Django 5.2.20** — framework web, autenticação, formulários, administração e ORM.
- **SQLite** — banco de dados configurado para desenvolvimento local.
- **Pillow 13.0.0** — dependência declarada em `requirements.txt`.
- **HTML, CSS e JavaScript** — interface renderizada por templates Django; JavaScript controla o menu responsivo.
- **Google Fonts** — DM Sans e Fraunces são carregadas pelo navegador a partir do serviço Google Fonts.

As dependências Python declaradas estão em `requirements.txt`. O projeto não declara uma versão mínima do Python nesse arquivo.

## Estrutura do projeto

```text
pao-e-prosa/
├── config/                 # Configurações e roteamento principal do Django
├── core/                   # Páginas institucionais e mensagens de contato
├── painel/                 # Rota e tela inicial do painel próprio
├── pedidos/                # Carrinho em sessão e telas iniciais de pedidos
├── produtos/               # Categorias, produtos, catálogo e carga de exemplo
├── usuarios/               # Cadastro, login e perfil de cliente
├── static/
│   ├── css/style.css        # Estilos responsivos
│   ├── js/main.js           # Comportamento do menu móvel
│   └── img/                 # Imagens estáticas do site e do catálogo
├── templates/               # Templates compartilhados e das páginas
├── manage.py                # Utilitário de comandos do Django
└── requirements.txt         # Dependências Python
```

### Aplicações Django

| Aplicação | Responsabilidade |
| --- | --- |
| `core` | Home, página institucional, contato e modelo `MensagemContato`. |
| `produtos` | Modelos `Categoria` e `Produto`, catálogo e comando de carga ilustrativa. |
| `pedidos` | Operações de carrinho armazenado na sessão e páginas iniciais relacionadas a pedidos. |
| `usuarios` | Autenticação Django e modelo `PerfilCliente` ligado ao usuário. |
| `painel` | Tela inicial de um painel próprio, ainda sem funcionalidades administrativas. |

## Rotas principais

| URL | Descrição |
| --- | --- |
| `/` | Página inicial |
| `/sobre/` | Apresentação institucional |
| `/contato/` | Informações e formulário de contato |
| `/cardapio/` | Catálogo, pesquisa, categorias e ordenação |
| `/cardapio/<id>/` | Detalhe de um produto |
| `/entrar/` e `/cadastro/` | Autenticação e criação de conta |
| `/minha-conta/` | Perfil do cliente; requer login |
| `/carrinho/` | Visualização do carrinho |
| `/checkout/` | Tela inicial de checkout; requer login |
| `/confirmacao/<id>/` | Tela inicial de confirmação, sem consulta a pedido persistido |
| `/meus-pedidos/` | Tela inicial de histórico; requer login |
| `/painel/` | Tela inicial do painel próprio |
| `/admin/` | Administração padrão do Django |

As ações de adicionar, alterar e remover itens do carrinho são realizadas por requisições `POST` nos caminhos definidos em `pedidos/urls.py`.

## Requisitos

- Python instalado.
- Acesso a `pip` para instalar as dependências.
- Git, caso o projeto seja obtido por clone.

Não é necessário instalar ou configurar um servidor SQLite separado. O Django utiliza SQLite por meio do arquivo local `db.sqlite3`.

## Instalação e execução local

Na raiz do projeto, crie e ative um ambiente virtual:

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux ou macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências, aplique as migrations e inicie o servidor:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Abra `http://127.0.0.1:8000/` no navegador. O SQLite local será criado ou atualizado pelas migrations.

### Dados ilustrativos do catálogo

Para carregar as categorias e os produtos de exemplo definidos no projeto, execute:

```bash
python manage.py carregar_produtos
```

O comando pode ser executado novamente: ele atualiza ou cria as categorias e os produtos ilustrativos. A carga não é obrigatória; o catálogo também pode ser mantido pelo `/admin/`.

### Acesso à administração

Crie um superusuário e inicie o servidor:

```bash
python manage.py createsuperuser
python manage.py runserver
```

Depois, acesse `http://127.0.0.1:8000/admin/` e entre com as credenciais criadas.

## Configuração

O projeto lê estas variáveis de ambiente em `config/settings.py`:

| Variável | Uso |
| --- | --- |
| `DJANGO_SECRET_KEY` | Chave secreta do Django. |
| `DJANGO_DEBUG` | Ativa o modo de depuração quando definida como `1`, `true`, `yes` ou `on`. |
| `DJANGO_ALLOWED_HOSTS` | Lista de hosts permitidos, separada por vírgulas. |

Para execução local, as configurações atuais assumem `DEBUG=True` e permitem `127.0.0.1` e `localhost`. Há uma chave de desenvolvimento padrão no arquivo de configurações; ela não deve ser usada em produção. Antes de publicar o sistema, defina uma chave secreta própria, desative o modo de depuração e configure os hosts reais.

Embora `.env` esteja listado no `.gitignore`, o projeto não carrega esse arquivo automaticamente. Configure as variáveis no ambiente de execução ou adicione explicitamente um mecanismo de carregamento antes de depender de um arquivo `.env`.

## Testes e verificações

Execute os testes automatizados:

```bash
python manage.py test
```

Verifique a configuração do projeto e se há migrations pendentes:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
```

## Interface e recursos visuais

Os templates Django ficam em `templates/`, os estilos em `static/css/style.css` e o JavaScript em `static/js/main.js`. A interface usa layout responsivo e imagens locais em `static/img/`. As fontes DM Sans e Fraunces são carregadas de `fonts.googleapis.com`; sem acesso ao serviço, o navegador utiliza fontes alternativas.

O campo de imagem de produto guarda um caminho de arquivo estático, não um upload de imagem. As imagens dos produtos de exemplo ficam em `static/img/produtos/`.

## Observações para evolução

- Implementar persistência de pedidos, itens, estados e validações de estoque antes de ativar o checkout.
- Proteger e implementar o painel próprio ou manter a administração apenas no Django Admin.
- Confirmar os dados de contato, localização e horário antes de substituir os valores ilustrativos.
- Revisar configurações de produção, incluindo segredo, `DEBUG`, hosts, HTTPS e estratégia de banco de dados.

## Contexto acadêmico

Projeto acadêmico da disciplina **Desenvolvimento de Aplicações Web** do **Instituto de Educação Superior de Brasília (IESB)**. A aplicação demonstra a composição de um sistema web com templates, rotas, formulários, modelos relacionais, autenticação, sessões, administração e testes automatizados.
