from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Agenda Corporativa</title>
</head>
<body>
<h1>MicroCrédito Catarinense</h1>
<h3>Agenda Corporativa</h3>
<a href="/login_adm">Login ADM</a>
<a href="/cadastro_adm">Cadastro ADM</a>
<a href="/cadastro_compromisso">Cadastro Compromisso</a>
<a href="/consulta_agenda">Consulta Agenda</a>
<a href="/usuario">Acesso Usuário</a>
</body>
</html>"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/login_adm')
def login_adm():
    return '<h1>Login ADM</h1>'

@app.route('/cadastro_adm')
def cadastro_adm():
    return '<h1>Cadastro ADM</h1>'

@app.route('/cadastro_compromisso')
def cadastro_compromisso():
    return '<h1>Cadastro Compromisso</h1>'

@app.route('/consulta_agenda')
def consulta_agenda():
    return '<h1>Consulta Agenda</h1>'

@app.route('/usuario')
def usuario():
    return '<h1>Acesso Usuário</h1>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
