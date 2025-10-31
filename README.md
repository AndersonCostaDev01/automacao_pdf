## Descrição do Projeto

O objetivo deste projeto é **agrupar uma sequência de arquivos PDF** em um único arquivo consolidado.  

Os arquivos a serem combinados devem estar **numerados** de forma que sigam a **ordem lógica definida pelo usuário**. Todos os arquivos devem ser colocados dentro da pasta `files/`.

Durante a execução, o script:
- **Valida** se cada arquivo possui a extensão `.pdf`;
- **Ignora** automaticamente arquivos que não sejam PDF;
- **Informa no terminal** quais arquivos foram ignorados, exibindo mensagens como:  
  `O arquivo X não é um PDF, será ignorado.`

---

## Como Executar

1. Certifique-se de que todos os arquivos PDF estão dentro da pasta `files/`;
2. Abra o terminal na **raiz do projeto**;
3. Execute o comando:

```shell
python main.py
```