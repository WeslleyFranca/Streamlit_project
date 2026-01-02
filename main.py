import streamlit as st
import time
import functions as ft

st.title("Índice de Massa Corporal (IMC)")
st.write("O autoconhecimento é o primeiro passo para uma vida plena. Nossa calculadora de IMC transforma seus números em um guia para o seu bem-estar, revelando a harmonia entre seu peso e altura. Insira seus dados abaixo e descubra, em instantes, o ponto de partida ideal para cuidar ainda melhor da sua saúde!")

with st.form("imc_form"):
    st.write("### Seus Dados")
    nome = st.text_input("Digite seu nome: ")
    
    col1, col2 = st.columns(2)
    with col1:
        peso = st.number_input("Peso (kg):", min_value=0.0, format="%.2f")
    with col2:
        altura = st.number_input("Altura (m):", min_value=0.0, format="%.2f")

    submitted = st.form_submit_button("Calcular IMC")

if submitted:
  if len(nome) < 3:
    st.warning("O nome deve ter pelo menos 3 caracteres.")
  elif peso == 0:
    st.warning("O peso deve ser maior que zero.")
  elif altura <= 0:
    st.warning("A altura deve ser maior que zero.")
  else:
    resultado = ft.calcular_imc(peso, altura)
    classificacao, tipo_alerta = ft.calcular_resultado(resultado)

    st.divider()

    with st.spinner("Calculando seu IMC..."):
       time.sleep(0.5) 
       
    c1, c2 = st.columns([1, 2])

    with c1:
      st.metric(label="Seu IMC é:", value=f"{resultado:.2f}")

    with c2:
      mensagem = f"Olá **{nome}**, sua classificação é: **{classificacao}**."

      if tipo_alerta == "success":
        st.success(mensagem)
      elif tipo_alerta == "warning":
        st.warning(mensagem)
      else:
        st.error(mensagem)

  










