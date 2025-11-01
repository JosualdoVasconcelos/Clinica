# LISTA DE EXERCICIOS - 05
# QUESTÃO - 1.                            ------>   SISTEMA DE CLÍNICA MPÉDICA  <-------------------

# CRIANDO UM OBJETO DO TIPO " PACIENTE " COM - NOME, DATA NASCIMENTO, SEXO, ALERGIA, TIPO SANGUÍNEO
# a). Instanciar (Criar) um objeto paciente com o seu nome, data de nascimento, 
# sexo, alergia (caso você tenha) e tipo sanguíneo.  

class Paciente:


    def __init__(self, codigo, nome, dataNascimento, sexo, planoSaude, alergia, tipoSanguineo):
        self.codigo = codigo
        self.nome = nome
        self.dataNascimento = dataNascimento
        self.sexo = sexo
        self.planoSaude = planoSaude
        self.alergia = alergia
        self.tipoSanguineo = tipoSanguineo

    def informacao_paciente(self):
        return(f"\033[1mCódigo do Paciente:\033[0m {self.codigo} \033[1m\nNome do Paciente:\033[0m {self.nome} \033[1m\nData de Nascimento:\033[0m {self.dataNascimento}"
               f" \033[1m\nSexo:\033[0m] {self.sexo} \033[1m\nPlano de Saúde:\033[0m {self.planoSaude} \033[1m\nAlergia:\033[0m {self.alergia} \033[1m\nTipo Sanguineo:\033[0m {self.tipoSanguineo}" )
    
paciente1 = Paciente(
    codigo         = "001",
    nome           = "JUAN CARLOS",
    dataNascimento = "22/03/1998",
    sexo           = "Masculino",
    planoSaude     = "Unimed",
    alergia        = "Não alergico",
    tipoSanguineo  = "B-"
)

paciente2 = Paciente(
    codigo         = "002",
    nome           = "MAURICEIA VASCONCELOS",
    dataNascimento = "20/08/1961",
    sexo           = "Feminino",
    planoSaude     = "HapVida",
    alergia        = "A pilicilina",
    tipoSanguineo  = "A+"
)


print(


)
print("\033[1m                          ------------------------>     M E U     P R I M E I RO    P R O G R A M A     <------------------")

# print(paciente1.informacao_paciente())
# print(paciente2.informacao_paciente())




#     def falar(self):
#         print(f"Código do Paciente: {self.codigo}")
#         print(f"Nome Paciente: {self.nome}")
#         print(f"Data do Nacimento: {self.dataNascimento}")
#         print(f"Sexo: {self.sexo}")
#         print(f"Plano de Saúde: {self.planoSaude}")
#         print(f"Alergia: {self.alergia}")
#         ptin(f"Tipo Sanguineo: {self.tipoSanguineo}")

# Paciente1 = Paciente("001", "JOSUALDO DINIZ", "24/01/1960", "Masculino", "Unimed", "Nenhuma")

# paciente1= Paciente ("001", "Josualdo Diniz de Vasconcelos", "24/01/1960", "Masculino", "HapVida", "Não tem", "B+")
# paciente2= Paciente ("002", "Juan Carlos", "22/03/1998", "Masculino", "Admed", "Pilicilina", "B-")

# ACESSANDO ATRIBUTOSS
# b). Imprimir cada um dos dados do objeto (acessando os atributos). 

# print(f'Código do paciente :{paciente1.codigo}')
# print(f'Nome do Paciente: {paciente1.nome}')
# print(f'Data de Nascimwento: {paciente1.dataNascimento}')
# print(f'Sexo: {paciente1.sexo}')
# print(f'Plano de Saúde: {paciente1.planoSaude}')
# print(f'Tem alergia? : {paciente1.alergia}')
# print(f'Típo saguineo: {paciente1.tipoSanguineo}\n')

# print(f'Código do paciente :{paciente2.codigo}')
# print(f'Nome do Paciente: {paciente2.nome}')
# print(f'Data de Nascimwento: {paciente2.dataNascimento}')
# print(f'Sexo: {paciente2.sexo}')
# print(f'Plano de Saúde: {paciente2.planoSaude}')
# print(f'Tem alergia? : {paciente2.alergia}')
# print(f'Típo saguineo: {paciente2.tipoSanguineo}')


class Medico:

    def __init__(self, codigo, nome, sexo, especialidade ):
        self.codigo = codigo
        self.nome = nome
        self.sexo = sexo
        self.especialidade = especialidade
       
    def informacao_medico(self):
        return(f"\n\033[1mCódigo:\033[0m {self.codigo} \033[1m\nNome: \033[0m {self.nome},  \033[1m\nSexo:\033[0m {self.sexo}, \033[1m\nEspecialidade:\033[0m {self.especialidade}")
