agenda = []
def novo():
    global agenda
    nome = p_nome()
    celular = input("Celular...:")
    email = input("Email...:")
    agenda.append([nome,celular,email])
    print("\n--------------------------------"
          "\nRegistro Gravado Com Sucesso!!!\n"
          "------------------------------------")
def p_nome():
    return(input("Nome...:"))
def listar_dados(nome,celular,email):
    print("Nome: %s\nCelular: %s\n Email: %s" %(nome,celular,email))
    print("-----------------------------------")
def listar():
    print("\nCONTATOS DA AGENDA ###############\n")
    for e in agenda:
        listar_dados(e[0],e[1],e[2])
    print("\nFIM DA AGENDA ####################\n")
def pesquisa(nome):
    name = nome.lower()
    for d, e in enumerate(agenda):
        if e[0].lower() == name:
            return d
        return None
def pesquisar():
    p = pesquisa(p_nome())
    if p != None:
        print("Reginstro encontrado!")
        nome = agenda[p][0]
        celular = agenda[p][1]
        email = agenda[p][2]
        listar_dados(nome,celular,email)
    else:
        print("\nNome não Encontrado!!!")
def apagar():
    global agenda        
    nome = p_nome()
    p = pesquisa(nome)
    if p != None:
        print("\n-------------------------------"
              "\n Registro APAGADO com Sucesso!!!\n" \
              "---------------------------------")
    else:
        print("Nome não encontrado.")
def editar():
    p = pesquisa(p_nome())
    if p != None:
        nome = agenda[p][0]
        print("Nome.........:", nome)
        celular = input("Celular......:")
        email = input("Email........:")
        agenda [p] = [nome,celular,email]
        print("\n------------------------------"
              "\nRegistro Editado com Sucesso!!!\n"
              "---------------------------------")
    else:
        print("Nome não encontrado.")
def validar (pergunta,inicio,fim):
    while True:
        try:
            valor = int(input(pergunta))
            if inicio <= valor <= fim:
                return (valor)
            else:
                return(0)
        except ValueError:
            print("Valor invalido, favor digitar entre %d e %d" % (inicio,fim))     
def menu():
    print("""
    1 - Adicionar novo contato
    2 - Editar um contato
    3 - Pesquisar contato
    4 - Lista de contatos
    5 - Apagar um contato
    6 - Sair                              
""")
    return validar("Escolha uma opção:",1,6)
while True:
    opcao = menu()
    if opcao == 0:
        print("Opcao Inválida!")
    elif opcao == 6:
        break
    elif opcao == 1:
        novo()
    elif opcao == 2:
        editar()
    elif opcao == 3:
        pesquisar()
    elif opcao == 4:
        listar()
    elif opcao ==5:
        apagar()

           





