import time
import pandas as pd
from service import Service
import streamlit as st


class ManterClienteUI:

  @staticmethod
  def main():
    st.header("Cadastro de Clientes")
    tab1, tab2, tab3, tab4 = st.tabs(
        ["Listar", "Inserir", "Atualizar", "Excluir"]
    )
    with tab1:
      ManterClienteUI.listar()
    with tab2:
      ManterClienteUI.inserir()
    with tab3:
      ManterClienteUI.atualizar()
    with tab4:
      ManterClienteUI.excluir()

  @staticmethod
  def listar():
    clientes = Service.cliente_listar()
    if len(clientes) == 0:
      st.write("Nenhum cliente cadastrado")
    else:
      df = pd.DataFrame([obj.to_json() for obj in clientes])
      st.dataframe(df, width="stretch")

  @staticmethod
  def inserir():
    nome = st.text_input("Informe o nome", key="cli_ins_nome")
    email = st.text_input("Informe o e-mail", key="cli_ins_email")
    fone = st.text_input("Informe o fone", key="cli_ins_fone")
    senha = st.text_input(
        "Informe a senha", type="password", key="cli_ins_senha")
    if st.button("Inserir", key="cli_btn_ins"):
      try:
        Service.cliente_inserir(nome, email, fone, senha)
        st.success("Cliente inserido com sucesso")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))

  @staticmethod
  def atualizar():
    clientes = Service.cliente_listar()
    if len(clientes) == 0:
      st.write("Nenhum cliente cadastrado")
    else:
      op = st.selectbox("Atualização de Clientes", clientes, key="cli_sel_atu")
      nome = st.text_input("Novo nome", op.get_nome(), key="cli_atu_nome")
      email = st.text_input("Novo e-mail", op.get_email(), key="cli_atu_email")
      fone = st.text_input("Novo fone", op.get_fone(), key="cli_atu_fone")
      senha = st.text_input("Nova senha",value=op.get_senha(),type="password",key="cli_atu_senha",)
      
      if st.button("Atualizar", key="cli_btn_atu"):
        try:
          Service.cliente_atualizar(op.get_id(), nome, email, fone, senha)
          st.success("Cliente atualizado com sucesso")
          time.sleep(2)
          st.rerun()
        except ValueError as e:
          st.error(str(e))

  @staticmethod
  def excluir():
        with tab4:
      clientes = Service.cliente_listar()
      if len(clientes) == 0:
        st.write("Nenhum cliente cadastrado")
      else:
        op = st.selectbox("Exclusão de Clientes", clientes, key="cli_sel_exc")
        if st.button("Excluir", key="cli_btn_exc"):
          try:
            Service.cliente_excluir(op.get_id())
            st.success("Cliente excluído com sucesso")
            time.sleep(2)
            st.rerun()
          except ValueError as e:
            st.error(str(e))