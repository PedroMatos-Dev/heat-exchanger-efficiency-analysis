# Análise de Eficiência de um Trocador de Calor

[Português](#português-br) | [English](#english-us)

---

## Português (BR)

### Sobre o projeto

Este é um projeto introdutório de análise de dados em Python. O objetivo é analisar a variação da eficiência térmica de um trocador de calor ao longo do tempo e responder à seguinte pergunta:

> **Em quanto tempo a eficiência do equipamento chegará a 90%?**

O programa lê os dados de um arquivo CSV, organiza os registros, compara os valores reais com os valores estimados por um modelo linear e calcula o coeficiente de determinação (R²).

### Dados

O arquivo `heat_exchanger.csv` possui 175 registros, cobrindo o período de 1º de janeiro a 30 de junho de 2022. Ele contém as seguintes colunas:

| Coluna | Descrição |
| --- | --- |
| `timestamp` | Data do registro |
| `water_inlet_temperature` | Temperatura de entrada da água |
| `glycol_inlet_temperature` | Temperatura de entrada do glicol |
| `out_glycol_temperature` | Temperatura de saída do glicol |
| `out_water_temperature` | Temperatura de saída da água |
| `heat_efficiency` | Eficiência térmica observada |

Nesta primeira análise, a variável utilizada é `heat_efficiency`.

### O que o programa faz

- Lê o arquivo CSV com o módulo `csv`;
- transforma os registros de eficiência em uma lista de dicionários;
- exibe uma amostra dos dados em formato de tabela;
- calcula a eficiência esperada para cada dia por meio de um modelo linear;
- compara os valores reais e calculados e apresenta o erro;
- calcula o coeficiente de determinação R²;
- estima o número de dias necessários para que a eficiência chegue a 90%.

### Modelo utilizado

A eficiência prevista é calculada pela equação linear:

```text
eficiência = 96,46 - 0,0196 × dias
```

Para descobrir o tempo correspondente a uma eficiência desejada, o programa aplica a equação inversa:

```text
dias = (eficiência desejada - 96,46) / -0,0196
```

Com esse modelo, a eficiência chega a **90% em aproximadamente 329,59 dias**.

### Como executar

#### Pré-requisitos

- Python 3 instalado;
- `AnaliseDados.py` e `heat_exchanger.csv` na mesma pasta.

O projeto utiliza apenas a biblioteca padrão do Python, portanto não é necessário instalar pacotes com `pip`.

#### Execução

No terminal, acesse a pasta do projeto e execute:

```bash
python AnaliseDados.py
```

Em alguns sistemas, o comando pode ser:

```bash
python3 AnaliseDados.py
```

### Estrutura do projeto

```text
ProjetoFinal/
├── AnaliseDados.py       # Leitura, análise e exibição dos resultados
├── heat_exchanger.csv    # Conjunto de dados utilizado
└── README.md             # Documentação do projeto
```

### Conceitos praticados

- Leitura de arquivos CSV;
- listas e dicionários;
- funções;
- laços de repetição;
- tratamento e formatação de dados;
- modelo linear;
- cálculo de erro e do coeficiente R².

### Próximos passos

- Exibir o valor de R² no resultado final;
- criar gráficos para comparar valores reais e previstos;
- utilizar a coluna `timestamp` diretamente na análise;
- separar a leitura, os cálculos e a apresentação em módulos;
- adicionar testes automatizados.

---

## English (US)

### About the project

This is an introductory data analysis project developed in Python. Its goal is to analyze how the thermal efficiency of a heat exchanger changes over time and answer the following question:

> **How long will it take for the equipment's efficiency to reach 90%?**

The program reads data from a CSV file, organizes the records, compares actual values with values estimated by a linear model, and calculates the coefficient of determination (R²).

### Dataset

The `heat_exchanger.csv` file contains 175 records covering January 1 through June 30, 2022. It includes the following columns:

| Column | Description |
| --- | --- |
| `timestamp` | Record date |
| `water_inlet_temperature` | Water inlet temperature |
| `glycol_inlet_temperature` | Glycol inlet temperature |
| `out_glycol_temperature` | Glycol outlet temperature |
| `out_water_temperature` | Water outlet temperature |
| `heat_efficiency` | Observed thermal efficiency |

This first analysis focuses on the `heat_efficiency` variable.

### What the program does

- Reads the CSV file using Python's `csv` module;
- converts the efficiency records into a list of dictionaries;
- displays a data sample as a table;
- calculates the expected efficiency for each day using a linear model;
- compares actual and calculated values and displays their error;
- calculates the R² coefficient of determination;
- estimates how many days it will take for efficiency to reach 90%.

### Model

The predicted efficiency is calculated with the following linear equation:

```text
efficiency = 96.46 - 0.0196 × days
```

To find the time associated with a target efficiency, the program uses the inverse equation:

```text
days = (target efficiency - 96.46) / -0.0196
```

According to this model, efficiency reaches **90% after approximately 329.59 days**.

### How to run

#### Requirements

- Python 3 installed;
- `AnaliseDados.py` and `heat_exchanger.csv` in the same directory.

This project only uses the Python standard library, so no packages need to be installed with `pip`.

#### Running the project

Open a terminal in the project directory and run:

```bash
python AnaliseDados.py
```

On some systems, use:

```bash
python3 AnaliseDados.py
```

### Project structure

```text
ProjetoFinal/
├── AnaliseDados.py       # Data loading, analysis, and result display
├── heat_exchanger.csv    # Dataset used by the analysis
└── README.md             # Project documentation
```

### Concepts practiced

- Reading CSV files;
- lists and dictionaries;
- functions;
- loops;
- data processing and formatting;
- linear models;
- error and R² calculation.

### Next steps

- Display the R² value in the final output;
- create charts comparing actual and predicted values;
- use the `timestamp` column directly in the analysis;
- separate data loading, calculations, and presentation into modules;
- add automated tests.

