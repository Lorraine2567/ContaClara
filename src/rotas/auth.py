import re

from flask import Blueprint, jsonify, request
from psycopg2 import errors
from werkzeug.security import generate_password_hash

from db.conexao import conectar

auth = Blueprint("auth", __name__)

# Formato básico de e-mail: algo@dominio.ext
PADRAO_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# Categorias que toda conta nova recebe
CATEGORIAS_PADRAO = ["Moradia", "Alimentação", "Transporte", "Lazer", "Compras", "Saúde"]


def erro(mensagem, codigo=400):
    """Monta a resposta padrão de erro."""
    return jsonify(status="erro", mensagem=mensagem), codigo


@auth.post("/api/cadastro")
def cadastro():
    dados = request.get_json(silent=True) or {}

    nome = dados.get("nome")
    email = dados.get("email")
    senha = dados.get("senha")

    nome = nome.strip() if isinstance(nome, str) else ""
    email = email.strip() if isinstance(email, str) else ""

    if not nome or len(nome) > 100:
        return erro("Informe o nome (até 100 caracteres).")
    if not PADRAO_EMAIL.match(email) or len(email) > 150:
        return erro("Informe um e-mail válido.")
    if not isinstance(senha, str) or len(senha) < 8:
        return erro("A senha precisa ter pelo menos 8 caracteres.")

    # A senha nunca é guardada: só o hash (uma "impressão digital" dela)
    senha_hash = generate_password_hash(senha)

    conexao = None
    try:
        conexao = conectar()
        with conexao.cursor() as cursor:
            cursor.execute(
                "INSERT INTO usuario (nome, email, senha_hash) "
                "VALUES (%s, %s, %s) RETURNING id_usuario",
                (nome, email, senha_hash),
            )
            id_usuario = cursor.fetchone()[0]

            for categoria in CATEGORIAS_PADRAO:
                cursor.execute(
                    "INSERT INTO categoria (id_usuario, nome) VALUES (%s, %s)",
                    (id_usuario, categoria),
                )
        # Só aqui tudo é gravado de verdade (usuário e categorias juntos)
        conexao.commit()
        return jsonify(status="ok", mensagem="Conta criada.", id_usuario=id_usuario), 201
    except errors.UniqueViolation:
        conexao.rollback()
        return erro("Este e-mail já tem uma conta.", 409)
    except Exception:
        if conexao is not None:
            conexao.rollback()
        return erro("Não foi possível criar a conta.", 500)
    finally:
        if conexao is not None:
            conexao.close()