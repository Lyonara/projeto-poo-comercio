import time
from service import Service
import streamlit as st

class DistribuirEntregaUI:

  @staticmethod
  def main():
    st.header("Distribuir Entrega")
    vendas = Service.listar_vendas()
    entregadores = Service.entregador_listar()

    if len(vendas) == 0:
      st.write("Nenhum pedido realizado até o momento.")
      return
    if len(entregadores) == 0:
      st.write("Cadastre um entregador antes de distribuir entregas.")
      return

    venda_sel = st.selectbox("Selecione o pedido", vendas, key="dist_venda")
    ent_sel = st.selectbox("Selecione o entregador", entregadores, key="dist_ent")

    if st.button("Atribuir Entrega", key="dist_btn"):
      try:
        Service.distribuir_entrega(venda_sel.get_id(), ent_sel.get_id())
        st.success("Entrega atribuída e situação atualizada para 'Pedido enviado'!")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))
