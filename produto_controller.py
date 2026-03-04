from Models.produto_models import Produto

lista_produtos = []

def criar_produto(data):
    nome = data.get("nome")
    categoria = data.get("categoria")
    preco = data.get("preco")

    if not nome or not categoria or not preco:
        return {"erro": "Preencha todos os campos!"}, 400

    novo_produto = Produto(nome, categoria, preco)
    lista_produtos.append(novo_produto)

    return {
        "mensagem": "Produto cadastrado com sucesso!",
        "produto": novo_produto.to_dict()
    }, 201


def listar_produtos():
    return [produto.to_dict() for produto in lista_produtos]