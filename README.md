# 📦 Importador de Produtos (CSV → JSON)

### Sistema em Python para leitura, validação e conversão de dados CSV em JSON estruturado

[![Status do Projeto](https://img.shields.io/badge/Status-Concluído-success.svg)]()
[![Tecnologia Principal](https://img.shields.io/badge/Python-CSV%20%7C%20JSON-blue.svg)]()

---

## 📌 Sobre o Projeto

Este projeto foi desenvolvido como uma forma de simular um fluxo real de importação e tratamento de dados, algo muito comum em sistemas utilizados no dia a dia de empresas.

A ideia principal é receber informações em formato CSV, processar esses dados de forma organizada, aplicar validações para garantir consistência e, por fim, gerar um arquivo JSON estruturado pronto para uso em outros sistemas.

Durante esse processo, o sistema também trata possíveis erros de entrada e ignora dados inválidos, garantindo que apenas informações confiáveis sejam mantidas no resultado final.

---

## ⚙️ Funcionalidades

- Leitura de arquivos CSV  
- Conversão de linhas em dicionários  
- Validação de dados (nome, preço, estoque e categoria)  
- Tratamento de erros durante a leitura  
- Padronização e organização dos dados  
- Geração de arquivo JSON estruturado  
- Separação de entrada e saída em pastas (`data` e `output`)  

---

## 💻 Tecnologias Utilizadas

| Categoria | Tecnologias |
| :--- | :--- |
| Linguagem | Python |
| Leitura de dados | csv |
| Formato de saída | JSON |
| Organização de arquivos | os |

---

## 📂 Estrutura do Projeto

O projeto está organizado da seguinte forma:


```plaintext
importador-produtos/
│
├── data/        # arquivos CSV de entrada
├── output/      # arquivos JSON gerados
├── main.py      # código principal do sistema
└── README.md    # documentação do projeto
```

---

## ▶️ Como Executar o Projeto

Coloque o arquivo CSV dentro da pasta `data/` e execute o programa:

```bash
python main.py
```

Em seguida, informe o nome do arquivo quando solicitado.

Exemplo:

produtos.csv

-- 

📄 Resultado

Após a execução, o sistema irá gerar automaticamente um arquivo JSON dentro da pasta output/, contendo os dados tratados e validados.

--

## 🎯 Objetivo do Projeto

Este projeto foi criado para praticar conceitos fundamentais de programação em Python, como:

- Manipulação de arquivos  
- Estruturação de dados  
- Validação de informações  
- Tratamento de erros  
- Organização de projetos
  
--

## 🖼️ Demonstração do Projeto

### Entrada (CSV)
Exemplo de arquivo utilizado como entrada do sistema.
<img width="1363" height="684" alt="Captura de tela 2026-04-18 164425" src="https://github.com/user-attachments/assets/705f643a-2034-4d38-a76e-ff65d712c29c" />


### Execução no terminal
Execução do programa, onde o sistema solicita o arquivo de entrada, realiza o processamento dos dados e exibe o resultado final.
<img width="1365" height="670" alt="Captura de tela 2026-04-18 164823" src="https://github.com/user-attachments/assets/eaf4b955-49e3-4f67-b84a-f939a0c18501" />

### Saída (JSON gerado)
Resultado final do processamento. O sistema gera um arquivo JSON estruturado contendo apenas os dados válidos após a validação.
<img width="1360" height="711" alt="Captura de tela 2026-04-18 164943" src="https://github.com/user-attachments/assets/e4752d3f-3d9d-4b16-9dae-5c1d21def1aa" />
