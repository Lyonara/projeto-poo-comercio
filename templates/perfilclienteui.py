import time
from service import Service
import streamlit as st

class PerfilClienteUI:

  @staticmethod
  def main():
    st.header("Visualizar Perfil")
    perfil = st.session_state.get("usuario_perfil", "cliente")
    uid = st.session_state["usuario_id"]

    if perfil == "entregador":
      ent = Service.entregador_listar_id(uid)
      if ent is None:
        st.write("Entregador não encontrado.")
        return
      nome = st.text_input("Nome", ent.get_nome(), key="perf_ent_nome")
      email = st.text_input("E-mail", ent.get_email(), key="perf_ent_email")
      fone = st.text_input("Fone", ent.get_fone(), key="perf_ent_fone")
      veiculo = st.text_input("Veículo", ent.get_veiculo(), key="perf_ent_veic")
      senha = st.text_input("Senha", ent.get_senha(), type="password", key="perf_ent_senha")
      
      if st.button("Atualizar Dados", key="perf_ent_btn"):
        try:
          Service.entregador_atualizar(uid, nome, email, fone, senha, veiculo)
          st.session_state["usuario_nome"] = nome
          st.success("Dados atualizados com sucesso!")
          time.sleep(2)
          st.rerun()
        except ValueError as e:
          st.error(str(e))
    else:
      cli = Service.cliente_listar_id(uid)
      if cli is None:
        st.write("Cliente não encontrado.")
        return
      nome = st.text_input("Nome", cli.get_nome(), key="perf_cli_nome")
      email = st.text_input("E-mail", cli.get_email(), key="perf_cli_email")
      fone = st.text_input("Fone", cli.get_fone(), key="perf_cli_fone")
      senha = st.text_input("Senha", cli.get_senha(), type="password", key="perf_cli_senha")
      
      if st.button("Atualizar Dados", key="perf_cli_btn"):
        try:
          Service.cliente_atualizar(uid, nome, email, fone, senha)
          st.session_state["usuario_nome"] = nome
          st.success("Dados atualizados com sucesso!")
          time.sleep(2)
          st.rerun()
        except ValueError as e:
          st.error(str(e))
