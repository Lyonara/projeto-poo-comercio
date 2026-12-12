import pandas as pd
from service import Service
import streamlit as st


class ListarProdutosUI:

  @staticmethod
  def main():
    st.header("Produtos Disponíveis")
    produtos = Service.produto_listar()
    if len(produtos) == 0:
      st.write("Nenhum produto cadastrado")
    else:
      df = pd.DataFrame([p.to_json() for p in produtos])
      st.dataframe(df, width="stretch")