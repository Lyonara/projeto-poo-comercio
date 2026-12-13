import os
from service import Service
import streamlit as st

class VisualizarCarrinhoUI:

  @staticmethod
  def main():
    st.header("Visualizar Carrinho")
    carrinho, itens = Service.visualizar_carrinho(
        st.session_state["usuario_id"]
    )
    if carrinho is None or len(itens) == 0:
      st.write("Seu carrinho está vazio.")
      return

    for item in itens:
      prod = Service.produto_listar_id(item.get_id_produto())
      col1, col2 = st.columns([1, 3])
      with col1:
        if prod and prod.get_imagem() and os.path.exists(prod.get_imagem()):
          st.image(prod.get_imagem(), width=110)
        else:
          st.write("Sem imagem")
      with col2:
        nome_prod = prod.get_descricao() if prod else f"Produto #{item.get_id_produto()}"
        subtotal = item.get_qtd() * item.get_preco()
        st.write(f"**Produto:** {nome_prod}")
        st.write(f"**Quantidade:** {item.get_qtd()} | **Unitário:** R$ {item.get_preco():.2f}")
        st.write(f"**Subtotal:** R$ {subtotal:.2f}")
      st.divider()

    st.subheader(f"Total do Carrinho: R$ {carrinho.get_total():.2f}")
