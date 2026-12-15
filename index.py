from service import Service
import streamlit as st
from templates.abrircontaui import AbrirContaUI
from templates.avaliarprodutoui import AvaliarProdutoUI
from templates.comprarcarrinhoui import ComprarCarrinhoUI
from templates.confirmarentregaui import ConfirmarEntregaUI
from templates.distribuirentregaui import DistribuirEntregaUI
from templates.inserirprodutocarrinhoui import InserirProdutoCarrinhoUI
from templates.listarasvendasui import ListarAsVendasUI
from templates.listarminhascomprasui import ListarMinhasComprasUI
from templates.listarprodutosui import ListarProdutosUI
from templates.loginui import LoginUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterclienteui import ManterClienteUI
from templates.manterentregadorui import ManterEntregadorUI
from templates.manterprodutoui import ManterProdutoUI
from templates.perfilclienteui import PerfilClienteUI
from templates.reajustarprecoui import ReajustarPrecoUI
from templates.visualizarcarrinhoui import VisualizarCarrinhoUI
from templates.visualizarminhasentregasui import VisualizarMinhasEntregasUI
from templates.listaravaliacoesui import ListarAvaliacoesUI

class IndexUI:

  @staticmethod
  def menu_visitante():
    op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
    if op == "Entrar no Sistema":
      LoginUI.main()
    elif op == "Abrir Conta":
      AbrirContaUI.main()

  @staticmethod
  def menu_cliente():
    op = st.sidebar.selectbox(
        "Menu",
        [
            "Visualizar Perfil",
            "Listar Produtos",
            "Inserir Produto no Carrinho",
            "Visualizar Carrinho",
            "Comprar Carrinho",
            "Listar Minhas Compras",
            "Avaliar Produto",
        ],
    )
    if op == "Visualizar Perfil":
      PerfilClienteUI.main()
    elif op == "Listar Produtos":
      ListarProdutosUI.main()
    elif op == "Inserir Produto no Carrinho":
      InserirProdutoCarrinhoUI.main()
    elif op == "Visualizar Carrinho":
      VisualizarCarrinhoUI.main()
    elif op == "Comprar Carrinho":
      ComprarCarrinhoUI.main()
    elif op == "Listar Minhas Compras":
      ListarMinhasComprasUI.main()
    elif op == "Avaliar Produto":
      AvaliarProdutoUI.main()

  @staticmethod
  def menu_entregador():
    op = st.sidebar.selectbox(
        "Menu",
        [
            "Visualizar Perfil",
            "Visualizar Minhas Entregas",
            "Confirmar Entrega",
        ],
    )
    if op == "Visualizar Perfil":
      PerfilClienteUI.main()
    elif op == "Visualizar Minhas Entregas":
      VisualizarMinhasEntregasUI.main()
    elif op == "Confirmar Entrega":
      ConfirmarEntregaUI.main()

  @staticmethod
  def menu_admin():
    op = st.sidebar.selectbox(
        "Menu",
        [
            "Cadastro de Clientes",
            "Cadastro de Categorias",
            "Cadastro de Produtos",
            "Cadastro de Entregadores",
            "Reajustar Preços",
            "Listar as Vendas",
            "Distribuir Entrega",
            "Listar Avaliações",
        ],
    )
    if op == "Cadastro de Clientes":
      ManterClienteUI.main()
    elif op == "Cadastro de Categorias":
      ManterCategoriaUI.main()
    elif op == "Cadastro de Produtos":
      ManterProdutoUI.main()
    elif op == "Cadastro de Entregadores":
      ManterEntregadorUI.main()
    elif op == "Reajustar Preços":
      ReajustarPrecoUI.main()
    elif op == "Listar as Vendas":
      ListarAsVendasUI.main()
    elif op == "Distribuir Entrega":
      DistribuirEntregaUI.main()
    elif op == "Listar Avaliações":
      ListarAvaliacoesUI.main()

  @staticmethod
  def sair_do_sistema():
    if st.sidebar.button("Sair"):
      for chave in ["usuario_id", "usuario_nome", "usuario_perfil"]:
        if chave in st.session_state:
          del st.session_state[chave]
      st.rerun()

  @staticmethod
  def sidebar():
    if "usuario_id" not in st.session_state:
      IndexUI.menu_visitante()
    else:
      perfil = st.session_state.get("usuario_perfil")
      if perfil is None:
        perfil = ("admin" if st.session_state["usuario_nome"] == "admin" else "cliente")
        
      st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
      if perfil == "admin":
        IndexUI.menu_admin()
      elif perfil == "entregador":
        IndexUI.menu_entregador()
      else:
        IndexUI.menu_cliente()
      IndexUI.sair_do_sistema()

  @staticmethod
  def main():
    Service.cliente_criar_admin()
    IndexUI.sidebar()


if __name__ == "__main__":
  IndexUI.main()