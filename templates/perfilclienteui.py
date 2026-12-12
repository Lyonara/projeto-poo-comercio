import time
from service import Service
import streamlit as st


class PerfilClienteUI:

  @staticmethod
  def main():
    st.header("Meus Dados")
    cliente = Service.cliente_listar_id(st.session_state["usuario_id"])
    if cliente is None:
      st.write("Cliente não encontrado.")
      return
    nome = st.text_input("Nome", cliente.get_nome(), key="perf_nome")
    email = st.text_input("E-mail", cliente.get_email(), key="perf_email")
    fone = st.text_input("Fone", cliente.get_fone(), key="perf_fone")
    senha = st.text_input("Senha", cliente.get_senha(), type="password", key="perf_senha")
    if st.button("Atualizar Dados", key="perf_btn"):
      try:
        Service.cliente_atualizar(cliente.get_id(), nome, email, fone, senha)
        st.session_state["usuario_nome"] = nome
        st.success("Dados atualizados com sucesso!")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))
