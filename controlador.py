"""
Módulo Controlador
==================
Responsable de conectar la interfaz gráfica Tkinter con la lógica del programa.
"""

from logica import calcular_nuevo_valor

def actualizar_interfaz(entrada_datos, delta: int) -> None:
    """
    Obtiene el texto del Entry, calcula el nuevo valor y actualiza la ventana.

    Parameters
    ----------
    entrada_datos : tkinter.Entry
        Widget de entrada de datos de Tkinter.
    delta : int
        Cambio numérico a aplicar (+1 o -1).
    """
    valor_actual = entrada_datos.get()
    nuevo_texto = calcular_nuevo_valor(valor_actual, delta)
    entrada_datos.delete(0, 'end')
    entrada_datos.insert(0, nuevo_texto)

def incrementar(entrada_datos, event=None) -> None:
    """Manejador para el evento de incremento (+1)."""
    actualizar_interfaz(entrada_datos, 1)

def reducir(entrada_datos, event=None) -> None:
    """Manejador para el evento de reducción (-1)."""
    actualizar_interfaz(entrada_datos, -1)