class VendaItem:

  def __init__(self, id, qtd, preco, id_venda=0, id_produto=0):
    self.set_id(id)
    self.set_qtd(qtd)
    self.set_preco(preco)
    self.set_id_venda(id_venda)
    self.set_id_produto(id_produto)

  def __str__(self):
    return (f"{self._id} - Qtd: {self._qtd} - Preço: R$ {self._preco:.2f} - Venda:"
        f" {self._id_venda} - Produto: {self._id_produto}")

  def set_id(self, id):
    if id < 0:
      raise ValueError("Id deve ser positivo")
    self._id = id

  def set_qtd(self, qtd):
    if qtd <= 0:
      raise ValueError("Quantidade deve ser maior que zero")
    self._qtd = qtd

  def set_preco(self, preco):
    if preco < 0:
      raise ValueError("Preço não pode ser negativo")
    self._preco = preco

  def set_id_venda(self, id_venda):
    if id_venda < 0:
      raise ValueError("Id da venda deve ser positivo")
    self._id_venda = id_venda

  def set_id_produto(self, id_produto):
    if id_produto < 0:
      raise ValueError("Id do produto deve ser positivo")
    self._id_produto = id_produto

  def get_id(self):
    return self._id

  def get_qtd(self):
    return self._qtd

  def get_preco(self):
    return self._preco

  def get_id_venda(self):
    return self._id_venda

  def get_id_produto(self):
    return self._id_produto

  def to_json(self):
    return {
        "id": self._id,
        "qtd": self._qtd,
        "preco": self._preco,
        "id_venda": self._id_venda,
        "id_produto": self._id_produto,
    }

  @staticmethod
  def from_json(dic):
    return VendaItem(
        dic["id"],
        dic["qtd"],
        dic["preco"],
        dic.get("id_venda", 0),
        dic.get("id_produto", 0),
    )
