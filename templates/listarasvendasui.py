import pandas as pd
from service import Service
import streamlit as st

class ListarAsVendasUI:

  @staticmethod
  def main():
    st.header("Listar as Vendas")
    vendas = Service.listar_vendas()
    if len(vendas) == 0:
      st.write("Nenhuma venda realizada até o momento.")
      return

    dados = []
    for v in vendas:
      ent = Service.entregador_listar_id(v.get_id_entregador())
      dados.append({
          "ID Pedido": v.get_id(),
          "Data": str(v.get_data()),
          "ID Cliente": v.get_id_cliente(),
          "Entregador": ent.get_nome() if ent else "Não atribuído",
          "Situação": v.get_situacao(),
          "Total (R$)": round(v.get_total(), 2),
      })
    df = pd.DataFrame(dados)
    st.dataframe(df, width="stretch")
