import random
import streamlit as st

st.set_page_config(page_title="Adivina el Número", page_icon="🎲")
st.title("🎲 Adivina el Número")

# Inicializar el estado del juego si es la primera vez que carga
if "numero_secreto" not in st.session_state:
  st.session_state.numero_secreto = random.randint(1, 50)
  st.session_state.intentos = 7
  st.session_state.terminado = False
  st.session_state.mensaje = "He pensado un número entre el 1 y el 50. ¡Adivínalo!"
  st.session_state.tipo_mensaje = "info"

st.write(f"Intentos restantes: **{st.session_state.intentos}**")

# Mostrar el mensaje de estado actual
if st.session_state.tipo_mensaje == "info":
  st.info(st.session_state.mensaje)
elif st.session_state.tipo_mensaje == "warning":
  st.warning(st.session_state.mensaje)
elif st.session_state.tipo_mensaje == "success":
  st.success(st.session_state.mensaje)
elif st.session_state.tipo_mensaje == "error":
  st.error(st.session_state.mensaje)

# Si el juego sigue activo, mostramos los controles para jugar
if not st.session_state.terminado:
  intento = st.number_input("Elige tu número:", min_value=1, max_value=50, step=1)

  if st.button("Probar suerte", type="primary"):
    st.session_state.intentos -= 1

    if intento == st.session_state.numero_secreto:
      st.session_state.mensaje = (
          f"🎉 ¡Has ganado! El número era el {st.session_state.numero_secreto}."
      )
      st.session_state.tipo_mensaje = "success"
      st.session_state.terminado = True
      st.balloons()
    elif st.session_state.intentos == 0:
      st.session_state.mensaje = (
          "💀 ¡Se acabaron los intentos! El número era el"
          f" {st.session_state.numero_secreto}."
      )
      st.session_state.tipo_mensaje = "error"
      st.session_state.terminado = True
    elif intento < st.session_state.numero_secreto:
      st.session_state.mensaje = "📉 Demasiado bajo. Prueba con uno más alto."
      st.session_state.tipo_mensaje = "warning"
    else:
      st.session_state.mensaje = "📈 Demasiado alto. Prueba con uno más bajo."
      st.session_state.tipo_mensaje = "warning"

    st.rerun()

# Botón para reiniciar la partida en cualquier momento
if st.button("Nueva partida"):
  st.session_state.numero_secreto = random.randint(1, 50)
  st.session_state.intentos = 7
  st.session_state.terminado = False
  st.session_state.mensaje = "He pensado un nuevo número entre el 1 y el 50."
  st.session_state.tipo_mensaje = "info"
  st.rerun()
