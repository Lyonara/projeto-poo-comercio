import time
from service import Service
import streamlit as st

class ConfirmarEntregaUI:

  @staticmethod
  def main():
    st.header("Confirmar Entrega")
    pendentes = [ e
        for e in Service.listar_minhas_entregas(st.session_state["usuario_id"])
        if e.get_situacao() != "Pedido entregue"]
    
    if len(pendentes) == 0:
      st.write("Nenhuma entrega pendente de confirmação.")
      return

    op = st.selectbox("Selecione o pedido entregue", pendentes, key="conf_sel")
    if st.button("Confirmar Entrega", key="conf_btn"):
      try:
        Service.confirmar_entrega(op.get_id(), st.session_state["usuario_id"])
        st.success("Entrega confirmada com sucesso!")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))
