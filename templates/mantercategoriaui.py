import time
import pandas as pd
from service import Service
import streamlit as st


class ManterCategoriaUI:

  @staticmethod
  def main():
    st.header("Cadastro de Categorias")
    tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
    with tab1:
      ManterCategoriaUI.listar()
    with tab2:
      ManterCategoriaUI.inserir()
    with tab3:
      ManterCategoriaUI.atualizar()
    with tab4:
      ManterCategoriaUI.excluir()

  @staticmethod
  def listar():
    categorias = Service.categoria_listar()
    if len(categorias) == 0:
      st.write("Nenhuma categoria cadastrada")
    else:
      df = pd.DataFrame([obj.to_json() for obj in categorias])
      st.dataframe(df, width="stretch")

  @staticmethod
  def inserir():
    descricao = st.text_input("Informe a descrição", key="cat_ins_desc")
    if st.button("Inserir", key="cat_btn_ins"):
      try:
        Service.categoria_inserir(descricao)
        st.success("Categoria inserida com sucesso")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))

  @staticmethod
  def atualizar():
    categorias = Service.categoria_listar()
    if len(categorias) == 0:
      st.write("Nenhuma categoria cadastrada")
    else:
      op = st.selectbox("Atualização de Categorias", categorias, key="cat_sel_atu")
      descricao = st.text_input("Nova descrição", op.get_descricao(), key="cat_atu_desc")
      if st.button("Atualizar", key="cat_btn_atu"):
        try:
          Service.categoria_atualizar(op.get_id(), descricao)
          st.success("Categoria atualizada com sucesso")
          time.sleep(2)
          st.rerun()
        except ValueError as e:
          st.error(str(e))

  @staticmethod
  def excluir():
        with tab4:
      categorias = Service.categoria_listar()
      if len(categorias) == 0:
        st.write("Nenhuma categoria cadastrada")
      else:
        op = st.selectbox(
            "Exclusão de Categorias", categorias, key="cat_sel_exc"
        )
        if st.button("Excluir", key="cat_btn_exc"):
          try:
            Service.categoria_excluir(op.get_id())
            st.success("Categoria excluída com sucesso")
            time.sleep(2)
            st.rerun()
          except ValueError as e:
            st.error(str(e))

