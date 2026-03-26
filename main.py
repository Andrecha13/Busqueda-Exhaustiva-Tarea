import numpy as np
import matplotlib.pyplot as plt

class BusquedaExhaustiva:
    def __init__(self, a, b, tolerancia=0.001):
        self.a = a
        self.b = b
        self.tolerancia = tolerancia

        # Lineamiento: calcular n según precisión deseada
        self.n = int((b - a) / tolerancia)

        # Lineamiento: paso h derivado de la tolerancia
        self.h = (b - a) / self.n

    def resolver(self, f):
        """
        Sigue los 3 pasos del algoritmo de búsqueda exhaustiva:
        1. Elegir n puntos en el intervalo con paso h.
        2. Evaluar la función en cada punto.
        3. Seleccionar el mínimo.
        """

        # 1. Construir puntos
        x_vals = np.linspace(self.a, self.b, self.n + 1)

        # 2. Evaluar función externa (lambda o función)
        y_vals = f(x_vals)

        # 3. Encontrar mínimo
        idx = np.argmin(y_vals)
        x_min = x_vals[idx]
        f_min = y_vals[idx]

        return x_min, f_min, x_vals, y_vals

    def graficar(self, x_vals, y_vals, x_min, f_min, titulo):
        plt.figure()
        plt.plot(x_vals, y_vals)
        plt.scatter([x_min], [f_min])
        plt.title(titulo)
        plt.xlabel("x")
        plt.ylabel("f(x)")
        plt.grid(True)
        plt.show()



"""Clase: FuncionObjetivo"""

class FuncionObjetivo:
    def __init__(self, nombre, funcion, a, b):
        self.nombre = nombre
        self.funcion = funcion
        self.a = a
        self.b = b


""" Clase: GestorPruebas"""

class GestorPruebas:

    def __init__(self):
        self.resultados = []

    def ejecutar_prueba(self, funcion_objetivo: FuncionObjetivo):
        opt = BusquedaExhaustiva(funcion_objetivo.a, funcion_objetivo.b)

        x_min, f_min, xv, yv = opt.resolver(funcion_objetivo.funcion)

        print(f"--- {funcion_objetivo.nombre} ---")
        print(f"Intervalo: [{funcion_objetivo.a}, {funcion_objetivo.b}]")
        print(f"Mínimo aproximado x*: {x_min:.5f}")
        print(f"f(x*): {f_min:.6f}")
        print(f"Error aproximado: ±{opt.tolerancia}\n")

        # Gráfica
        opt.graficar(xv, yv, x_min, f_min, funcion_objetivo.nombre)

        # Almacenar resultados para la tabla final
        self.resultados.append(
            (funcion_objetivo.nombre, x_min, f_min, opt.tolerancia)
        )

    def mostrar_tabla_final(self):
        print("\n=== TABLA RESUMEN FINAL ===")
        print("Función\t\t\t  x_min\t\t f(x_min)\t Error")
        print("-------------------------------------------------------------")

        for nombre, x, fx, e in self.resultados:
            print(f"{nombre:25} {x:.4f}\t {fx:.6f}\t ±{e}")
            

""" Funciones externas"""


f_cuadratica = FuncionObjetivo(
    "Función Cuadrática",
    lambda x: x**2 - 4*x + 4,
    0, 5
)

f_trig = FuncionObjetivo(
    "Función Trigonométrica",
    lambda x: x + np.sin(x),
    0, 10
)

f_poli = FuncionObjetivo(
    "Función Polinomial",
    lambda x: x**4 - 14*x**3 + 60*x**2 - 70*x,
    0, 5
)



print("\n===== RESULTADOS INDIVIDUALES =====\n")

gestor = GestorPruebas()

gestor.ejecutar_prueba(f_cuadratica)
gestor.ejecutar_prueba(f_trig)
gestor.ejecutar_prueba(f_poli)

gestor.mostrar_tabla_final()