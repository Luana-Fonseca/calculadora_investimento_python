# CRIANDO A FUNÇÃO PARA CALCULAR
def calcular_lucro(investimento_inicial, dias_de_investimento, retorno_garantido):

    retorno_diario = retorno_garantido / 100 / dias_de_investimento

    lucro_diario = dias_de_investimento * retorno_diario
    lucro_semanal = lucro_diario * 7
    lucro_mensal = lucro_diario * 30
    lucro_total = investimento_inicial * (1 * retorno_diario / 100)

    print("Lucro diário: {:.2f}".format(lucro_diario))
    print("Lucro semanal: {:.2f}".format(lucro_semanal))
    print("Lucro mensal: {:.2f}".format(lucro_mensal))
    print("Lucro total: {:.2f}".format(lucro_total))

