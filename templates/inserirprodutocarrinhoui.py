import time
from service import Service
import streamlit as st

class InserirProdutoCarrinhoUI:

  @staticmethod
  def main():
    st.header("Inserir Produto no Carrinho")
    produtos = Service.produto_listar()
    if len(produtos) == 0:
      st.write("Nenhum produto cadastrado")
      return
    op = st.selectbox("Selecione o produto", produtos, key="car_ins_prod")
    qtd = st.number_input("Quantidade", min_value=1, step=1, key="car_ins_qtd")
    if st.button("Adicionar ao Carrinho", key="car_ins_btn"):
      try:
        Service.inserir_no_carrinho(st.session_state["usuario_id"], op.get_id(), int(qtd))
        st.success("Produto adicionado ao carrinho!")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))
