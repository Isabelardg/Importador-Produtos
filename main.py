import csv  # leitura de arquivos CSV
import json  # manipulação de JSON
import os  # usado para criar pastas automaticamente


# constantes 
PASTA_DATA = "data/"       # pasta onde ficam os CSV
PASTA_OUTPUT = "output/"  # pasta onde vai salvar o JSON
ARQUIVO_JSON = "produtos.json"  # nome do arquivo final


def ler_planilha(caminho):  # função que lê o arquivo CSV e retorna os produtos válidos
    produtos = []
    erros = 0       # contador de erros para quando der algum problema no código
    ignorados = 0   # contador de linhas inválidas para quando falham na verificação

    # abre o arquivo em modo leitura
    with open(caminho, mode='r', encoding='utf-8') as arquivo:
        # converte cada linha em um dicionário para acessar os dados pelo nome e nao pela posição
        leitor = csv.DictReader(arquivo)

        # deixa todos os nomes das colunas em minúsculo 
        leitor.fieldnames = [campo.lower() for campo in leitor.fieldnames]

        # percorre todas as linhas do arquivo
        for i, linha in enumerate(leitor, start=1):
            try:
                # extrai e trata os dados das colunas
                nome = linha["nome"].strip()  # strip remove espaços extras
                preco = float(linha["preco"])
                estoque = int(linha["estoque"])
                categoria = linha["categoria"].strip()

                # valida os dados para evitar valores inválidos ou inconsistentes
                if (
                    not nome or len(nome) < 3 or
                    not categoria or len(categoria) < 3 or
                    preco < 0 or preco > 10000 or
                    estoque < 0 or estoque > 1000
                ):
                    print(f"⚠️ Linha {i} ignorada (dados inválidos)")
                    ignorados += 1  # soma 1 linha ignorada
                    continue

                # cria a estrutura do produto
                produto = {
                    "nome": nome,
                    "preco": preco,
                    "estoque": estoque,
                    "categoria": categoria
                }

                # adiciona à lista de produtos válidos
                produtos.append(produto)

            except Exception as e:
                # trata erros de conversão ou leitura dos dados ex: um texto no lugar de número
                print(f"❌ Erro na linha {i}: {e}")
                erros += 1  # soma 1 erro

    # mostra um resumo no final da leitura
    print(f"{ignorados} linhas ignoradas")
    print(f"{erros} erros encontrados")

    return produtos  # retorna apenas os produtos válidos


def salvar_json(dados, caminho):  # salva os dados no arquivo JSON
    # garante que a pasta de saída existe e se não existir, ele cria automaticamente
    os.makedirs(PASTA_OUTPUT, exist_ok=True)

    # abre o arquivo em modo escrita
    with open(caminho, mode='w', encoding='utf-8') as arquivo:
        # grava os dados formatados, sobrescrevendo o conteúdo anterior
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)


def main():  # função principal do programa

    # solicita o nome do arquivo ao usuário
    nome_arquivo = input("Digite o nome do arquivo (ex: produtos.csv): ")

    print("Iniciando importação...")

    try:
        # procura na pasta o arquivo que o usuario digitou
        produtos = ler_planilha(f"{PASTA_DATA}{nome_arquivo}")
    except FileNotFoundError:
        # caso o arquivo não exista
        print("❌ Arquivo não encontrado.")
        return 

    # mostra a quantidade de produtos válidos processados
    print(f"{len(produtos)} produtos carregados")

    # salva o JSON pronto na pasta output
    salvar_json(produtos, f"{PASTA_OUTPUT}{ARQUIVO_JSON}")

    print("JSON gerado com sucesso! ✅")


# garante que o código só execute se este arquivo for o principal
if __name__ == "__main__":
    main()