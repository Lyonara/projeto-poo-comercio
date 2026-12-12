import time
import pandas as pd
from service import Service
import streamlit as st

class ComprarCarrinhoUI:

  @staticmethod
  def main():
    st.header("Comprar Carrinho")
    carrinho, itens = Service.visualizar_carrinho(st.session_state["usuario_id"])
    if carrinho is None or len(itens) == 0:
      st.write("Seu carrinho está vazio.")
      return
    df = pd.DataFrame([i.to_json() for i in itens])
    st.dataframe(df, width="stretch")
    st.subheader(f"Total da Compra: R$ {carrinho.get_total():.2f}")
    if st.button("Confirmar Compra", key="comp_btn"):
      try:
        Service.comprar_carrinho(st.session_state["usuario_id"])
        st.success("Compra realizada com sucesso!")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))
