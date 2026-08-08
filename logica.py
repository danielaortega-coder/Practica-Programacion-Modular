"""
Módulo de Lógica de Negocio
===========================
Este módulo contiene la lógica matemática y de validación para el ajuste
de calibración de sensores en automatización industrial.
"""

def calcular_nuevo_valor(valor_texto: str, incremento: int) -> str:
    """
    Procesa el texto ingresado, valida que sea un número entero y le aplica
    un incremento o decremento.

    Parameters
    ----------
    valor_texto : str
        Texto ingresado en la interfaz gráfica.
    incremento : int
        Valor numérico a sumar o restar (+1 o -1).

    Returns
    -------
    str
        El resultado formateado como texto, o un mensaje de error si no es válido.

    Examples
    --------
    >>> calcular_nuevo_valor("5", 1)
    '6'
    >>> calcular_nuevo_valor("", 1)
    '1'
    >>> calcular_nuevo_valor("abc", 1)
    'Error: Ingresa un número'
    """
    if valor_texto == "":
        valor_texto = "0"
       
    try:
        valor_numerico = int(valor_texto)
        resultado = valor_numerico + incremento
        return str(resultado)
    except ValueError:
        return "Error: Ingresa un número"