import random
import streamlit as st

st.set_page_config(page_title="Crónicas de la Mazmorra", page_icon="⚔️", layout="centered")

# --- INICIALIZACIÓN DEL ESTADO ---
def iniciar_juego():
    st.session_state.hp = 100
    st.session_state.max_hp = 100
    st.session_state.energia = 50
    st.session_state.max_energia = 50
    st.session_state.pociones = 2
    st.session_state.oro = 0
    st.session_state.sala = 1
    st.session_state.max_salas = 6
    st.session_state.enemigo = None
    st.session_state.estado = "explorando"  # explorando, combate, victoria, derrota
    st.session_state.bitacora = ["🕯️ Enciendes tu antorcha y desciendes a las profundidades de la mazmorra..."]

if "hp" not in st.session_state:
    iniciar_juego()

def registrar(texto):
    st.session_state.bitacora.insert(0, texto)
    if len(st.session_state.bitacora) > 6:
        st.session_state.bitacora.pop()

# --- CABECERA Y ESTADÍSTICAS ---
st.title("⚔️ Crónicas de la Mazmorra")
st.caption(f"Nivel de profundidad: Sala {st.session_state.sala} de {st.session_state.max_salas}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("❤️ Salud", f"{st.session_state.hp}/{st.session_state.max_hp}")
col2.metric("⚡ Energía", f"{st.session_state.energia}/{st.session_state.max_energia}")
col3.metric("🧪 Pociones", st.session_state.pociones)
col4.metric("💰 Oro", st.session_state.oro)

st.progress(st.session_state.hp / st.session_state.max_hp)
st.divider()

# --- LÓGICA DE COMBATE ---
def generar_enemigo(es_jefe=False):
    if es_jefe:
        return {"nombre": "🐉 Dragón de las Sombras", "hp": 110, "max_hp": 110, "ataque": (15, 25)}
    monstruos = [
        {"nombre": "Goblin Saqueador", "hp": 45, "max_hp": 45, "ataque": (8, 14)},
        {"nombre": "Esqueleto Guardián", "hp": 60, "max_hp": 60, "ataque": (10, 16)},
        {"nombre": "Espectro Errante", "hp": 50, "max_hp": 50, "ataque": (12, 18)},
    ]
    return random.choice(monstruos).copy()

def turno_enemigo(defendiendo=False):
    enemigo = st.session_state.enemigo
    dano = random.randint(*enemigo["ataque"])
    if defendiendo:
        dano = max(2, dano // 3)
        registrar(f"🛡️ Alzas tu escudo. {enemigo['nombre']} golpea pero solo te hace {dano} de daño.")
    else:
        registrar(f"💥 {enemigo['nombre']} te ataca e inflige {dano} de daño.")
    
    st.session_state.hp = max(0, st.session_state.hp - dano)
    if st.session_state.hp == 0:
        st.session_state.estado = "derrota"
        registrar("💀 Has caído en la oscuridad de la mazmorra...")

# --- PANTALLAS SEGÚN ESTADO ---
if st.session_state.estado == "explorando":
    st.subheader("🚪 Ante ti se abre un pasillo oscuro...")
    c1, c2 = st.columns(2)
    
    with c1:
        if st.button("👣 Avanzar a la siguiente sala", use_container_width=True, type="primary"):
            st.session_state.sala += 1
            if st.session_state.sala == st.session_state.max_salas:
                st.session_state.enemigo = generar_enemigo(es_jefe=True)
                st.session_state.estado = "combate"
                registrar("🔥 ¡Has llegado a la cámara final! El Dragón de las Sombras despierta.")
            else:
                evento = random.choices(["combate", "tesoro", "fuente"], weights=[60, 25, 15])[0]
                if evento == "combate":
                    st.session_state.enemigo = generar_enemigo()
                    st.session_state.estado = "combate"
                    registrar(f"⚠️ ¡Emboscada! Aparece un {st.session_state.enemigo['nombre']}.")
                elif evento == "tesoro":
                    oro_ganado = random.randint(15, 40)
                    st.session_state.oro += oro_ganado
                    if random.random() < 0.4:
                        st.session_state.pociones += 1
                        registrar(f"🧰 Encuentras un cofre antiguo con {oro_ganado} de oro y 1 poción.")
                    else:
                        registrar(f"💰 Encuentras una bolsa con {oro_ganado} monedas de oro.")
                else:
                    cura = 25
                    st.session_state.hp = min(st.session_state.max_hp, st.session_state.hp + cura)
                    st.session_state.energia = st.session_state.max_energia
                    registrar(f"⛲ Descubres una fuente mágica. Recuperas {cura} de salud y toda tu energía.")
            st.rerun()

    with c2:
        if st.button("🧪 Beber poción (+35 Salud)", use_container_width=True, disabled=st.session_state.pociones == 0 or st.session_state.hp == st.session_state.max_hp):
            st.session_state.pociones -= 1
            st.session_state.hp = min(st.session_state.max_hp, st.session_state.hp + 35)
            registrar("🧪 Bebes una poción curativa y sientes cómo cierran tus heridas (+35 HP).")
            st.rerun()

elif st.session_state.estado == "combate":
    enemigo = st.session_state.enemigo
    st.subheader(f"Enemigo: {enemigo['nombre']}")
    st.write(f"Salud del enemigo: **{enemigo['hp']} / {enemigo['max_hp']}**")
    st.progress(enemigo["hp"] / enemigo["max_hp"])

    b1, b2, b3, b4 = st.columns(4)
    
    with b1:
        if st.button("🗡️ Ataque rápido", use_container_width=True):
            dano = random.randint(12, 20)
            enemigo["hp"] = max(0, enemigo["hp"] - dano)
            st.session_state.energia = min(st.session_state.max_energia, st.session_state.energia + 5)
            registrar(f"🗡️ Atacas con tu espada e infliges {dano} de daño (+5 Energía).")
            if enemigo["hp"] == 0:
                botin = random.randint(20, 50)
                st.session_state.oro += botin
                registrar(f"🏆 ¡Has derrotado a {enemigo['nombre']}! Obtienes {botin} de oro.")
                st.session_state.estado = "victoria" if st.session_state.sala == st.session_state.max_salas else "explorando"
            else:
                turno_enemigo()
            st.rerun()

    with b2:
        if st.button("🔥 Golpe crítico (20⚡)", use_container_width=True, disabled=st.session_state.energia < 20):
            st.session_state.energia -= 20
            dano = random.randint(28, 42)
            enemigo["hp"] = max(0, enemigo["hp"] - dano)
            registrar(f"🔥 ¡Desatas un golpe devastador! Infliges {dano} de daño crítico.")
            if enemigo["hp"] == 0:
                botin = random.randint(20, 50)
                st.session_state.oro += botin
                registrar(f"🏆 ¡Has derrotado a {enemigo['nombre']}! Obtienes {botin} de oro.")
                st.session_state.estado = "victoria" if st.session_state.sala == st.session_state.max_salas else "explorando"
            else:
                turno_enemigo()
            st.rerun()

    with b3:
        if st.button("🛡️ Defender (+15⚡)", use_container_width=True):
            st.session_state.energia = min(st.session_state.max_energia, st.session_state.energia + 15)
            turno_enemigo(defendiendo=True)
            st.rerun()

    with b4:
        if st.button("🧪 Poción", use_container_width=True, disabled=st.session_state.pociones == 0):
            st.session_state.pociones -= 1
            st.session_state.hp = min(st.session_state.max_hp, st.session_state.hp + 35)
            registrar("🧪 Bebes una poción en mitad del combate (+35 HP).")
            turno_enemigo()
            st.rerun()

elif st.session_state.estado == "victoria":
    st.balloons()
    st.success(f"👑 ¡VICTORIA! Has conquistado la mazmorra y escapas con {st.session_state.oro} monedas de oro.")
    if st.button("🔄 Jugar de nuevo", type="primary"):
        iniciar_juego()
        st.rerun()

elif st.session_state.estado == "derrota":
    st.error("💀 FIN DE LA PARTIDA. Tu aventura termina aquí.")
    if st.button("🔄 Intentarlo de nuevo", type="primary"):
        iniciar_juego()
        st.rerun()

# --- BITÁCORA DE AVENTURA ---
st.divider()
st.subheader("📜 Bitácora de eventos")
for linea in st.session_state.bitacora:
    st.write(linea)
