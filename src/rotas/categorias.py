from flask import Blueprint, jsonify, session

from db.conexao import conectar
from rotas.auth import erro, login_obrigatorio

categorias = Blueprint("categorias", __name__)


@categorias.get("/api/categorias")
@login_obrigatorio
def listar_categorias():
    """Lista as categorias do usuário logado (usada no formulário de lançamento)."""
    conexao = None
    try:
        conexao = conectar()
        with conexao.cursor() as cursor:
            cursor.execute(
                "SELECT id_categoria, nome FROM categoria "
                "WHERE id_usuario = %s ORDER BY nome",
                (session["id_usuario"],),
            )
            lista = [{"id_categoria": c[0], "nome": c[1]} for c in cursor.fetchall()]
        return jsonify(status="ok", categorias=lista)
    except Exception:
        return erro("Não foi possível carregar as categorias.", 500)
    finally:
        if conexao is not None:
            conexao.close()
