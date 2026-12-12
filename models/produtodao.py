from models.dao import DAO
from models.produto import Produto

class ProdutoDAO(DAO):

  def __init__(self):
    super().__init__("produtos.json", Produto)

  def listar(self):
    objetos = super().listar()
    objetos.sort(key=lambda x: x.get_descricao())
    return objetos