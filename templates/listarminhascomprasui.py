import os
from service import Service
import streamlit as st

class ListarMinhasComprasUI:

  @staticmethod
  def main():
    st.header("Minhas Compras")
    compras = Service.listar_minhas_compras(st.session_state["usuario_id"])
    if len(compras) == 0:
      st.write("Nenhuma compra realizada até o momento.")
      return

    for venda in compras:
      st.subheader(f"Pedido #{venda.get_id()} — {venda.get_situacao()}")
      st.write(f"**Data:** {venda.get_data()} | **Total:** R$ {venda.get_total():.2f}")
      itens = Service.listar_itens_venda(venda.get_id())
      for item in itens:
        prod = Service.produto_listar_id(item.get_id_produto())
        col1, col2 = st.columns([1, 3])
        with col1:
          if prod and prod.get_imagem() and os.path.exists(prod.get_imagem()):
            st.image(prod.get_imagem(), width=90)
          else:
            st.write("Sem imagem")
        with col2:
          nome_prod = prod.get_descricao() if prod else f"Produto #{item.get_id_produto()}"
          st.write(
              f"- {nome_prod} | Qtd: {item.get_qtd()} | Preço: R$ {item.get_preco():.2f}"
          )
      st.divider()
