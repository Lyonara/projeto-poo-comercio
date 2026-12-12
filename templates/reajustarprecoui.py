import time
from service import Service
import streamlit as st


class ReajustarPrecoUI:

  @staticmethod
  def main():
    st.header("Reajustar Preço de Produtos")
    st.write("Informe um percentual positivo para reajuste ou negativo para promoção.")
    percentual = st.number_input("Percentual (%)", value=0.0, step=1.0, format="%.2f", key="reaj_perc")
    if st.button("Reajustar", key="reaj_btn"):
      try:
        Service.produto_reajustar(percentual)
        st.success("Preços reajustados com sucesso")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))
