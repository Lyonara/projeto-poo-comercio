from models.avaliacao import Avaliacao
from models.dao import DAO

class AvaliacaoDAO(DAO):

  def __init__(self):
    super().__init__("avaliacoes.json", Avaliacao)