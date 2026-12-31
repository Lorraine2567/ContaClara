from datetime import date
from decimal import Decimal, InvalidOperation

from flask import Blueprint, jsonify, request, session

from db.conexao import conectar
from rotas.auth import erro, login_obrigatorio

lancamentos = Blueprint("lancamentos", __name__)

TIPOS = ("Receita", "Despesa")
CLASSIFICACOES = ("Fixa", "Variável")
VALOR_MAXIMO = Decimal("99999999.99")  # limite da coluna NUMERIC(10,2)


def ler_valor(bruto):
    """Converte o valor recebido em Decimal com 2 casas. Devolve None se for inválido."""
    if isinstance(bruto, bool) or not isinstance(bruto, (int, float, str)):
        return None
    try:
        valor = Decimal(str(bruto).strip().replace(",", "."))
    except InvalidOperation:
        return None
    if not valor.is_finite() or valor != valor.quantize(Decimal("0.01")):
        return None  # mais de 2 casas decimais
    if valor <= 0 or valor > VALOR_MAXIMO:
        return None
    return valor.quantize(Decimal("0.01"))


def validar(dados, cursor, id_usuario):
    """Confere os dados de um lançamento.

    Devolve (valores, None) se estiver tudo certo ou (None, mensagem) se houver erro.
    """
    tipo = dados.get("tipo")
    if tipo not in TIPOS:
        return None, "Informe o tipo: Receita ou Despesa."

    valor = ler_valor(dados.get("valor"))
    if valor is None:
        return None, "Informe um valor maior que zero, com no máximo 2 casas decimais."

    data_texto = dados.get("data")
    try:
        data_lancamento = date.fromisoformat(data_texto)
    except (TypeError, ValueError):
        return None, "Informe uma data válida."

    descricao = dados.get("descricao")
    descricao = descricao.strip() if isinstance(descricao, str) else ""
    if not descricao or len(descricao) > 100:
        return None, "Informe a descrição (até 100 caracteres)."

    id_categoria = None
    classificacao = None
    if tipo == "Despesa":
        classificacao = dados.get("classificacao")
        if classificacao not in CLASSIFICACOES:
            return None, "Classifique a despesa como Fixa ou Variável."

        id_categoria = dados.get("id_categoria")
        if isinstance(id_categoria, bool) or not isinstance(id_categoria, int):
            return None, "Escolha a categoria da despesa."
        # A categoria precisa ser do próprio usuário
        cursor.execute(
            "SELECT 1 FROM categoria WHERE id_categoria = %s AND id_usuario = %s",
            (id_categoria, id_usuario),
        )
        if cursor.fetchone() is None:
            return None, "Categoria inválida."

    return (tipo, classificacao, descricao, valor, data_lancamento, id_categoria), None


def montar(linha):
    """Transforma uma linha do banco em um dicionário para o JSON."""
    return {
        "id_lancamento": linha[0],
        "tipo": linha[1],
        "classificacao": linha[2],
        "descricao": linha[3],
        "valor": float(linha[4]),
        "data": linha[5].isoformat(),
        "id_categoria": linha[6],
        "categoria": linha[7],
    }


COLUNAS = (
    "l.id_lancamento, l.tipo, l.classificacao, l.descricao, l.valor, "
    "l.data_lancamento, l.id_categoria, c.nome"
)


@lancamentos.post("/api/lancamentos")
@login_obrigatorio
def criar():
    dados = request.get_json(silent=True) or {}
    id_usuario = session["id_usuario"]

    conexao = None
    try:
        conexao = conectar()
        with conexao.cursor() as cursor:
            valores, mensagem = validar(dados, cursor, id_usuario)
            if mensagem:
                return erro(mensagem)
            tipo, classificacao, descricao, valor, data_lancamento, id_categoria = valores
            cursor.execute(
                "INSERT INTO lancamento (id_usuario, id_categoria, tipo, classificacao, "
                "descricao, valor, data_lancamento) "
                "VALUES (%s, %s, %s, %s, %s, %s, %s) RETURNING id_lancamento",
                (id_usuario, id_categoria, tipo, classificacao, descricao, valor, data_lancamento),
            )
            id_lancamento = cursor.fetchone()[0]
        conexao.commit()
        return jsonify(status="ok", mensagem="Lançamento salvo.", id_lancamento=id_lancamento), 201
    except Exception:
        if conexao is not None:
            conexao.rollback()
        return erro("Não foi possível salvar o lançamento.", 500)
    finally:
        if conexao is not None:
            conexao.close()


