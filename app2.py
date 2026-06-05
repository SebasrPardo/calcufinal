import streamlit as st
import sympy as sp

from logic.funciones import *
from logic.agente_matematico import crear_runner, consultar_agente, generar_session_id


st.set_page_config(
    page_title="Calculadora",
    layout="wide",
)


@st.cache_resource
def cargar_agente():
    return crear_runner()


if "session_id_agente" not in st.session_state:
    st.session_state.session_id_agente = generar_session_id()

if "mensajes_agente" not in st.session_state:
    st.session_state.mensajes_agente = []


st.sidebar.title("Calculadora")

paginas = st.sidebar.radio(
    "Opciones",
    [
        "Calculadora",
        "Geometria",
        "Derivadas",
        "Agente Matemático"
    ]
)


if paginas == "Calculadora":
    st.title("Calculadora")

    operaciones = st.selectbox(
        "Opciones",
        [
            "Sumar",
            "Restar",
            "Multiplicar",
            "Dividir",
            "Potencia"
        ]
    )

    num1 = st.number_input("Ingrese un numero 1:", step=1)
    num2 = st.number_input("Ingrese un numero 2:", step=1)

    if operaciones == "Sumar":
        st.title("Sumar")

        if st.button("Sumar"):
            resultado = Sumar(num1, num2)
            st.success(f"Resultado: {resultado}")

    if operaciones == "Restar":
        st.title("Restar")

        if st.button("Restar"):
            resultado = Restar(num1, num2)
            st.success(f"Resultado: {resultado}")

    if operaciones == "Multiplicar":
        st.title("Multiplicar")

        if st.button("Multiplicar"):
            resultado = Multiplicar(num1, num2)
            st.success(f"Resultado: {resultado}")

    if operaciones == "Dividir":
        st.title("Dividir")

        if st.button("Dividir"):
            if num2 != 0:
                resultado = Dividir(num1, num2)
                st.success(f"Resultado: {resultado}")
            else:
                st.error("No se puede dividir entre 0")

    if operaciones == "Potencia":
        st.title("Potencia")

        if st.button("Potencia"):
            resultado = potencia(num1, num2)
            st.success(f"Resultado: {resultado}")


if paginas == "Geometria":
    st.title("Geometria")

    opciones2 = st.selectbox(
        "Opciones",
        [
            "Areas",
            "Perimetros",
        ]
    )

    if opciones2 == "Areas":
        st.title("Areas")

        figuras = st.selectbox(
            "Opciones",
            [
                "Area del Cuadrado",
                "Area del Triangulo",
                "Area del Rectangulo",
                "Area del Rombo",
                "Area del Circulo",
                "Area del Pentagono"
            ]
        )

        if figuras == "Area del Cuadrado":
            st.title("Area del Cuadrado")

            lado = st.number_input("Ingrese el lado del cuadrado:", step=1)

            if st.button("Area del Cuadrado"):
                resultado = area_cuadrado(lado)
                st.success(f"Resultado: {resultado}")

        elif figuras == "Area del Triangulo":
            st.title("Area del Triangulo")

            base = st.number_input("Ingrese la base del triangulo:", step=1)
            altura = st.number_input("Ingrese la altura del triangulo:", step=1)

            if st.button("Area del Triangulo"):
                resultado = area_triangulo(base, altura)
                st.success(f"Resultado: {resultado}")

        elif figuras == "Area del Rectangulo":
            st.title("Area del Rectangulo")

            base = st.number_input("Ingrese la base del rectangulo:", step=1)
            altura = st.number_input("Ingrese la altura del rectangulo:", step=1)

            if st.button("Area del Rectangulo"):
                resultado = area_rectangulo(base, altura)
                st.success(f"Resultado: {resultado}")

        elif figuras == "Area del Rombo":
            st.title("Area del Rombo")

            dia_mayor = st.number_input("Ingrese la diagonal mayor:", step=1)
            dia_menor = st.number_input("Ingrese la diagonal menor:", step=1)

            if st.button("Area del Rombo"):
                resultado = area_rombo(dia_mayor, dia_menor)
                st.success(f"Resultado: {resultado}")

        elif figuras == "Area del Circulo":
            st.title("Area del Circulo")

            radio = st.number_input("Ingrese la radio del circulo:", step=1)

            if st.button("Area del Circulo"):
                resultado = area_circulo(radio)
                st.success(f"Resultado: {resultado}")

        elif figuras == "Area del Pentagono":
            st.title("Area del Pentagono")

            perimetro = st.number_input("Ingrese el perimetro del pentagono:", step=1)
            apotema = st.number_input("Ingrese el apotema del pentagono", min_value=1.00)

            if st.button("Area del Pentagono"):
                resultado = area_pentagono(perimetro, apotema)
                st.success(f"Resultado: {resultado}")

    if opciones2 == "Perimetros":
        st.write("No molestar Ingeniero esta durmiendo")


