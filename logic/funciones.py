import sympy as sp
import plotly.graph_objects as go

def Sumar(a, b):
    return a + b
def Restar(a, b):
    return a - b
def Multiplicar(a, b):
    return a * b
def Dividir(a, b):
    return a / b
def potencia(base, exponente):
    return base ** exponente
def area_cuadrado(a):
    return a*a
def area_triangulo(a,b):
    return (a * b)/2
def area_rectangulo(a,b):
    return a*b
def area_rombo(a,b):
    return (a*b)/2
def area_circulo(a):
    return float(sp.pi * a**2)
def area_pentagono(a,b):
    return (a*b)/2

def resolver_derividad(funcion_txt, variable_txt="x"):
    variable = sp.Symbol(variable_txt)
    funcion = sp.sympify(funcion_txt)
    derivada = sp.diff(funcion, variable)
    return derivada
def graficar_funcion_y_derivada(funcion_texto, variable_texto="x", x_min=-10, x_max=10):
    variable = sp.Symbol(variable_texto)

    funcion = sp.sympify(funcion_texto)
    derivada = sp.diff(funcion, variable)

    valores_x = []
    valores_y = []
    valores_derivada = []

    cantidad_puntos = 400
    paso = (x_max - x_min) / cantidad_puntos

    for i in range(cantidad_puntos + 1):
        valor_x = x_min + i * paso

        try:
            y = funcion.subs(variable, valor_x).evalf()
            dy = derivada.subs(variable, valor_x).evalf()

            valores_x.append(float(valor_x))
            valores_y.append(float(y))
            valores_derivada.append(float(dy))

        except:
            pass

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=valores_x,
        y=valores_y,
        mode="lines",
        name="Función original"
    ))

    fig.add_trace(go.Scatter(
        x=valores_x,
        y=valores_derivada,
        mode="lines",
        name="Derivada"
    ))

    fig.update_layout(
        title="Gráfica de la función y su derivada",
        xaxis_title=variable_texto,
        yaxis_title="y"
    )

    return fig