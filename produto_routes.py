from flask import Blueprint, request, jsonify
from Controllers.produto_controller import criar_produto, listar_produtos

produto_bp = Blueprint("produto", __name__, url_prefix="/produtos")

@produto_bp.route("/", methods=["POST"])
def cadastrar():
    data = request.json
    resposta, status = criar_produto(data)
    return jsonify(resposta), status


@produto_bp.route("/", methods=["GET"])
def listar():
    return jsonify(listar_produtos())