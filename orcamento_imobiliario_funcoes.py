

#Criando a classe Locacao
class Locacao():

    def __init__(self, tipo, vagas, quartos, filhos):

        #-------------guardando as informações dentro do objeto------------

        self.tipo = tipo
        self.vagas = vagas
        self.quartos = quartos
        self.filhos = filhos


    #------------Calculando o aluguel---------------


    def Calcular_aluguel (self):


        #----------Casa-------------
        if self.tipo == 'casa':

            valor = 900

            if self.vagas == 1:
                valor += 300

            if self.quartos == 1:
                valor += 250
                return valor

            return valor
        #----------Apartamento---------

        if self.tipo == 'apartamento':
            valor = 700


            if self.vagas == 1:
                valor += 300
            if self.quartos == 1:
                valor += 200

            if self.filhos == 's':
                valor *= 0.95
                return valor
            return valor
        #-------------------Estúdio--------------


        if self.tipo == 'estudio':
            valor = 1200


            if self.vagas > 2:
                valor += 250 + (self.vagas * 60)
                return valor
            else:
                valor += 250
                return valor


#Criando a classe orcamento


class Orcamento():
    contrato = 2000

    def __init__(self, tipo, parcelas_contrato, locacao):
        self.tipo = tipo
        self.parcelas_contrato = parcelas_contrato
        self.locacao = locacao

    def mostrar(self):

        print("\n===== ORÇAMENTO =====")
        print(f"Tipo de imóvel: {self.tipo}")
        print(f"Valor do aluguel: R$ {self.locacao.Calcular_aluguel():.2f}")
        print(f"Contrato: R$ {self.contrato:.2f}")
        print(f"Parcelamento do contrato: {self.parcelas_contrato}x de R$ {self.contrato / self.parcelas_contrato:.2f}")
        print(f"Primeiras parcelas: R$ {self.locacao.Calcular_aluguel() + self.contrato/ self.parcelas_contrato:.2f}")
        print(f"Após o contrato: R$ {self.locacao.Calcular_aluguel():.2f}")

