import pandas as pd
from service import Service
import streamlit as st

class ListarAsVendasUI:

  @staticmethod
  def main():
    st.header("Vendas Realizadas")
    vendas = Service.listar_vendas()
    if len(vendas) == 0:
      st.write("Nenhuma venda realizada até o momento.")
    else:
      df = pd.DataFrame([v.to_json() for v in vendas])
      st.dataframe(df, width="stretch")