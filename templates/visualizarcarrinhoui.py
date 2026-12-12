import pandas as pd
from service import Service
import streamlit as st


class VisualizarCarrinhoUI:

  @staticmethod
  def main():
    st.header("Visualizar Carrinho")
    carrinho, itens = Service.visualizar_carrinho(st.session_state["usuario_id"])
    if carrinho is None or len(itens) == 0:
      st.write("Seu carrinho está vazio.")
    else:
      df = pd.DataFrame([i.to_json() for i in itens])
      st.dataframe(df, width="stretch")
      st.subheader(f"Total do Carrinho: R$ {carrinho.get_total():.2f}")