import os

from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, session

from db.conexao import conectar
from rotas.auth import auth
from rotas.categorias import categorias
from rotas.lancamentos import lancamentos

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")
app.register_blueprint(auth)
app.register_blueprint(categorias)
app.register_blueprint(lancamentos)


@app.get("/")
def inicio():
    """Quem está logado vai para o painel; os outros, para o login."""
    return redirect("/painel" if "id_usuario" in session else "/login")


@app.get("/login")
def pagina_login():
    return app.send_static_file("login.html")


@app.get("/cadastro")
def pagina_cadastro():
    return app.send_static_file("cadastro.html")


@app.get("/painel")
def pagina_painel():
    return app.send_static_file("painel.html")


@app.get("/api/saude")
def saude():
    """Rota de teste: confere se o sistema consegue falar com o banco."""
    conexao = None
    try:
        conexao = conectar()
        with conexao.cursor() as cursor:
            cursor.execute("SELECT count(*) FROM usuario")
            total = cursor.fetchone()[0]
        return jsonify(status="ok", banco="conectado", usuarios=total)
    except Exception as erro:
        return jsonify(status="erro", mensagem=str(erro)), 500
    finally:
        if conexao is not None:
            conexao.close()


if __name__ == "__main__":
    app.run(debug=True)