#                 ----> USANDO O NEGRITO  abre com \033[1m  fecha com  \033[0m

medico1 = Medico(
    codigo =  "001",
    nome = "JOSUALDO VASCONCELOS",
    sexo = "Masculino",
    especialidade = "Clinico Geral"
)
medico2 = Medico(
    codigo =  "002",
    nome = "JOÃO BORGES",
    sexo = "Masculino",
    especialidade = "Cardiologista"

)
# print(medico1.informacao_medico())
# print(medico2.informacao_medico())

#
#     def falar(self):
#         print(f"codigo                : {self.codigo}")
#         print(f'Sou médico, meu nome é: {self.nome}')
#         print(f"Meu sexo é            : {self.sexo}")
#         print(f"Minha especialidade é : {self.especialidade}")
#         print(f"Meu endereço é        : {self.endereco}")


# medico1 = Medico ("001", "JOSUALDO VASCONCELOS", "Masculino", "Clinico Geral", "Rua Aurora Messias, 342 - Janga - Paulista/PE")

# medico1.falar()

class Endereco:

    def __init__(self, rua, numero, complemento, bairro, cidade, uf, cep ):
        self.rua = rua
        self.numero = numero
        self.complmento = complemento
        self.bairro = bairro
        self.cidade = cidade
        self.uf = uf
        self.cep = cep

    def informacao_endereço(self):
        return(f"\033[1mRua:\033[0m {self.rua}, \033[1m\nnº:\033[0m {self.numero}, \033[1m\nComplemento:\033[m0 {self.complmento}"
               f"\033[1m\nBairro:\033[0m {self.bairro}, \033[1m\nCidade:\033[0m {self.cidade}, \033[1m\nUF:\033[0m {self.uf}, \033\n[1mCEP:\033[0m {self.cep}")
               #--> USANDO NEGRITO ABRE O NEGRITO COM  \003[m1  FECHANDO NEGRITO  \033[m0

endereço_médico1 = Endereco (
    rua = "Aurora Messia",
    numero = "342",
    complemento = "Edif.Porto Rico",
    bairro = "Janga",
    cidade = "Paulista",
    uf = "Pernambuco",
    cep = "53439-370"
)

endereço_médico2 = Endereco (
    rua = "Conde da Boa Vista",
    numero = "1200",
    complemento = "Ébano",
    bairro = "Boa Vista",
    cidade = "Recife",
    uf = "Pernambuco",
    cep = "50224-124"
)

endereço_paciente1 = Endereco (
    rua = "Rua Av. Regina Lacerda",
    numero = "650",
    complemento = "casa",
    bairro = "Jandim Atlântico",
    cidade = "Olinda",
    uf = "Pernambuco",
    cep = "53130-142"
)


endereço_paciente2 = Endereco (
    rua = "Rua Iritiano José dos Santos",
    numero = "420",
    complemento = "casa-A",
    bairro = "Rio Doce ",
    cidade = "Olinda",
    uf = "Pernambuco",
    cep = "53120-151"
)

# print(endereço_médico1.informacao_endereço())
# print(endereço_médico2.informacao_endereço())
# print(endereço_paciente1.informacao_endereço())
# print(endereço_paciente2.informacao_endereço())


print()
print(f"\033[1m MÉDICO {medico1.codigo} - DR.{medico1.nome}\033[0m ")
print()
print(medico1.informacao_medico())
print(endereço_médico1.informacao_endereço())
print()
print(f"\033[1m PACIENTE {paciente1.codigo}- {paciente1.nome}\033[0m")
print()
print(paciente1.informacao_paciente())
print(endereço_paciente1.informacao_endereço())
print()
print(f"\033[1m MÉDICO {medico2.codigo} - DR.{medico2.nome}\033[0m ")
print()
print(medico2.informacao_medico())
print(endereço_médico2.informacao_endereço())
print()
print(f"\033[1m PACIENTE {paciente2.codigo}- {paciente2.nome}\033[0m")
print()
print(paciente2.informacao_paciente())
print(endereço_paciente2.informacao_endereço())




#     def falar(self):
#         print(f"Moro na rua           : {self.rua} ")
#         print(f"Número                : {self.numero}")
#         print(f"Complemento           : {self.complmento}")
#         print(f"No bairrro            : {self.bairro}")
#         print(f"Na cidade de          : {self.cidade}")
#         print(f"No Estado de          : {self.uf}")
#         print(f"CEP                   : {self.cep}")

    



# endereco1 = Endereco("Autora Messias", 342, "Edificio Porto Rico", "Janga", "Paulista", "Pernambuco", "53439-370")


# endereco1.falar()


        




