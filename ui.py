from service import Service

class UI:

    @staticmethod
    def main():
        op = 0
        while op != 99:
            op = UI.menu()
            if op == 1:
                UI.cliente_inserir()
            elif op == 2:
                UI.cliente_listar()
            elif op == 3:
                UI.cliente_atualizar()
            elif op == 4:
                UI.cliente_excluir()
            elif op == 5:
                UI.categoria_inserir()
            elif op == 6:
                UI.categoria_listar()
            elif op == 7:
                UI.categoria_atualizar()
            elif op == 8:
                UI.categoria_excluir()
            elif op == 9:
                UI.produto_inserir()
            elif op == 10:
                UI.produto_listar()
            elif op == 11:
                UI.produto_atualizar()
            elif op == 12:
                UI.produto_excluir()
            elif op == 13:
                UI.produto_reajustar()

    @staticmethod
    def menu():
        print("\n--- SISTEMA DE COMÉRCIO ELETRÔNICO (ADMIN) ---")
        print("1-Cliente Inserir, 2-Cliente Listar, 3-Cliente Atualizar, 4-Cliente Excluir")
        print("5-Categoria Inserir, 6-Categoria Listar, 7-Categoria Atualizar, 8-Categoria Excluir")
        print("9-Produto Inserir, 10-Produto Listar, 11-Produto Atualizar, 12-Produto Excluir")
        print("13-Produto Reajustar Preço, 99-Fim")
        return int(input("Informe uma opção: "))

    # --- Cliente ---
    @staticmethod
    def cliente_inserir():
        nome = input("Informe o nome: ")
        email = input("Informe o e-mail: ")
        fone = input("Informe o telefone: ")
        Service.cliente_inserir(nome, email, fone)

    @staticmethod
    def cliente_listar():
        for obj in Service.cliente_listar():
            print(obj)

    @staticmethod
    def cliente_atualizar():
        UI.cliente_listar()
        id = int(input("Informe o id do cliente a ser atualizado: "))
        nome = input("Informe o novo nome: ")
        email = input("Informe o novo e-mail: ")
        fone = input("Informe o novo telefone: ")
        Service.cliente_atualizar(id, nome, email, fone)

    @staticmethod
    def cliente_excluir():
        UI.cliente_listar()
        id = int(input("Informe o id do cliente a ser excluído: "))
        Service.cliente_excluir(id)

    # --- Categoria ---
    @staticmethod
    def categoria_inserir():
        descricao = input("Informe a descrição da categoria: ")
        Service.categoria_inserir(descricao)

    @staticmethod
    def categoria_listar():
        for obj in Service.categoria_listar():
            print(obj)

    @staticmethod
    def categoria_atualizar():
        UI.categoria_listar()
        id = int(input("Informe o id da categoria a ser atualizada: "))
        descricao = input("Informe a nova descrição: ")
        Service.categoria_atualizar(id, descricao)

    @staticmethod
    def categoria_excluir():
        UI.categoria_listar()
        id = int(input("Informe o id da categoria a ser excluída: "))
        Service.categoria_excluir(id)

    # --- Produto ---
    @staticmethod
    def produto_inserir():
        descricao = input("Informe a descrição do produto: ")
        preco = float(input("Informe o preço: "))
        estoque = int(input("Informe o estoque: "))
        UI.categoria_listar()
        id_categoria = int(input("Informe o id da categoria: "))
        Service.produto_inserir(descricao, preco, estoque, id_categoria)

    @staticmethod
    def produto_listar():
        for obj in Service.produto_listar():
            print(obj)

    @staticmethod
    def produto_atualizar():
        UI.produto_listar()
        id = int(input("Informe o id do produto a ser atualizado: "))
        descricao = input("Informe a nova descrição: ")
        preco = float(input("Informe o novo preço: "))
        estoque = int(input("Informe o novo estoque: "))
        UI.categoria_listar()
        id_categoria = int(input("Informe o novo id da categoria: "))
        Service.produto_atualizar(id, descricao, preco, estoque, id_categoria)

    @staticmethod
    def produto_excluir():
        UI.produto_listar()
        id = int(input("Informe o id do produto a ser excluído: "))
        Service.produto_excluir(id)

    @staticmethod
    def produto_reajustar():
        percentual = float(input("Informe o percentual de reajuste (ex: 10 ou -15): "))
        Service.produto_reajustar(percentual)


UI.main()