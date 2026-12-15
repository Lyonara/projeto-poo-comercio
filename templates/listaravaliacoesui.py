import pandas as pd
from models.avaliacaodao import AvaliacaoDAO
from service import Service
import streamlit as st


class ListarAvaliacoesUI:

  @staticmethod
  def main():
    st.header("Avaliações de Produtos")
    avaliacoes = AvaliacaoDAO().listar()
    if len(avaliacoes) == 0:
      st.write("Nenhuma avaliação registrada até o momento.")
      return

    dados = []
    for a in avaliacoes:
      prod = Service.produto_listar_id(a.get_id_produto())
      cli = Service.cliente_listar_id(a.get_id_cliente())
      dados.append({
          "ID": a.get_id(),
          "Produto": prod.get_descricao()
          if prod
          else f"Produto #{a.get_id_produto()}",
          "Cliente": cli.get_nome()
          if cli
          else f"Cliente #{a.get_id_cliente()}",
          "Nota": f"{a.get_nota()}/5",
          "Comentário": a.get_comentario(),
      })

    df = pd.DataFrame(dados)
    st.dataframe(df, width="stretch")