if paginas == "Derivadas":
    st.title("Derivadas con SymPy")

    funcion_txt = st.text_input(
        "Función:",
        placeholder="Ejemplo: x**2 + 3*x + 5"
    )

    variable_txt = st.text_input(
        "Variable:",
        value="x"
    )

    col_rango1, col_rango2 = st.columns(2)

    with col_rango1:
        x_min = st.number_input("Valor mínimo de X:", value=-10)

    with col_rango2:
        x_max = st.number_input("Valor máximo de X:", value=10)

    st.info("Para potencias usa **. Ejemplo: x**2")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Resolver derivada"):
            try:
                resultado = resolver_derividad(funcion_txt, variable_txt)

                st.subheader("Resultado")

                st.latex(
                    r"\frac{d}{d" + variable_txt + r"}\left(" +
                    sp.latex(sp.sympify(funcion_txt)) +
                    r"\right)=" +
                    sp.latex(resultado)
                )

                st.success(f"Derivada: {resultado}")

            except Exception as e:
                st.error("No se pudo resolver la derivada.")
                st.code(str(e))

    with col2:
        if st.button("Graficar"):
            try:
                fig = graficar_funcion_y_derivada(
                    funcion_txt,
                    variable_txt,
                    x_min,
                    x_max
                )

                st.plotly_chart(fig, use_container_width=True)

            except Exception as e:
                st.error("No se pudo graficar.")
                st.code(str(e))


if paginas == "Agente Matemático":
    st.title("Agente Matemático con ADK")

    st.write(
        "Pregúntale al agente sobre derivadas, integrales, geometría, álgebra, "
        "errores de código o cómo mejorar tu calculadora."
    )

    runner, session_service = cargar_agente()

    col_borrar, col_info = st.columns([1, 4])

    with col_borrar:
        if st.button("Limpiar chat"):
            st.session_state.mensajes_agente = []
            st.session_state.session_id_agente = generar_session_id()
            st.rerun()

    st.divider()

    for mensaje in st.session_state.mensajes_agente:
        with st.chat_message(mensaje["role"]):
            st.write(mensaje["content"])

    pregunta = st.chat_input("Escribe tu pregunta matemática...")

    if pregunta:
        st.session_state.mensajes_agente.append(
            {
                "role": "user",
                "content": pregunta
            }
        )

        with st.chat_message("user"):
            st.write(pregunta)

        with st.chat_message("assistant"):
            with st.spinner("Pensando..."):
                try:
                    respuesta = consultar_agente(
                        runner,
                        session_service,
                        st.session_state.session_id_agente,
                        pregunta
                    )

                    st.write(respuesta)

                    st.session_state.mensajes_agente.append(
                        {
                            "role": "assistant",
                            "content": respuesta
                        }
                    )

                except Exception as e:
                    st.error("Ocurrió un error con el agente.")
                    st.code(str(e))