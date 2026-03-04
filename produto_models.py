class Produto:
    def __init__(self, nome, categoria, preco):
        self.nome = nome
        self.categoria = categoria
        self.preco = preco

    def to_dict(self):
        return {
            "nome": self.nome,
            "categoria": self.categoria,
            "preco": self.preco
        }