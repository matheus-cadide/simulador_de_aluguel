
from orcamento_imobiliario_funcoes import Locacao, Orcamento

    # ------------ tipo de locação --------------------

quartos = 0
filhos = ''

tipo_locacao = input('             Orçamento\n'
                     'Casa Digite 1\n'
                     'Apartamento Digite 2\n'
                     'Estúdio Digite 3\n'
                     '     ').strip()
#caso, o usuário digite algo que não é para ser digitado
while tipo_locacao != '1' and tipo_locacao != '2' and tipo_locacao != '3':
    print('Digite de 1 ao 3')
    tipo_locacao = input('             Orçamento\n'
                         'Casa Digite 1\n'
                         'Apartamento Digite 2\n'
                         'Estúdio Digite 3\n'
                         '     ').strip()

#Tratamento de erro
while True:
    try:

        #-------------casa e apartamento----------------------------


        if tipo_locacao == '1' or tipo_locacao == '2':

            vagas = int(input('Digite quantas vagas (0 ou 1)?'))

            while vagas != 0 and vagas != 1:
                vagas = int(input('Digite quantas vagas (0 ou 1)?'))
        break
    except:
        print('Digite números')

while True:
    try:
        if tipo_locacao == '1' or tipo_locacao == '2':
            quartos = int(input('Quantos quartos (0 ou 1)?'))

            while quartos != 0 and quartos != 1:
                quartos = int(input('Quantos quartos (0 ou 1)?'))

        break
    except:
        print('Digite números')
while True:
    try:
         
         if tipo_locacao == '2':
            filhos = input('Possui crianças? (s/n)').strip().lower()
            while filhos != 's' and filhos != 'n':
                filhos = input('Possui crianças? (s/n)').strip().lower()
         break
    except:
        print('Digite números')

        #----------------Estudio---------------------

while True:
    try:
        if tipo_locacao == '3':
            vagas = int(input('Digite quantas vagas ?'))

            while vagas < 0:
                vagas = int(input('Digite quantas vagas ?'))
        break
    except:
        print('Digite números')

while True:
    try:
        parcelas_contrato = int(input('Quantidade de parcelas do contrato (1 a 5)?'))

        while parcelas_contrato < 1 and parcelas_contrato > 5:
            print('Digite entre 1 a 5')
            parcelas_contrato = int(input('Quantidade de parcelas do contrato (1 a 5)?'))

        break

    # caso, o usuário digite algo que não é para ser digitado

    except:
        print('Digite números')



#Traduzindo

if tipo_locacao == '1':
    tipo_locacao = 'casa'
if tipo_locacao == '2':
    tipo_locacao = 'apartamento'
if tipo_locacao == '3':
    tipo_locacao = 'estudio'

locacao = Locacao(tipo_locacao, vagas, quartos,filhos)
orcamento = Orcamento(tipo_locacao, parcelas_contrato, locacao)
orcamento.mostrar()
