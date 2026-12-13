from datetime import datetime
from models.avaliacao import Avaliacao
from models.avaliacaodao import AvaliacaoDAO
from models.categoria import Categoria
from models.categoriadao import CategoriaDAO
from models.cliente import Cliente
from models.clientedao import ClienteDAO
from models.entregador import Entregador
from models.entregadordao import EntregadorDAO
from models.produto import Produto
from models.produtodao import ProdutoDAO
from models.venda import Venda
from models.vendadao import VendaDAO
from models.vendaitem import VendaItem
from models.vendaitemdao import VendaItemDAO

class Service:

  # --- CLIENTE E AUTENTICAÇÃO ---
  @staticmethod
  def cliente_criar_admin():
    for c in ClienteDAO().listar():
      if c.get_email() == "admin":
        return
    Service.cliente_inserir("admin", "admin", "0000-0000", "1234")

  @staticmethod
  def cliente_autenticar(email, senha):
    for c in ClienteDAO().listar():
      if c.get_email() == email and c.get_senha() == senha:
        return {
            "id": c.get_id(),
            "nome": c.get_nome(),
            "perfil": "admin" if c.get_email() == "admin" else "cliente",
        }
    for e in EntregadorDAO().listar():
      if e.get_email() == email and e.get_senha() == senha:
        return {
            "id": e.get_id(),
            "nome": e.get_nome(),
            "perfil": "entregador",
        }
    return None

  @staticmethod
  def cliente_inserir(nome, email, fone, senha="1234"):
    if email == "":
      raise ValueError("E-mail deve ser informado")
    for c in ClienteDAO().listar():
      if c.get_email().lower() == email.lower():
        raise ValueError("Já existe um cliente cadastrado com este e-mail")
    for e in EntregadorDAO().listar():
      if e.get_email().lower() == email.lower():
        raise ValueError("Este e-mail já está em uso por um entregador")
    clientes = ClienteDAO().listar()
    novo_id = max([c.get_id() for c in clientes], default=0) + 1
    obj = Cliente(novo_id, nome, email, fone, senha)
    ClienteDAO().inserir(obj)

  @staticmethod
  def cliente_listar():
    return ClienteDAO().listar()

  @staticmethod
  def cliente_listar_id(id):
    return ClienteDAO().listar_id(id)

  @staticmethod
  def cliente_atualizar(id, nome, email, fone, senha="1234"):
    if email == "":
      raise ValueError("E-mail deve ser informado")
    for c in ClienteDAO().listar():
      if c.get_email().lower() == email.lower() and c.get_id() != id:
        raise ValueError("Já existe outro cliente cadastrado com este e-mail")
    obj = Cliente(id, nome, email, fone, senha)
    ClienteDAO().atualizar(obj)

  @staticmethod
  def cliente_excluir(id):
    for v in VendaDAO().listar():
      if v.get_id_cliente() == id:
        raise ValueError(
            "Não é possível excluir cliente com carrinho ou vendas cadastradas"
        )
    ClienteDAO().excluir(id)

  # --- ENTREGADOR ---
  @staticmethod
  def entregador_inserir(nome, email, fone, senha, veiculo):
    if email == "":
      raise ValueError("E-mail deve ser informado")
    for e in EntregadorDAO().listar():
      if e.get_email().lower() == email.lower():
        raise ValueError("Já existe um entregador cadastrado com este e-mail")
    for c in ClienteDAO().listar():
      if c.get_email().lower() == email.lower():
        raise ValueError("Este e-mail já está em uso por um cliente")
    entregadores = EntregadorDAO().listar()
    novo_id = max([e.get_id() for e in entregadores], default=0) + 1
    obj = Entregador(novo_id, nome, email, fone, senha, veiculo)
    EntregadorDAO().inserir(obj)

  @staticmethod
  def entregador_listar():
    return EntregadorDAO().listar()

  @staticmethod
  def entregador_listar_id(id):
    return EntregadorDAO().listar_id(id)

  @staticmethod
  def entregador_atualizar(id, nome, email, fone, senha, veiculo):
    if email == "":
      raise ValueError("E-mail deve ser informado")
    for e in EntregadorDAO().listar():
      if e.get_email().lower() == email.lower() and e.get_id() != id:
        raise ValueError("Já existe outro entregador cadastrado com este e-mail")
    obj = Entregador(id, nome, email, fone, senha, veiculo)
    EntregadorDAO().atualizar(obj)

  @staticmethod
  def entregador_excluir(id):
    for v in VendaDAO().listar():
      if v.get_id_entregador() == id:
        raise ValueError(
            "Não é possível excluir entregador que possui entregas atribuídas"
        )
    EntregadorDAO().excluir(id)

  # --- CATEGORIA ---
  @staticmethod
  def categoria_inserir(descricao):
    if descricao == "":
      raise ValueError("Descrição deve ser informada")
    for cat in CategoriaDAO().listar():
      if cat.get_descricao().lower() == descricao.lower():
        raise ValueError("Já existe uma categoria com esta descrição")
    categorias = CategoriaDAO().listar()
    novo_id = max([c.get_id() for c in categorias], default=0) + 1
    obj = Categoria(novo_id, descricao)
    CategoriaDAO().inserir(obj)

  @staticmethod
  def categoria_listar():
    return CategoriaDAO().listar()

  @staticmethod
  def categoria_listar_id(id):
    return CategoriaDAO().listar_id(id)

  @staticmethod
  def categoria_atualizar(id, descricao):
    if descricao == "":
      raise ValueError("Descrição deve ser informada")
    for cat in CategoriaDAO().listar():
      if cat.get_descricao().lower() == descricao.lower() and cat.get_id() != id:
        raise ValueError("Já existe outra categoria com esta descrição")
    obj = Categoria(id, descricao)
    CategoriaDAO().atualizar(obj)

  @staticmethod
  def categoria_excluir(id):
    for p in ProdutoDAO().listar():
      if p.get_id_categoria() == id:
        raise ValueError(
            "Não é possível excluir categoria que possui produtos cadastrados"
        )
    CategoriaDAO().excluir(id)

  # --- PRODUTO ---
  @staticmethod
  def produto_inserir(descricao, preco, estoque, idCategoria, imagem=""):
    if descricao == "":
      raise ValueError("Descrição deve ser informada")
    for p in ProdutoDAO().listar():
      if p.get_descricao().lower() == descricao.lower():
        raise ValueError("Já existe um produto com esta descrição")
    produtos = ProdutoDAO().listar()
    novo_id = max([p.get_id() for p in produtos], default=0) + 1
    obj = Produto(novo_id, descricao, preco, estoque, idCategoria, imagem)
    ProdutoDAO().inserir(obj)

  @staticmethod
  def produto_listar():
    return ProdutoDAO().listar()

  @staticmethod
  def produto_listar_id(id):
    return ProdutoDAO().listar_id(id)

  @staticmethod
  def produto_atualizar(id, descricao, preco, estoque, idCategoria, imagem=""):
    if descricao == "":
      raise ValueError("Descrição deve ser informada")
    for p in ProdutoDAO().listar():
      if p.get_descricao().lower() == descricao.lower() and p.get_id() != id:
        raise ValueError("Já existe outro produto com esta descrição")
    obj = Produto(id, descricao, preco, estoque, idCategoria, imagem)
    ProdutoDAO().atualizar(obj)

  @staticmethod
  def produto_excluir(id):
    for item in VendaItemDAO().listar():
      if item.get_id_produto() == id:
        raise ValueError(
            "Não é possível excluir produto incluído em carrinho ou vendido"
        )
    ProdutoDAO().excluir(id)

  @staticmethod
  def produto_reajustar(percentual):
    if percentual == 0:
      raise ValueError("O percentual de reajuste não pode ser zero")
    dao = ProdutoDAO()
    for p in dao.listar():
      novo_preco = p.get_preco() * (1 + percentual / 100)
      if novo_preco < 0:
        raise ValueError(
            f"O reajuste deixaria o preço do produto '{p.get_descricao()}' negativo"
        )
      p.set_preco(novo_preco)
      dao.atualizar(p)

  # --- CARRINHO, VENDAS E ENTREGAS ---
  @staticmethod
  def _obter_carrinho_ativo(id_cliente):
    for v in VendaDAO().listar():
      if v.get_id_cliente() == id_cliente and v.get_carrinho():
        return v
    return None

  @staticmethod
  def inserir_no_carrinho(id_cliente, id_produto, qtd):
    if qtd <= 0:
      raise ValueError("Quantidade deve ser maior que zero")
    prod = ProdutoDAO().listar_id(id_produto)
    if prod is None:
      raise ValueError("Produto não encontrado")
    if prod.get_estoque() < qtd:
      raise ValueError("Estoque insuficiente para a quantidade informada")

    venda_dao = VendaDAO()
    carrinho = Service._obter_carrinho_ativo(id_cliente)
    if carrinho is None:
      novo_id_venda = max([v.get_id() for v in venda_dao.listar()], default=0) + 1
      carrinho = Venda(
          novo_id_venda,
          data=datetime.now(),
          carrinho=True,
          total=0.0,
          id_cliente=id_cliente,
          id_entregador=0,
          situacao="Pedido realizado",
      )
      venda_dao.inserir(carrinho)

    item_dao = VendaItemDAO()
    novo_id_item = max([i.get_id() for i in item_dao.listar()], default=0) + 1
    item = VendaItem(
        novo_id_item, qtd, prod.get_preco(), carrinho.get_id(), id_produto
    )
    item_dao.inserir(item)

    itens = [
        i for i in item_dao.listar() if i.get_id_venda() == carrinho.get_id()
    ]
    novo_total = sum(i.get_qtd() * i.get_preco() for i in itens)
    carrinho.set_total(novo_total)
    venda_dao.atualizar(carrinho)

  @staticmethod
  def visualizar_carrinho(id_cliente):
    carrinho = Service._obter_carrinho_ativo(id_cliente)
    if carrinho is None:
      return None, []
    itens = [
        i
        for i in VendaItemDAO().listar()
        if i.get_id_venda() == carrinho.get_id()
    ]
    return carrinho, itens

  @staticmethod
  def listar_itens_venda(id_venda):
    return [
        i for i in VendaItemDAO().listar() if i.get_id_venda() == id_venda
    ]

  @staticmethod
  def comprar_carrinho(id_cliente):
    carrinho, itens = Service.visualizar_carrinho(id_cliente)
    if carrinho is None or len(itens) == 0:
      raise ValueError("O carrinho está vazio")

    prod_dao = ProdutoDAO()
    for item in itens:
      prod = prod_dao.listar_id(item.get_id_produto())
      if prod is None:
        raise ValueError("Produto não encontrado")
      if prod.get_estoque() - item.get_qtd() < 0:
        raise ValueError(
            f"Estoque insuficiente para o produto '{prod.get_descricao()}'"
        )

    for item in itens:
      prod = prod_dao.listar_id(item.get_id_produto())
      prod.set_estoque(prod.get_estoque() - item.get_qtd())
      prod_dao.atualizar(prod)

    novo_total = sum(i.get_qtd() * i.get_preco() for i in itens)
    carrinho.set_data(datetime.now())
    carrinho.set_total(novo_total)
    carrinho.set_carrinho(False)
    carrinho.set_situacao("Pedido realizado")
    VendaDAO().atualizar(carrinho)

  @staticmethod
  def listar_minhas_compras(id_cliente):
    return [
        v
        for v in VendaDAO().listar()
        if v.get_id_cliente() == id_cliente and not v.get_carrinho()
    ]

  @staticmethod
  def listar_vendas():
    return [v for v in VendaDAO().listar() if not v.get_carrinho()]

  @staticmethod
  def distribuir_entrega(id_venda, id_entregador):
    venda_dao = VendaDAO()
    venda = venda_dao.listar_id(id_venda)
    if venda is None or venda.get_carrinho():
      raise ValueError("Pedido não encontrado")
    if id_entregador <= 0 or EntregadorDAO().listar_id(id_entregador) is None:
      raise ValueError("Entregador inválido")
    venda.set_id_entregador(id_entregador)
    venda.set_situacao("Pedido enviado")
    venda_dao.atualizar(venda)

  @staticmethod
  def listar_minhas_entregas(id_entregador):
    return [
        v
        for v in VendaDAO().listar()
        if not v.get_carrinho() and v.get_id_entregador() == id_entregador
    ]

  @staticmethod
  def confirmar_entrega(id_venda, id_entregador):
    venda_dao = VendaDAO()
    venda = venda_dao.listar_id(id_venda)
    if venda is None or venda.get_carrinho():
      raise ValueError("Pedido não encontrado")
    if venda.get_id_entregador() != id_entregador:
      raise ValueError("Este pedido não pertence a este entregador")
    venda.set_situacao("Pedido entregue")
    venda_dao.atualizar(venda)

  # --- AVALIAÇÕES (ITEM XII) ---
  @staticmethod
  def avaliar_produto(id_cliente, id_produto, nota, comentario=""):
    if ProdutoDAO().listar_id(id_produto) is None:
      raise ValueError("Produto não encontrado")
    avaliacoes = AvaliacaoDAO().listar()
    novo_id = max([a.get_id() for a in avaliacoes], default=0) + 1
    obj = Avaliacao(novo_id, id_cliente, id_produto, int(nota), comentario)
    AvaliacaoDAO().inserir(obj)

  @staticmethod
  def listar_avaliacoes_produto(id_produto):
    return [
        a for a in AvaliacaoDAO().listar() if a.get_id_produto() == id_produto
    ]
