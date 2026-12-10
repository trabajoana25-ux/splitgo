import streamlit as st
st.title("Split&Go")
st.write("Reparte os gastos cos teus amigos")

st.header("Gastos da saída")
comida = st.number_input("Comida (€)", min_value=0.0)
transporte = st.number_input("Transporte (€)", min_value=0.0)
outros = st.number_input("Outros gastos (€)", min_value=0.0)
persoas = st.slider("Número de persoas", 2, 15, 4)

total = comida + transporte + outros
importe = total / persoas

st.divider()
st.header("Resultados")
st.metric("Gasto total", f"{total:.2f} €")
st.metric("Por persoa", f"{importe:.2f} €")


st.subheader("Distribución dos gastos")
gastos = {
    "Categoría": ["Comida", "Transporte", "Outros"],
    "Importe": [comida, transporte, outros]
}
st.bar_chart(gastos, x="Categoría", y="Importe",
             color="Categoría")