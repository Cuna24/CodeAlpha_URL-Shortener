# 🔗 URL Shortener — CodeAlpha Task 1

Projeto desenvolvido durante o estágio de Backend Development na CodeAlpha.

## 🛠️ Tecnologias
- **Python 3** — linguagem de programação
- **Flask** — framework web leve para criar o servidor
- **SQLite** — base de dados local (ficheiro .db)
- **HTML + CSS + Jinja2** — frontend simples

## 📁 Estrutura
```
CodeAlpha_URLShortener/
├── app.py              ← servidor Flask principal
├── database.db         ← base de dados (criada automaticamente)
├── requirements.txt    ← dependências do projeto
└── templates/
    └── index.html      ← página web (frontend)
```

## ⚙️ Como correr

### 1. Instalar dependências
```bash
pip install flask
```

### 2. Iniciar o servidor
```bash
python app.py
```

### 3. Abrir no browser
```
http://localhost:5000
```

## 🔄 Como funciona
1. O utilizador cola um URL longo no formulário
2. O Flask gera um código aleatório de 6 caracteres (ex: `aB3kZ9`)
3. O par (código, URL original) é guardado na base de dados SQLite
4. O utilizador recebe o link curto: `http://localhost:5000/aB3kZ9`
5. Ao aceder ao link curto, o Flask procura o URL original e redireciona

## 📡 Rotas da API
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Página inicial |
| POST | `/shorten` | Encurta um URL |
| GET | `/<codigo>` | Redireciona para o URL original |
