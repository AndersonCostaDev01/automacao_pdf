# Importação das bibliotecas do projeto 
import PyPDF2
import os

# Incapsulando a função na variavel 
marger = PyPDF2.PdfMerger()


file_list = os.listdir('files') # Criando uma lista com os arquivos do diretorio "files"
file_list.sort() # Ordenando a lista de arquivos

# imprime em coluna a lista de arquivos que serao adicionados ao merger

print('\narquivos que serão adicionados ao merger:\n')
for i, file in enumerate(file_list, start=1):
    print(f'{i} - {file}')

'''
Cria um loop para percorrer a lista de arquivos e adicionar cada arquivo à variável 'marger'

e em seguida adiciona o arquivo ao merger.
'''

for file in file_list:
    if '.pdf' in file:
        marger.append(f'files/{file}')
    else:
        print(f'Arquivo {file} nao e um PDF')
        continue

marger.write('marger.pdf')
print('\n Arquivo criado com sucesso')

'''
Projeto finalizado com sucesso

Ao executar o projeto ele deve retornar uma arquivo na raiz com o pdf somado de todos os arquivos do diretorio "files"
'''