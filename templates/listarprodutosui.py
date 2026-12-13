import os
from service import Service
import streamlit as st

class ListarProdutosUI:

  @staticmethod
  def main():
    st.header("Produtos Disponíveis")
    produtos = Service.produto_listar()
    if len(produtos) == 0:
      st.write("Nenhum produto cadastrado")
      return

    for p in produtos:
      col1, col2 = st.columns([1, 3])
      with col1:
        if p.get_imagem() and os.path.exists(p.get_imagem()):
          st.image(p.get_imagem(), width=140)
        else:
          st.write("Sem imagem")
      with col2:
        st.subheader(p.get_descricao())
        st.write(f"**Preço:** R$ {p.get_preco():.2f}")
        st.write(f"**Estoque:** {p.get_estoque()}")
        avals = Service.listar_avaliacoes_produto(p.get_id())
        if len(avals) > 0:
          media = sum(a.get_nota() for a in avals) / len(avals)
          st.write(f"**Avaliação:** {media:.1f}/5 ({len(avals)} avaliação(ões))")
      st.divider()
