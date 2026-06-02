# ============================================================
#  URL SHORTENER — CodeAlpha Task 1
#  Linguagem : Python 3
#  Framework : Flask  (servidor web leve)
#  Base dados: SQLite (ficheiro local, sem instalar nada extra)
# ============================================================

# --- IMPORTAÇÕES ---
# Flask    → cria o servidor web e gere as rotas (URLs)
# request  → lê os dados enviados pelo utilizador (formulário/JSON)
# redirect → envia o utilizador para outro endereço
# render_template → mostra ficheiros HTML ao utilizador
from flask import Flask, request, redirect, render_template

# sqlite3  → já vem com Python, não precisas instalar nada
# Permite criar e consultar a base de dados
import sqlite3

# string   → contém letras e números para gerar códigos aleatórios
# random   → escolhe caracteres aleatórios
import string
import random

# os       → verifica se o ficheiro da base de dados já existe
import os


# ============================================================
# 1. CRIAR A APLICAÇÃO FLASK
# ============================================================
# __name__ diz ao Flask onde está o projeto
app = Flask(__name__)

# Nome do ficheiro da base de dados SQLite
# SQLite guarda tudo num único ficheiro .db (sem servidor separado)
DATABASE = "database.db"


# ============================================================
# 2. BASE DE DADOS — CRIAR A TABELA
# ============================================================
def criar_tabela():
    """
    Cria a tabela 'urls' na base de dados se ainda não existir.
    
    A tabela tem 3 colunas:
      id           → número único gerado automaticamente (chave primária)
      short_code   → código curto gerado aleatoriamente (ex: "abc123")
      original_url → o URL longo que o utilizador inseriu
    """
    # "with" abre a ligação à base de dados e fecha automaticamente no fim
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                short_code   TEXT    NOT NULL UNIQUE,
                original_url TEXT    NOT NULL
            )
        """)
        # Guarda as alterações na base de dados
        conn.commit()


# ============================================================
# 3. FUNÇÃO AUXILIAR — GERAR CÓDIGO CURTO
# ============================================================
def gerar_codigo(tamanho=6):
    """
    Gera um código aleatório de letras e números.
    Exemplo de resultado: "aB3kZ9"
    
    tamanho=6 → o código terá 6 caracteres por padrão
    """
    # string.ascii_letters = todas as letras (a-z, A-Z)
    # string.digits        = todos os números (0-9)
    caracteres = string.ascii_letters + string.digits

    # random.choices escolhe 'tamanho' caracteres aleatórios da lista
    # "".join(...) junta os caracteres numa só string
    return "".join(random.choices(caracteres, k=tamanho))


# ============================================================
# 4. ROTA PRINCIPAL — PÁGINA INICIAL
# ============================================================
# @app.route("/") diz ao Flask:
#   "quando o utilizador aceder a http://localhost:5000/, executa esta função"
@app.route("/")
def index():
    """Mostra a página inicial com o formulário."""
    # render_template lê o ficheiro templates/index.html e envia ao browser
    return render_template("index.html")


# ============================================================
# 5. ROTA PARA ENCURTAR URL
# ============================================================
# methods=["POST"] → só aceita pedidos POST (envio de formulário)
@app.route("/shorten", methods=["POST"])
def encurtar():
    """
    Recebe o URL longo, gera um código curto,
    guarda na base de dados e devolve o link curto.
    """
    # request.form["url"] lê o valor do campo "url" do formulário HTML
    url_original = request.form.get("url", "").strip()

    # Validação: se o utilizador não escreveu nada, volta para o início
    if not url_original:
        return redirect("/")

    # Se o URL não começa por http:// ou https://, adicionamos automaticamente
    # Isto evita que o redirect não funcione correctamente
    if not url_original.startswith(("http://", "https://")):
        url_original = "https://" + url_original

    # Gerar um código único
    codigo = gerar_codigo()

    # Ligar à base de dados
    with sqlite3.connect(DATABASE) as conn:
        # Verificar se este código já existe (muito improvável mas seguro)
        # Se existir, gera um novo
        while conn.execute(
            "SELECT id FROM urls WHERE short_code = ?", (codigo,)
        ).fetchone():
            codigo = gerar_codigo()

        # Guardar o par (código, URL original) na base de dados
        # O "?" é um placeholder seguro — evita SQL Injection
        conn.execute(
            "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
            (codigo, url_original)
        )
        conn.commit()

    # Construir o URL curto para mostrar ao utilizador
    url_curto = f"http://localhost:5000/{codigo}"

    # Mostrar a página com o resultado
    return render_template("index.html", url_curto=url_curto, url_original=url_original)


# ============================================================
# 6. ROTA DE REDIRECIONAMENTO
# ============================================================
# <codigo> é uma variável dinâmica na URL
# Ex: /aB3kZ9 → codigo = "aB3kZ9"
@app.route("/<codigo>")
def redirecionar(codigo):
    """
    Recebe o código curto, procura o URL original
    na base de dados e redireciona o utilizador.
    """
    with sqlite3.connect(DATABASE) as conn:
        # Procura o URL original pelo código curto
        resultado = conn.execute(
            "SELECT original_url FROM urls WHERE short_code = ?", (codigo,)
        ).fetchone()

    if resultado:
        # resultado é uma tuple → resultado[0] é o URL original
        # redirect() envia o utilizador para esse URL
        return redirect(resultado[0])
    else:
        # Se o código não existe, mostra erro 404
        return "URL não encontrado!", 404


# ============================================================
# 7. INICIAR O SERVIDOR
# ============================================================
if __name__ == "__main__":
    # Criar a tabela antes de iniciar o servidor
    criar_tabela()

    # debug=True → mostra erros detalhados no browser durante desenvolvimento
    # port=5000  → o servidor fica disponível em http://localhost:5000
    app.run(debug=True, port=5000)
