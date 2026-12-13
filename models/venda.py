from datetime import datetime

class Venda:

  SITUACOES = ["Pedido realizado", "Pedido enviado", "Pedido entregue"]

  def __init__(
      self,
      id,
      data=None,
      carrinho=False,
      total=0.0,
      id_cliente=0,
      id_entregador=0,
      situacao="Pedido realizado",
  ):
    self.set_id(id)
    self.set_data(data if data is not None else datetime.now())
    self.set_carrinho(carrinho)
    self.set_total(total)
    self.set_id_cliente(id_cliente)
    self.set_id_entregador(id_entregador)
    self.set_situacao(situacao)

  def __str__(self):
    return (f"{self._id} - {self._data} - Total: R$ {self._total:.2f} - Cliente:"
        f" {self._id_cliente} - Situação: {self._situacao}")

  def set_id(self, id):
    if id < 0:
      raise ValueError("Id deve ser positivo")
    self._id = id

  def set_data(self, data):
    if data is None:
      raise ValueError("Data deve ser informada")
    if isinstance(data, datetime) and data > datetime.now():
      raise ValueError("Data da venda não pode estar no futuro")
    self._data = data

  def set_carrinho(self, carrinho):
    self._carrinho = bool(carrinho)

  def set_total(self, total):
    if total < 0:
      raise ValueError("Total não pode ser negativo")
    self._total = total

  def set_id_cliente(self, id_cliente):
    if id_cliente < 0:
      raise ValueError("Id do cliente deve ser positivo")
    self._id_cliente = id_cliente

  def set_id_entregador(self, id_entregador):
    if id_entregador < 0:
      raise ValueError("Id do entregador deve ser positivo")
    self._id_entregador = id_entregador

  def set_situacao(self, situacao):
    if situacao not in Venda.SITUACOES:
      raise ValueError("Situação do pedido inválida")
    self._situacao = situacao

  def get_id(self):
    return self._id

  def get_data(self):
    return self._data

  def get_carrinho(self):
    return self._carrinho

  def get_total(self):
    return self._total

  def get_id_cliente(self):
    return self._id_cliente

  def get_id_entregador(self):
    return self._id_entregador

  def get_situacao(self):
    return self._situacao

  def to_json(self):
    data_str = (
        self._data.isoformat()
        if isinstance(self._data, datetime)
        else str(self._data))
    
    return {
        "id": self._id,
        "data": data_str,
        "carrinho": self._carrinho,
        "total": self._total,
        "id_cliente": self._id_cliente,
        "id_entregador": self._id_entregador,
        "situacao": self._situacao,
    }

  @staticmethod
  def from_json(dic):
    data_val = dic.get("data")
    if isinstance(data_val, str):
      try:
        data_val = datetime.fromisoformat(data_val)
      except ValueError:
        pass
    return Venda(
        dic["id"],
        data_val,
        dic.get("carrinho", False),
        dic.get("total", 0.0),
        dic.get("id_cliente", 0),
        dic.get("id_entregador", 0),
        dic.get("situacao", "Pedido realizado"),
    )
