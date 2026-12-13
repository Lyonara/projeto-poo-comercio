import os
import time
import pandas as pd
from service import Service
import streamlit as st

class ManterProdutoUI:

  @staticmethod
  def _salvar_imagem(arquivo_upload):
    if arquivo_upload is None:
      return ""
    os.makedirs("imagens", exist_ok=True)
    caminho = os.path.join("imagens", arquivo_upload.name)
    with open(caminho, "wb") as f:
      f.write(arquivo_upload.getbuffer())
    return caminho

  @staticmethod
  def main():
    st.header("Cadastro de Produtos")
    tab1, tab2, tab3, tab4 = st.tabs(
        ["Listar", "Inserir", "Atualizar", "Excluir"]
    )
    with tab1:
      ManterProdutoUI.listar()
    with tab2:
      ManterProdutoUI.inserir()
    with tab3:
      ManterProdutoUI.atualizar()
    with tab4:
      ManterProdutoUI.excluir()

  @staticmethod
  def listar():
    produtos = Service.produto_listar()
    if len(produtos) == 0:
      st.write("Nenhum produto cadastrado")
    else:
      df = pd.DataFrame([obj.to_json() for obj in produtos])
      st.dataframe(df, width="stretch")
      for p in produtos:
        if p.get_imagem() and os.path.exists(p.get_imagem()):
          st.image(p.get_imagem(), width=120, caption=p.get_descricao())

  @staticmethod
  def inserir():
    descricao = st.text_input("Informe a descrição", key="prod_ins_desc")
    preco = st.number_input(
        "Informe o preço",
        min_value=0.0,
        step=0.5,
        format="%.2f",
        key="prod_ins_preco",
    )
    estoque = st.number_input(
        "Informe o estoque", min_value=0, step=1, key="prod_ins_est"
    )
    categorias = Service.categoria_listar()
    op_cat = st.selectbox(
        "Categoria",
        categorias if len(categorias) > 0 else [0],
        key="prod_ins_cat",
    )
    id_categoria = op_cat.get_id() if hasattr(op_cat, "get_id") else 0
    foto = st.file_uploader(
        "Imagem do produto",
        type=["png", "jpg", "jpeg"],
        key="prod_ins_img",
    )

    if st.button("Inserir", key="prod_btn_ins"):
      try:
        caminho_img = ManterProdutoUI._salvar_imagem(foto)
        Service.produto_inserir(
            descricao, preco, estoque, int(id_categoria), caminho_img
        )
        st.success("Produto inserido com sucesso")
        time.sleep(2)
        st.rerun()
      except ValueError as e:
        st.error(str(e))

  @staticmethod
  def atualizar():
    produtos = Service.produto_listar()
    if len(produtos) == 0:
      st.write("Nenhum produto cadastrado")
    else:
      op = st.selectbox(
          "Atualização de Produtos", produtos, key="prod_sel_atu"
      )
      descricao = st.text_input(
          "Nova descrição", op.get_descricao(), key="prod_atu_desc"
      )
      preco = st.number_input(
          "Novo preço",
          min_value=0.0,
          step=0.5,
          value=float(op.get_preco()),
          format="%.2f",
          key="prod_atu_preco",
      )
      estoque = st.number_input(
          "Novo estoque",
          min_value=0,
          step=1,
          value=int(op.get_estoque()),
          key="prod_atu_est",
      )
      categorias = Service.categoria_listar()
      cat_atual = Service.categoria_listar_id(op.get_id_categoria())
      idx_cat = 0
      if cat_atual is not None and cat_atual in categorias:
        idx_cat = categorias.index(cat_atual)
      op_cat = st.selectbox(
          "Nova categoria",
          categorias if len(categorias) > 0 else [0],
          index=idx_cat if len(categorias) > 0 else 0,
          key="prod_atu_cat",
      )
      id_categoria = op_cat.get_id() if hasattr(op_cat, "get_id") else 0
      foto = st.file_uploader(
          "Nova imagem do produto (opcional)",
          type=["png", "jpg", "jpeg"],
          key="prod_atu_img",
      )

      if st.button("Atualizar", key="prod_btn_atu"):
        try:
          caminho_img = (
              ManterProdutoUI._salvar_imagem(foto)
              if foto is not None
              else op.get_imagem()
          )
          Service.produto_atualizar(
              op.get_id(),
              descricao,
              preco,
              int(estoque),
              int(id_categoria),
              caminho_img,
          )
          st.success("Produto atualizado com sucesso")
          time.sleep(2)
          st.rerun()
        except ValueError as e:
          st.error(str(e))

  @staticmethod
  def excluir():
    produtos = Service.produto_listar()
    if len(produtos) == 0:
      st.write("Nenhum produto cadastrado")
    else:
      op = st.selectbox("Exclusão de Produtos", produtos, key="prod_sel_exc")
      if st.button("Excluir", key="prod_btn_exc"):
        try:
          Service.produto_excluir(op.get_id())
          st.success("Produto excluído com sucesso")
          time.sleep(2)
          st.rerun()
        except ValueError as e:
          st.error(str(e))
