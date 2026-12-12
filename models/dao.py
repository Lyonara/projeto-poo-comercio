import json

class DAO:

  def __init__(self, arquivo, classe):
    self._arquivo = arquivo
    self._classe = classe
    self._objetos = []

  def inserir(self, obj):
    self._abrir()
    if len(self._objetos) == 0:
      novo_id = 1
    else:
      novo_id = max(self._objetos, key=lambda x: x.get_id()).get_id() + 1
    obj.set_id(novo_id)
    self._objetos.append(obj)
    self._salvar()

  def listar(self):
    self._abrir()
    return self._objetos

  def listar_id(self, id):
    self._abrir()
    for obj in self._objetos:
      if obj.get_id() == id:
        return obj
    return None

  def atualizar(self, obj):
    aux = self.listar_id(obj.get_id())
    if aux is not None:
      self._objetos.remove(aux)
      self._objetos.append(obj)
      self._salvar()

  def excluir(self, id):
    aux = self.listar_id(id)
    if aux is not None:
      self._objetos.remove(aux)
      self._salvar()

  def _abrir(self):
    self._objetos = []
    try:
      with open(self._arquivo, mode="r") as arquivo:
        list_dic = json.load(arquivo)
        for dic in list_dic:
          obj = self._classe.from_json(dic)
          self._objetos.append(obj)
    except FileNotFoundError:
      self._objetos = []

  def _salvar(self):
    with open(self._arquivo, mode="w") as arquivo:
      json.dump(self._objetos, arquivo, default=self._classe.to_json, indent=2)