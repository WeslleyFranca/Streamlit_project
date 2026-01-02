def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

def calcular_resultado(resultado):
  if resultado < 18.5:
      return "Abaixo do peso ideal.", "warning"
  elif resultado < 24.9:
      return "Peso ideal.", "success"
  elif resultado < 29.9:
      return "Sobrepeso.", "warning"
  else:
      return "Obesidade.", "error"