from models.cliente import Cliente
from models.dao import DAO

class ClienteDAO(DAO):

  def __init__(self):
    super().__init__("clientes.json", Cliente)

  def listar(self):
    objetos = super().listar()
    objetos.sort(key=lambda x: x.get_nome())
    return objetos