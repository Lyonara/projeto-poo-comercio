import pandas as pd
from service import Service
import streamlit as st

class VisualizarMinhasEntregasUI:

  @staticmethod
  def main():
    st.header("Visualizar Minhas Entregas")
    entregas = Service.listar_minhas_entregas(st.session_state["usuario_id"])
    if len(entregas) == 0:
      st.write("Nenhuma entrega atribuída a você no momento.")
    else:
      df = pd.DataFrame([e.to_json() for e in entregas])
      st.dataframe(df, width="stretch")