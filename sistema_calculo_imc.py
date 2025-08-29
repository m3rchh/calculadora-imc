"""
Agora, faça um código Python de cálculo de IMC 
tendo como entradas o peso e a altura, 
retornando o valor do IMC calculado e sua classificação
Considere usar **kwargs.
"""

# Função para calcular o IMC com uso de **kwargs
def calcular_imc(**kwargs):
    peso = kwargs.get('peso')
    altura = kwargs.get('altura')
    
    # Verifica se os valores foram fornecidos
    if peso is None or altura is None:
        return "Erro: é necessário fornecer peso e altura."
    
    # Calcula o IMC
    imc = peso / (altura ** 2)
    
    # Classificação do IMC
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif 18.5 <= imc < 25:
        classificacao = "Peso normal"
    elif 25 <= imc < 30:
        classificacao = "Sobrepeso"
    elif 30 <= imc < 35:
        classificacao = "Obesidade grau I"
    elif 35 <= imc < 40:
        classificacao = "Obesidade grau II"
    else:
        classificacao = "Obesidade grau III (mórbida)"
    
    # Retorna o resultado com duas casas decimais
    return f"IMC: {imc:.2f} - Classificação: {classificacao}"


print("\n---------- CALCULADORA DE IMC ----------\n")

# Entrada do usuário
peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))

# Chamada da função com kwargs
resultado = calcular_imc(peso=peso, altura=altura)

# Exibição do resultado
print(resultado)
print("\n----------------------------------------\n")
