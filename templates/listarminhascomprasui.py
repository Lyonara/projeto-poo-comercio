import pandas as pd
from service import Service
import streamlit as st

class ListarMinhasComprasUI:

  @staticmethod
  def main():
    st.header("Minhas Compras")
    compras = Service.listar_minhas_compras(st.session_state["usuario_id"])
    if len(compras) == 0:
      st.write("Nenhuma compra realizada até o momento.")
    else:
      df = pd.DataFrame([c.to_json() for c in compras])
      st.dataframe(df, width="stretch")