from models.categoria import Categoria
from models.dao import DAO

class CategoriaDAO(DAO):

  def __init__(self):
    super().__init__("categorias.json", Categoria)

  def listar(self):
    objetos = super().listar()
    objetos.sort(key=lambda x: x.get_descricao())
    return objetos