@lancamentos.get("/api/lancamentos")
@login_obrigatorio
def listar():
    """Lista os lançamentos do usuário. Opcional: ?mes=2026-12 filtra por mês."""
    mes = request.args.get("mes")
    filtro = ""
    parametros = [session["id_usuario"]]
    if mes:
        try:
            inicio = date.fromisoformat(mes + "-01")
        except ValueError:
            return erro("Mês inválido. Use o formato AAAA-MM, por exemplo 2026-12.")
        filtro = " AND l.data_lancamento >= %s AND l.data_lancamento < %s"
        proximo = date(inicio.year + (inicio.month == 12), inicio.month % 12 + 1, 1)
        parametros += [inicio, proximo]

    conexao = None
    try:
        conexao = conectar()
        with conexao.cursor() as cursor:
            cursor.execute(
                f"SELECT {COLUNAS} FROM lancamento l "
                "LEFT JOIN categoria c ON c.id_categoria = l.id_categoria "
                f"WHERE l.id_usuario = %s{filtro} "
                "ORDER BY l.data_lancamento DESC, l.id_lancamento DESC LIMIT 500",
                parametros,
            )
            lista = [montar(linha) for linha in cursor.fetchall()]
        return jsonify(status="ok", lancamentos=lista)
    except Exception:
        return erro("Não foi possível carregar os lançamentos.", 500)
    finally:
        if conexao is not None:
            conexao.close()


@lancamentos.put("/api/lancamentos/<int:id_lancamento>")
@login_obrigatorio
def editar(id_lancamento):
    dados = request.get_json(silent=True) or {}
    id_usuario = session["id_usuario"]

    conexao = None
    try:
        conexao = conectar()
        with conexao.cursor() as cursor:
            valores, mensagem = validar(dados, cursor, id_usuario)
            if mensagem:
                return erro(mensagem)
            tipo, classificacao, descricao, valor, data_lancamento, id_categoria = valores
            # O "AND id_usuario" garante que ninguém edita lançamento de outra pessoa
            cursor.execute(
                "UPDATE lancamento SET id_categoria = %s, tipo = %s, classificacao = %s, "
                "descricao = %s, valor = %s, data_lancamento = %s "
                "WHERE id_lancamento = %s AND id_usuario = %s",
                (id_categoria, tipo, classificacao, descricao, valor, data_lancamento,
                 id_lancamento, id_usuario),
            )
            if cursor.rowcount == 0:
                conexao.rollback()
                return erro("Lançamento não encontrado.", 404)
        conexao.commit()
        return jsonify(status="ok", mensagem="Lançamento atualizado.")
    except Exception:
        if conexao is not None:
            conexao.rollback()
        return erro("Não foi possível atualizar o lançamento.", 500)
    finally:
        if conexao is not None:
            conexao.close()


@lancamentos.delete("/api/lancamentos/<int:id_lancamento>")
@login_obrigatorio
def excluir(id_lancamento):
    conexao = None
    try:
        conexao = conectar()
        with conexao.cursor() as cursor:
            cursor.execute(
                "DELETE FROM lancamento WHERE id_lancamento = %s AND id_usuario = %s",
                (id_lancamento, session["id_usuario"]),
            )
            if cursor.rowcount == 0:
                conexao.rollback()
                return erro("Lançamento não encontrado.", 404)
        conexao.commit()
        return jsonify(status="ok", mensagem="Lançamento excluído.")
    except Exception:
        if conexao is not None:
            conexao.rollback()
        return erro("Não foi possível excluir o lançamento.", 500)
    finally:
        if conexao is not None:
            conexao.close()
