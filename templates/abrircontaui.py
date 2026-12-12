import time
from service import Service
import streamlit as st


class AbrirContaUI:

  @staticmethod
  def main():
    st.header("Abrir Conta")
    nome = st.text_input("Informe o nome", key="abrir_nome")
    email = st.text_input("Informe o e-mail", key="abrir_email")
    fone = st.text_input("Informe o fone", key="abrir_fone")
    senha = st.text_input("Informe a senha", type="password", key="abrir_senha")
    
    if st.button("Criar Conta", key="abrir_btn"):
      try:
        Service.cliente_inserir(nome, email, fone, senha)
        st.success("Conta criada com sucesso! Agora você já pode entrar.")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))