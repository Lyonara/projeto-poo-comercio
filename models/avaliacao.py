class Avaliacao:

  def __init__(self, id, id_cliente, id_produto, nota, comentario=""):
    self.set_id(id)
    self.set_id_cliente(id_cliente)
    self.set_id_produto(id_produto)
    self.set_nota(nota)
    self.set_comentario(comentario)

  def __str__(self):
    return (
        f"{self._id} - Prod: {self._id_produto} - Nota: {self._nota}/5 -"
        f" {self._comentario}"
    )

  def set_id(self, id):
    if id < 0:
      raise ValueError("Id deve ser positivo")
    self._id = id

  def set_id_cliente(self, id_cliente):
    if id_cliente < 0:
      raise ValueError("Id do cliente deve ser positivo")
    self._id_cliente = id_cliente

  def set_id_produto(self, id_produto):
    if id_produto < 0:
      raise ValueError("Id do produto deve ser positivo")
    self._id_produto = id_produto

  def set_nota(self, nota):
    if nota < 1 or nota > 5:
      raise ValueError("Nota deve estar entre 1 e 5")
    self._nota = nota

  def set_comentario(self, comentario):
    self._comentario = comentario if comentario is not None else ""

  def get_id(self):
    return self._id

  def get_id_cliente(self):
    return self._id_cliente

  def get_id_produto(self):
    return self._id_produto

  def get_nota(self):
    return self._nota

  def get_comentario(self):
    return self._comentario

  def to_json(self):
    return {
        "id": self._id,
        "id_cliente": self._id_cliente,
        "id_produto": self._id_produto,
        "nota": self._nota,
        "comentario": self._comentario,
    }

  @staticmethod
  def from_json(dic):
    return Avaliacao(
        dic["id"],
        dic["id_cliente"],
        dic["id_produto"],
        dic["nota"],
        dic.get("comentario", ""),
    )
