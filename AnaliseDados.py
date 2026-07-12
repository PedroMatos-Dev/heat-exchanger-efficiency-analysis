import csv

coluna_interesse = "heat_efficiency"
dados = "heat_exchanger.csv"


dados_list = []

with open(dados, mode = "r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo)
    for i, linha in enumerate(leitor):
        estrutura_temp = {
            "heat_efficiency":float(linha["heat_efficiency"]),
            "dias": int(i)
        }
        dados_list.append(estrutura_temp)

def mostrar_dados_tabela(lista_dados = None, limite=10):
    print(f"Dia | Ediciência")
    print("---"*10)

    for item in lista_dados[:limite]:
        print(f"{item['dias']} | {item['heat_efficiency']}")

mostrar_dados_tabela(dados_list)

# codigo gerado pelo chatgpt

def mostrar_dados_tabela(lista_dados, limite=10):
    """
    Exibe os primeiros registros de eficiência em formato de tabela.

    Args:
        lista_dados (list): Lista de dicionários contendo as chaves
            'dias' e 'heat_efficiency'.
        limite (int): Quantidade máxima de registros a serem exibidos.
    """

    if not lista_dados:
        print("Nenhum dado disponível.")
        return

    print(f"{'Dia':<5} | {'Eficiência':>12} | {'Eficiencia Calculada'}")
    print("-" * 20)

    for item in lista_dados[:limite]:
        try:
            dia = item.get("dias", "-")
            eficiencia = float(item.get("heat_efficiency"))
            eficiencia_calculada = float(item.get("eficiencia_calculada", 0))
            print(f"{item['dias']:<5} | {eficiencia:>12.2f} | {eficiencia_calculada}")
        except(ValueError, TypeError):
            print(f"{dia:<5} | {'Valor inválido':>12}")

mostrar_dados_tabela(dados_list)

def eficiencia(tempo):

    b0 = 96.46
    b1 = -0.0196

    eficiencia_calculada = b0 + b1 * tempo

    return eficiencia_calculada

eficiencia(7)


eficiencia_calculada = []

for item in dados_list:
    valor_calculado = eficiencia(item["dias"])
    eficiencia_calculada.append(valor_calculado)
    item["eficiencia_calculada"] = float(valor_calculado)


print(f"{'Dia':>4} | {'Real':>10} | {'Calculado':>10} | {'Erro':>10}")
print("-"*40)

for item in dados_list[:20]:
    real = item["heat_efficiency"]
    calc = item["eficiencia_calculada"]
    erro = calc - real
    print(f"{item['dias']:>4} | {real:10.3f} | {calc:>10.3f} | {erro:>10.3f}")


# TODO 1: crie a funcao coeficiente_determinacao(y_real, y_pred).
# TODO 2: calcule a media de y_real.
# TODO 3: calcule ss_res com um loop (erro = real - pred; some erro**2).
# TODO 4: calcule ss_tot com um loop (variacao = real - media; some variacao**2).
# TODO 5: trate o caso ss_tot == 0 retornando 0.0.
# TODO 6: retorne 1 - (ss_res / ss_tot).
# TODO 7: monte listas valores_reais e valores_calculados a partir de dados.
# TODO 8: chame a funcao e imprima o R2 final.

def calcular_r2(lista_dados):
    """
    Calcula o Coeficiente de Determinação (R²).

    Args:
        lista_dados (list): Lista contendo os campos
            'heat_efficiency' e 'eficiencia_calculada'.

    Returns:
        float: Valor do R².
    """

    if not lista_dados:
        raise ValueError("A lista de dados está vazia.")

    # Valores reais
    reais = [item["heat_efficiency"] for item in lista_dados]

    # Valores calculados
    previstos = [item["eficiencia_calculada"] for item in lista_dados]

    # Média dos valores reais
    media_real = sum(reais) / len(reais)

    # Soma dos quadrados dos resíduos
    ss_res = sum(
        (real - previsto) ** 2
        for real, previsto in zip(reais, previstos)
    )

    # Soma total dos quadrados
    ss_tot = sum(
        (real - media_real) ** 2
        for real in reais
    )

    # Caso todos os valores reais sejam iguais
    if ss_tot == 0:
        return 1.0 if ss_res == 0 else 0.0

    return 1 - (ss_res / ss_tot)

calcular_r2(dados_list)


# Encontrar a eficiencia = 90 | Questão principal! 
#Função para calcular o inverso, recebe um valor de eficiencia

def tempo_estimado(eficiencia):
    b0 = 96.46
    b1 = -0.0196
    tempo = (eficiencia - b0) / b1
    return tempo

print(f"Tempo estimado para 90% de eficiência: {tempo_estimado(90):.2f} dias")