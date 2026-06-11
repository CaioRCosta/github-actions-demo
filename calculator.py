"""
Calculadora simples com operações básicas e avançadas.
"""


def add(a: float, b: float) -> float:
    """Retorna a soma de dois números."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Retorna a subtração de dois números."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Retorna a multiplicação de dois números."""
    return a * b


def divide(a: float, b: float) -> float:
    """Retorna a divisão de dois números.
    
    Raises:
        ValueError: Se o divisor for zero.
    """
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b


def power(base: float, exponent: float) -> float:
    """Retorna base elevado ao expoente."""
    return base ** exponent


def factorial(n: int) -> int:
    """Retorna o fatorial de n.
    
    Raises:
        ValueError: Se n for negativo.
        TypeError: Se n não for inteiro.
    """
    if not isinstance(n, int):
        raise TypeError("Fatorial só é definido para inteiros.")
    if n < 0:
        raise ValueError("Fatorial não é definido para números negativos.")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def is_prime(n: int) -> bool:
    """Verifica se um número é primo."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def celsius_to_fahrenheit(celsius: float) -> float:
    """Converte temperatura de Celsius para Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Converte temperatura de Fahrenheit para Celsius."""
    return (fahrenheit - 32) * 5 / 9
