from service import Service
import streamlit as st
from templates.abrircontaui import AbrirContaUI
from templates.comprarcarrinhoui import ComprarCarrinhoUI
from templates.inserirprodutocarrinhoui import InserirProdutoCarrinhoUI
from templates.listarasvendasui import ListarAsVendasUI
from templates.listarminhascomprasui import ListarMinhasComprasUI
from templates.listarprodutosui import ListarProdutosUI
from templates.loginui import LoginUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterclienteui import ManterClienteUI
from templates.manterprodutoui import ManterProdutoUI
from templates.perfilclienteui import PerfilClienteUI
from templates.reajustarprecoui import ReajustarProdutoUI
from templates.visualizarcarrinhoui import VisualizarCarrinhoUI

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
            "Meus Dados",
            "Listar Produtos",
            "Inserir Produto no Carrinho",
            "Visualizar Carrinho",
            "Comprar Carrinho",
            "Listar Minhas Compras",
        ],)
    
    if op == "Meus Dados":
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

  @staticmethod
  def menu_admin():
    op = st.sidebar.selectbox(
        "Menu",
        [
            "Cadastro de Clientes",
            "Cadastro de Categorias",
            "Cadastro de Produtos",
            "Reajustar Preços",
            "Listar as Vendas",
        ],)
    
    if op == "Cadastro de Clientes":
      ManterClienteUI.main()
    elif op == "Cadastro de Categorias":
      ManterCategoriaUI.main()
    elif op == "Cadastro de Produtos":
      ManterProdutoUI.main()
    elif op == "Reajustar Preços":
      ReajustarProdutoUI.main()
    elif op == "Listar as Vendas":
      ListarAsVendasUI.main()

  @staticmethod
  def sair_do_sistema():
    if st.sidebar.button("Sair"):
      del st.session_state["usuario_id"]
      del st.session_state["usuario_nome"]
      st.rerun()

  @staticmethod
  def sidebar():
    if "usuario_id" not in st.session_state:
      IndexUI.menu_visitante()
    else:
      admin = st.session_state["usuario_nome"] == "admin"
      st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
      if admin:
        IndexUI.menu_admin()
      else:
        IndexUI.menu_cliente()
      IndexUI.sair_do_sistema()

  @staticmethod
  def main():
    Service.cliente_criar_admin()
    IndexUI.sidebar()


if __name__ == "__main__":
  IndexUI.main()