import time
import pandas as pd
from service import Service
import streamlit as st

class ManterEntregadorUI:

  @staticmethod
  def main():
    st.header("Cadastro de Entregadores")
    tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
    
    with tab1:
      ManterEntregadorUI.listar()
    with tab2:
      ManterEntregadorUI.inserir()
    with tab3:
      ManterEntregadorUI.atualizar()
    with tab4:
      ManterEntregadorUI.excluir()

  @staticmethod
  def listar():
    entregadores = Service.entregador_listar()
    if len(entregadores) == 0:
      st.write("Nenhum entregador cadastrado")
    else:
      df = pd.DataFrame([obj.to_json() for obj in entregadores])
      st.dataframe(df, width="stretch")

  @staticmethod
  def inserir():
    nome = st.text_input("Informe o nome", key="ent_ins_nome")
    email = st.text_input("Informe o e-mail", key="ent_ins_email")
    fone = st.text_input("Informe o fone", key="ent_ins_fone")
    veiculo = st.text_input("Informe o veículo", key="ent_ins_veic")
    senha = st.text_input("Informe a senha", type="password", key="ent_ins_senha")
    if st.button("Inserir", key="ent_btn_ins"):
      try:
        Service.entregador_inserir(nome, email, fone, senha, veiculo)
        st.success("Entregador inserido com sucesso")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))

  @staticmethod
  def atualizar():
    entregadores = Service.entregador_listar()
    if len(entregadores) == 0:
      st.write("Nenhum entregador cadastrado")
    else:
      op = st.selectbox("Atualização de Entregadores", entregadores, key="ent_sel_atu")
      
      nome = st.text_input("Novo nome", op.get_nome(), key="ent_atu_nome")
      email = st.text_input("Novo e-mail", op.get_email(), key="ent_atu_email")
      fone = st.text_input("Novo fone", op.get_fone(), key="ent_atu_fone")
      veiculo = st.text_input("Novo veículo", op.get_veiculo(), key="ent_atu_veic")
      
      senha = st.text_input(
          "Nova senha",
          value=op.get_senha(),
          type="password",
          key="ent_atu_senha",
      )
      if st.button("Atualizar", key="ent_btn_atu"):
        try:
          Service.entregador_atualizar(op.get_id(), nome, email, fone, senha, veiculo)
          st.success("Entregador atualizado com sucesso")
          time.sleep(2)
          st.rerun()
        except ValueError as e:
          st.error(str(e))

  @staticmethod
  def excluir():
    entregadores = Service.entregador_listar()
    if len(entregadores) == 0:
      st.write("Nenhum entregador cadastrado")
    else:
      op = st.selectbox("Exclusão de Entregadores", entregadores, key="ent_sel_exc")
      
      if st.button("Excluir", key="ent_btn_exc"):
        try:
          Service.entregador_excluir(op.get_id())
          st.success("Entregador excluído com sucesso")
          time.sleep(2)
          st.rerun()
        except ValueError as e:
          st.error(str(e))
