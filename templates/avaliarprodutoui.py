import time
from service import Service
import streamlit as st

class AvaliarProdutoUI:

  @staticmethod
  def main():
    st.header("Avaliar Produto")
    produtos = Service.produto_listar()
    if len(produtos) == 0:
      st.write("Nenhum produto disponível para avaliação.")
      return

    prod = st.selectbox("Selecione o produto", produtos, key="aval_prod")
    nota = st.slider("Nota (1 a 5)", min_value=1, max_value=5, value=5, key="aval_nota")
    comentario = st.text_input("Comentário", key="aval_com")

    if st.button("Enviar Avaliação", key="aval_btn"):
      try:
        Service.avaliar_produto(st.session_state["usuario_id"], prod.get_id(), nota, comentario)
        st.success("Avaliação registrada com sucesso!")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))
