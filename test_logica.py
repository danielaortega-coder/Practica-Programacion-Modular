"""
Pruebas Unitarias
=================
Verificación automática de casos límite usando pytest.
"""

from logica import calcular_nuevo_valor

def test_incrementar_numero_positivo():
    """Prueba de incremento con número positivo."""
    assert calcular_nuevo_valor("5", 1) == "6"

def test_reducir_numero():
    """Prueba de reducción con número."""
    assert calcular_nuevo_valor("10", -1) == "9"

def test_campo_vacio():
    """Prueba cuando el cuadro de texto está vacío."""
    assert calcular_nuevo_valor("", 1) == "1"
    assert calcular_nuevo_valor("", -1) == "-1"

def test_entrada_invalida():
    """Prueba cuando se ingresan letras o texto no numérico."""
    assert calcular_nuevo_valor("letras", 1) == "Error: Ingresa un número"
    assert calcular_nuevo_valor("12.5", 1) == "Error: Ingresa un número"